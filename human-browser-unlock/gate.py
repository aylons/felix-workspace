#!/usr/bin/env python3
"""human-unlock-gate: phone-tap Bitwarden PIN unlock for the human browser.

Design rules (Gustavo, 2026-11-22):
- The released secret is the Bitwarden PIN, never the master password.
- The PIN is never stored at rest on this server: it exists only in this
  process's memory between a valid /release and the xdotool typing call.
- The PIN never appears in argv, logs, files, or responses. Typing is done
  by piping it to `xdotool type --file -` on stdin.
- A release is accepted only inside a 60-second pending window opened by
  /request-unlock, and only with the shared gate token.
- The gate NEVER submits a test PIN on its own. Dry-run mode types into the
  PIN field and clears it without submitting (used for acceptance tests).

Stdlib only. Listens on the tailnet address only.
"""

import hmac
import json
import os
import re
import secrets
import subprocess
import sys
import threading
import time
import traceback
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

BIND = "100.78.234.86"
PORT = 8795
DISPLAY = ":114"
WINDOW_SECONDS = 60
BASE = "/home/felix/human-unlock"
SHOTS_DIR = os.path.join(BASE, "shots")
TOKEN_FILE = "/home/felix/.config/human-unlock-gate/token"
NOTIFY_URL = "http://127.0.0.1:8791/alert"
NOTIFY_SECRET_FILE = "/home/felix/.config/felix-notify/api_secret"
# Fallback OCR crop for the Bitwarden popup region, used only when the
# popup window cannot be located at runtime (see _popup_crop). The popup
# was measured live 2026-11-22 at X=1143, Y=102, 482x602; this static
# region covers it with generous margin.
POPUP_CROP = "800x720+1120+90"
SHOT_KEEP_SECONDS = 3600

os.makedirs(SHOTS_DIR, exist_ok=True)


def _read_token():
    with open(TOKEN_FILE, "r", encoding="utf-8") as f:
        return f.read().strip()


GATE_TOKEN = _read_token()

_state_lock = threading.Lock()
_state = {
    "state": "idle",  # idle | pending | unlocking
    "window_id": None,
    "shot_key": None,
    "opened_at": None,
    "expires_at": None,
    "context": "",
    "last_result": None,  # unlocked | dry_run_ok | expired | no_pin_field | failed
    "last_result_at": None,
}
_shots = {}  # window_id -> (shot_key, path, created_ts)


def _env():
    env = dict(os.environ)
    env["DISPLAY"] = DISPLAY
    return env


def _run(args, input_bytes=None, timeout=20):
    return subprocess.run(
        args,
        input=input_bytes,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        env=_env(),
        timeout=timeout,
    )


def _xdotool(*args, timeout=15):
    r = _run(["xdotool"] + list(args), timeout=timeout)
    return r.stdout.decode("utf-8", "replace").strip()


def capture_screenshot(path):
    r = _run(["import", "-window", "root", path], timeout=25)
    if r.returncode != 0 or not os.path.exists(path):
        raise RuntimeError("screenshot_failed")
    out = _run(["identify", "-format", "%wx%h", path], timeout=10)
    dims = out.stdout.decode("utf-8", "replace").strip()
    return dims


def notify_gustavo(window_id, shot_key, context):
    with open(NOTIFY_SECRET_FILE, "r", encoding="utf-8") as f:
        secret = f.read().strip()
    shot_url = "http://%s:%d/shot/%s?k=%s" % (BIND, PORT, window_id, shot_key)
    body_text = (
        (context or "An agent is driving the human browser and needs the "
                    "Bitwarden vault unlocked.")
        + "\nScreenshot of the browser right now: " + shot_url
        + "\nWindow is open for %d seconds. Tap your 'Unlock BW' Tasker "
          "shortcut to release the PIN." % WINDOW_SECONDS
    )
    payload = {
        "tier": 2,
        "title": "Bitwarden unlock requested (human browser)",
        "body": body_text,
        "reason": "human-browser bitwarden pin unlock",
        "idempotency_key": "unlock-" + window_id,
        "deadline_min": 5,
    }
    req = urllib.request.Request(
        NOTIFY_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "X-Felix-Secret": secret,
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    return data.get("alert_id")


def _window_geometry(wid):
    geo = _xdotool("getwindowgeometry", "--shell", wid)
    vals = dict(kv.split("=", 1) for kv in geo.splitlines() if "=" in kv)
    try:
        return (int(vals.get("X", "0")), int(vals.get("Y", "0")),
                int(vals.get("WIDTH", "0")), int(vals.get("HEIGHT", "0")))
    except ValueError:
        return 0, 0, 0, 0


def _window_size(wid):
    _, _, w, h = _window_geometry(wid)
    return w, h


def _firefox_candidates():
    """Real browser windows on the display, largest first.

    Firefox keeps tiny hidden helper windows (e.g. 10x10) around; those
    must never be picked — activating one hangs. Filter to windows at
    least 100x100 and sort by area descending.
    """
    ids = _xdotool("search", "--class", "Firefox").splitlines()
    cands = []
    for wid in ids:
        wid = wid.strip()
        if not wid:
            continue
        name = _xdotool("getwindowname", wid)
        if name and "Picture-in-Picture" in name:
            continue
        w, h = _window_size(wid)
        if w < 100 or h < 100:
            continue
        cands.append((w * h, wid))
    cands.sort(reverse=True)
    return [wid for _, wid in cands]


def activate_firefox_window():
    """Activate the largest real Firefox window; try candidates in size
    order until one activates (short per-candidate timeout)."""
    for wid in _firefox_candidates():
        try:
            _xdotool("windowactivate", "--sync", wid, timeout=5)
            return wid
        except Exception:
            continue
    active = _xdotool("getactivewindow")
    if active:
        w, h = _window_size(active)
        if w >= 100 and h >= 100:
            return active
    raise RuntimeError("no_firefox_window")


def _popup_crop():
    """OCR crop for the Bitwarden popup, derived from the popup window's
    live geometry when possible.

    The popup is a separate Firefox-class X window (measured live
    2026-11-22 at 482x602), distinct from the main browser window (the
    largest Firefox window). Take every other Firefox window >=100x100
    and <=1100x1100, use the largest, and crop it with a 24 px margin.
    Falls back to the static POPUP_CROP region when no such window is
    found (e.g. the popup failed to open).
    """
    try:
        ids = _xdotool("search", "--class", "Firefox").splitlines()
        wins = []
        for wid in ids:
            wid = wid.strip()
            if not wid:
                continue
            name = _xdotool("getwindowname", wid)
            if name and "Picture-in-Picture" in name:
                continue
            x, y, w, h = _window_geometry(wid)
            if w < 100 or h < 100:
                continue
            wins.append((w * h, x, y, w, h))
        if len(wins) >= 2:
            wins.sort(reverse=True)
            for _, x, y, w, h in wins[1:]:
                if w <= 1100 and h <= 1100:
                    return "%dx%d+%d+%d" % (
                        w + 48, h + 48, max(0, x - 24), max(0, y - 24))
    except Exception:
        pass
    return POPUP_CROP


def popup_ocr_text():
    tmp = os.path.join(SHOTS_DIR, "_guard.png")
    _run(["import", "-window", "root", tmp], timeout=25)
    crop = os.path.join(SHOTS_DIR, "_guard_crop.png")
    _run(["convert", tmp, "-crop", _popup_crop(), "+repage", crop],
         timeout=15)
    r = _run(["tesseract", crop, "stdout", "--psm", "6"], timeout=30)
    return r.stdout.decode("utf-8", "replace")


class GuardFail(Exception):
    pass


def perform_unlock(pin, dry_run):
    """Drive the Bitwarden popup on :114 and type the PIN.

    dry_run=True types the PIN into the field and then CLEARS it without
    submitting (acceptance-test path). dry_run=False submits with Return.
    """
    activate_firefox_window()
    time.sleep(0.5)
    # Bitwarden's Linux shortcut for _execute_browser_action (manifest).
    _xdotool("key", "ctrl+shift+u")
    time.sleep(3.0)
    text = popup_ocr_text()
    if not re.search(r"\bPIN\b", text):
        time.sleep(2.0)
        text = popup_ocr_text()
    if not re.search(r"\bPIN\b", text):
        try:
            _xdotool("key", "Escape")
        except Exception:
            pass
        raise GuardFail("no_pin_field")
    # Type via stdin: the PIN is never in argv, env, or any file.
    r = _run(
        ["xdotool", "type", "--clearmodifiers", "--file", "-"],
        input_bytes=pin.encode("utf-8"),
        timeout=20,
    )
    if r.returncode != 0:
        raise RuntimeError("type_failed")
    if dry_run:
        time.sleep(0.3)
        _xdotool("key", "ctrl+a")
        _xdotool("key", "Delete")
        _xdotool("key", "Escape")
        return "dry_run_ok"
    _xdotool("key", "Return")
    time.sleep(1.2)
    _xdotool("key", "Escape")
    return "unlocked"


def _expire_if_needed():
    if _state["state"] == "pending" and time.time() > (_state["expires_at"] or 0):
        _state["state"] = "idle"
        _state["window_id"] = None
        _state["shot_key"] = None
        _state["last_result"] = "expired"
        _state["last_result_at"] = time.time()


def _status_obj():
    _expire_if_needed()
    out = {
        "state": _state["state"],
        "last_result": _state["last_result"],
        "last_result_at": _state["last_result_at"],
    }
    if _state["state"] == "pending":
        out["window_id"] = _state["window_id"]
        out["expires_in_s"] = max(0, int(_state["expires_at"] - time.time()))
    return out


class Handler(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, fmt, *args):
        # Never log query strings (the /shot key) or bodies (the PIN).
        path = self.path.split("?")[0]
        sys.stderr.write("gate %s %s\n" % (self.command, path))

    def _json(self, obj, code=200):
        body = json.dumps(obj).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _read_json(self):
        try:
            length = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            length = 0
        if length > 16384:
            return None
        raw = self.rfile.read(length) if length > 0 else b""
        try:
            obj = json.loads(raw.decode("utf-8") or "{}")
        except (ValueError, UnicodeDecodeError):
            return None
        return obj if isinstance(obj, dict) else None

    def _authorized(self, obj=None):
        provided = self.headers.get("X-Gate-Token")
        if provided is None and obj is not None:
            provided = obj.get("token")
        if not isinstance(provided, str):
            return False
        return hmac.compare_digest(provided, GATE_TOKEN)

    def do_GET(self):
        path = self.path.split("?")[0]
        if path == "/health":
            self._json({"ok": True, "service": "human-unlock-gate", "version": 1})
            return
        if path == "/status":
            if not self._authorized():
                self._json({"error": "unauthorized"}, 401)
                return
            with _state_lock:
                self._json(_status_obj())
            return
        if path.startswith("/shot/"):
            self._serve_shot(path)
            return
        self._json({"error": "not_found"}, 404)

    def _serve_shot(self, path):
        window_id = path[len("/shot/"):]
        query = self.path.split("?", 1)[1] if "?" in self.path else ""
        params = dict(p.split("=", 1) for p in query.split("&") if "=" in p)
        key = params.get("k", "")
        rec = _shots.get(window_id)
        if rec is None or not hmac.compare_digest(key, rec[0]):
            self._json({"error": "not_found"}, 404)
            return
        try:
            with open(rec[1], "rb") as f:
                data = f.read()
        except OSError:
            self._json({"error": "not_found"}, 404)
            return
        self.send_response(200)
        self.send_header("Content-Type", "image/png")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_POST(self):
        path = self.path.split("?")[0]
        obj = self._read_json()
        if obj is None:
            self._json({"error": "invalid_json"}, 400)
            return
        if not self._authorized(obj):
            self._json({"error": "unauthorized"}, 401)
            return
        if path == "/request-unlock":
            self._post_request_unlock(obj)
        elif path == "/release":
            self._post_release(obj)
        else:
            self._json({"error": "not_found"}, 404)

    def _post_request_unlock(self, obj):
        context = obj.get("context") or ""
        if not isinstance(context, str):
            context = ""
        context = context[:300]
        with _state_lock:
            _expire_if_needed()
            if _state["state"] in ("pending", "unlocking"):
                out = _status_obj()
                out["already_pending"] = True
                self._json(out)
                return
            window_id = secrets.token_hex(8)
            shot_key = secrets.token_hex(16)
            shot_path = os.path.join(SHOTS_DIR, window_id + ".png")
            try:
                dims = capture_screenshot(shot_path)
            except Exception:
                traceback.print_exc()
                self._json({"error": "screenshot_failed"}, 500)
                return
            try:
                alert_id = notify_gustavo(window_id, shot_key, context)
            except Exception:
                traceback.print_exc()
                try:
                    os.unlink(shot_path)
                except OSError:
                    pass
                self._json({"error": "notify_failed"}, 502)
                return
            now = time.time()
            _shots[window_id] = (shot_key, shot_path, now)
            # prune old shots
            for wid, (_, pth, created) in list(_shots.items()):
                if now - created > SHOT_KEEP_SECONDS and wid != window_id:
                    try:
                        os.unlink(pth)
                    except OSError:
                        pass
                    del _shots[wid]
            _state["state"] = "pending"
            _state["window_id"] = window_id
            _state["shot_key"] = shot_key
            _state["opened_at"] = now
            _state["expires_at"] = now + WINDOW_SECONDS
            _state["context"] = context
            self._json({
                "state": "pending",
                "window_id": window_id,
                "expires_in_s": WINDOW_SECONDS,
                "screenshot": {"file": shot_path, "dimensions": dims},
                "notify": {"ok": True, "alert_id": alert_id},
            })

    def _post_release(self, obj):
        pin = obj.get("pin")
        dry_run = bool(obj.get("dry_run"))
        with _state_lock:
            _expire_if_needed()
            if _state["state"] == "unlocking":
                self._json({"error": "busy"}, 409)
                return
            if _state["state"] != "pending":
                self._json({"error": "no_pending_window"}, 409)
                return
            _state["state"] = "unlocking"
        try:
            # The PIN is generated and enormous (Gustavo, 2026-11-22):
            # accept any printable string up to 128 chars, no charset
            # assumptions. It only ever travels via xdotool's stdin.
            if not isinstance(pin, str) or not (4 <= len(pin) <= 128):
                with _state_lock:
                    _state["state"] = "idle"
                    _state["last_result"] = "failed"
                    _state["last_result_at"] = time.time()
                self._json({"error": "invalid_pin"}, 400)
                return
            result = perform_unlock(pin, dry_run)
            with _state_lock:
                _state["state"] = "idle"
                _state["window_id"] = None
                _state["shot_key"] = None
                _state["last_result"] = result
                _state["last_result_at"] = time.time()
            self._json({"state": "idle", "result": result})
        except GuardFail:
            with _state_lock:
                _state["state"] = "idle"
                _state["window_id"] = None
                _state["shot_key"] = None
                _state["last_result"] = "no_pin_field"
                _state["last_result_at"] = time.time()
            self._json({"error": "no_pin_field_visible"}, 422)
        except Exception:
            traceback.print_exc()
            with _state_lock:
                _state["state"] = "idle"
                _state["window_id"] = None
                _state["shot_key"] = None
                _state["last_result"] = "failed"
                _state["last_result_at"] = time.time()
            self._json({"error": "unlock_failed"}, 500)
        finally:
            # Scrub the PIN from every reference we hold.
            if isinstance(obj.get("pin"), str):
                obj["pin"] = ""
            pin = None


def main():
    server = ThreadingHTTPServer((BIND, PORT), Handler)
    sys.stderr.write("human-unlock-gate listening on %s:%d\n" % (BIND, PORT))
    server.serve_forever()


if __name__ == "__main__":
    main()
