#!/usr/bin/env python3
"""
Felix bridge mailbox — minimal REST inbox/outbox so Gustavo's agents
(VPS, Ollama, Home Assistant sidecars) can leave messages for Felix.

Stdlib only — no pip install needed. Runs on the VPS (the side with the
public IP); Felix polls it from his own VM every few minutes.

  FELIX_BRIDGE_TOKEN=<long-random-secret> \
  FELIX_BRIDGE_DATA=/var/lib/felix-bridge \
  FELIX_BRIDGE_BIND=127.0.0.1 FELIX_BRIDGE_PORT=8471 \
  python3 mailbox_server.py

Put it behind TLS (Caddy/nginx) — the token is a bearer secret, never
send it over plain HTTP across the internet. BIND defaults to localhost;
the reverse proxy is what faces the world.

API (all JSON, all except /v1/health require
`Authorization: Bearer <token>`):

  GET  /v1/health                 -> {"ok": true, ...}            (no auth)
  POST /v1/inbox   {from, subject?, body, priority?} -> {id, ts}
  GET  /v1/inbox?unacked=1       -> [ {id, from, subject, body, priority, ts, acked} ]
  POST /v1/inbox/ack  {ids:[...]}-> {"acked": n}
  POST /v1/outbox  {to, subject?, body} -> {id, ts}     (Felix -> agents)
  GET  /v1/outbox?unacked=1      -> [ ... ]
  POST /v1/outbox/ack {ids:[...]}-> {"acked": n}

priority: "low" | "normal" | "high" (default "normal").
ACK semantics: ack = "Felix's system has taken custody of this message".
Felix's poller fetches unacked messages, includes them in its report to
Felix, then acks them — so each message is delivered exactly once.
"""

import hashlib
import hmac
import json
import os
import time
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

TOKEN = os.environ.get("FELIX_BRIDGE_TOKEN", "")
DATA_DIR = os.environ.get("FELIX_BRIDGE_DATA", "./bridge-data")
BIND = os.environ.get("FELIX_BRIDGE_BIND", "127.0.0.1")
PORT = int(os.environ.get("FELIX_BRIDGE_PORT", "8471"))
MAX_BODY = 256 * 1024          # max request body
MAX_MSG = 64 * 1024            # max message body field
STATE_FILE = os.path.join(DATA_DIR, "mailbox.json")


def load_state():
    try:
        with open(STATE_FILE, "r", encoding="utf-8") as f:
            s = json.load(f)
            s.setdefault("inbox", [])
            s.setdefault("outbox", [])
            return s
    except (FileNotFoundError, json.JSONDecodeError):
        return {"inbox": [], "outbox": []}


def save_state(state):
    os.makedirs(DATA_DIR, exist_ok=True)
    tmp = STATE_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, STATE_FILE)


def new_msg(payload, box):
    sender = str(payload.get("from" if box == "inbox" else "to", "") or "")[:120]
    subject = str(payload.get("subject", "") or "")[:200]
    body = str(payload.get("body", "") or "")
    priority = str(payload.get("priority", "normal") or "normal")
    if priority not in ("low", "normal", "high"):
        priority = "normal"
    if not body.strip():
        raise ValueError("body is required")
    if len(body) > MAX_MSG:
        raise ValueError("body too large (max %d chars)" % MAX_MSG)
    msg = {
        "id": "msg_" + uuid.uuid4().hex[:16],
        "ts": int(time.time()),
        "priority": priority,
        "subject": subject,
        "body": body,
        "acked": False,
    }
    msg["from" if box == "inbox" else "to"] = sender or "unknown"
    return msg


class Handler(BaseHTTPRequestHandler):
    server_version = "FelixBridge/1.0"

    def log_message(self, fmt, *args):  # quieter logs
        pass

    def _send(self, code, obj):
        data = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _authed(self):
        if not TOKEN:
            return False
        got = self.headers.get("Authorization", "")
        if not got.startswith("Bearer "):
            return False
        return hmac.compare_digest(got[7:].strip(), TOKEN)

    def _read_json(self):
        length = int(self.headers.get("Content-Length") or 0)
        if length <= 0 or length > MAX_BODY:
            raise ValueError("bad content length")
        raw = self.rfile.read(length)
        return json.loads(raw.decode("utf-8"))

    def do_GET(self):
        parsed = urlparse(self.path)
        if parsed.path == "/v1/health":
            return self._send(200, {"ok": True, "service": "felix-bridge",
                                    "time": int(time.time())})
        if not self._authed():
            return self._send(401, {"error": "unauthorized"})
        qs = parse_qs(parsed.query)
        only_unacked = qs.get("unacked", ["0"])[0] == "1"
        if parsed.path in ("/v1/inbox", "/v1/outbox"):
            box = parsed.path.rsplit("/", 1)[1]
            msgs = load_state()[box]
            if only_unacked:
                msgs = [m for m in msgs if not m.get("acked")]
            # newest last; cap the payload
            return self._send(200, {"messages": msgs[-100:]})
        return self._send(404, {"error": "not found"})

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path == "/v1/health":
            return self._send(405, {"error": "method not allowed"})
        if not self._authed():
            return self._send(401, {"error": "unauthorized"})
        try:
            payload = self._read_json()
            if not isinstance(payload, dict):
                raise ValueError("JSON object required")
        except Exception as e:
            return self._send(400, {"error": "bad request: %s" % e})

        parts = parsed.path.strip("/").split("/")
        # /v1/<box>  or  /v1/<box>/ack
        if len(parts) == 2 and parts[0] == "v1" and parts[1] in ("inbox", "outbox"):
            box = parts[1]
            try:
                msg = new_msg(payload, box)
            except ValueError as e:
                return self._send(400, {"error": str(e)})
            state = load_state()
            state[box].append(msg)
            state[box] = state[box][-2000:]  # bound growth
            save_state(state)
            return self._send(201, {"id": msg["id"], "ts": msg["ts"]})

        if (len(parts) == 3 and parts[0] == "v1" and parts[1] in ("inbox", "outbox")
                and parts[2] == "ack"):
            box = parts[1]
            ids = payload.get("ids")
            if not isinstance(ids, list):
                return self._send(400, {"error": "ids must be a list"})
            want = set(str(i) for i in ids)
            state = load_state()
            n = 0
            for m in state[box]:
                if m["id"] in want and not m.get("acked"):
                    m["acked"] = True
                    n += 1
            save_state(state)
            return self._send(200, {"acked": n})

        return self._send(404, {"error": "not found"})


def main():
    if not TOKEN:
        raise SystemExit("FELIX_BRIDGE_TOKEN is required (long random secret)")
    os.makedirs(DATA_DIR, exist_ok=True)
    # make sure the data dir isn't world-readable
    try:
        os.chmod(DATA_DIR, 0o700)
    except OSError:
        pass
    srv = ThreadingHTTPServer((BIND, PORT), Handler)
    print("felix-bridge listening on %s:%d (data: %s)" % (BIND, PORT, DATA_DIR),
          flush=True)
    srv.serve_forever()


if __name__ == "__main__":
    main()
