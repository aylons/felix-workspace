#!/usr/bin/env python3
"""
Send a WhatsApp DOCUMENT (PDF) FROM the Bruno Concierge number (Evolution API
instance hienanh_concierge on bruno-home) to a recipient.

The file must already exist ON bruno-home (e.g. a paper filed by paperfetch in
~/paper-retrieval/papers/). The remote half reads it there, base64-encodes it,
and POSTs to Evolution's /message/sendMedia/<instance> with
mediatype="document" (Evolution 2.3.7 requires fileName for base64 media —
verified in the live container bundle). The Evolution API key is read on the
VPS from the evolution_api container's environment and never leaves the VPS /
is never printed.

Usage:
  send_hienanh_whatsapp_document.py [--to 18725295667] \
      --remote-file /home/felix/paper-retrieval/papers/jacow-tupp040.pdf \
      [--caption "text"] [--filename display-name.pdf]

Prints only the HTTP status, Evolution message status, message id and
recipient JID — enough to verify delivery without exposing content or keys.
"""
import subprocess
import sys

REMOTE = r'''
import base64, json, subprocess, sys, urllib.request, urllib.error

to, path, caption, filename = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
with open(path, "rb") as f:
    data = f.read()
if data[:5] != b"%PDF-":
    print("ERROR: remote file is not a PDF")
    sys.exit(2)
key = subprocess.run(["docker", "exec", "evolution_api", "printenv",
                      "AUTHENTICATION_API_KEY"],
                     capture_output=True, text=True).stdout.strip()
payload = json.dumps({
    "number": to,
    "mediatype": "document",
    "mimetype": "application/pdf",
    "media": base64.b64encode(data).decode(),
    "fileName": filename,
    "caption": caption,
    "delay": 800,
}).encode()
r = urllib.request.Request(
    "http://127.0.0.1:8085/message/sendMedia/hienanh_concierge", data=payload,
    method="POST",
    headers={"apikey": key, "Content-Type": "application/json"})
try:
    with urllib.request.urlopen(r, timeout=60) as resp:
        body = json.load(resp)
        k = body.get("key", {}) or {}
        print("HTTP", resp.status, "status:", body.get("status"),
              "message_id:", k.get("id"), "to:", k.get("remoteJid"))
except urllib.error.HTTPError as e:
    print("HTTPError", e.code, e.read()[:300])
    sys.exit(1)
'''


def main():
    args = sys.argv[1:]
    to = "13098257262"  # Hien Anh (default recipient, as in the text helper)
    caption = ""
    filename = ""
    remote_file = ""
    i = 0
    while i < len(args):
        if args[i] == "--to":
            to = args[i + 1]; i += 2
        elif args[i] == "--remote-file":
            remote_file = args[i + 1]; i += 2
        elif args[i] == "--caption":
            caption = args[i + 1]; i += 2
        elif args[i] == "--filename":
            filename = args[i + 1]; i += 2
        else:
            print("unknown arg:", args[i], file=sys.stderr)
            return 2
    if not remote_file:
        print("usage: send_hienanh_whatsapp_document.py [--to NUMBER] "
              "--remote-file /path/on/bruno-home.pdf [--caption TEXT] "
              "[--filename NAME]", file=sys.stderr)
        return 2
    if not filename:
        filename = remote_file.rstrip("/").split("/")[-1]
    remote_cmd = "sudo -n python3 -c %s %s %s %s %s" % (
        _q(REMOTE), _q(to), _q(remote_file), _q(caption), _q(filename))
    out = subprocess.run(["/home/hatch/workspace/agent-bridge/ssh-vps.sh", remote_cmd],
                         capture_output=True, text=True, timeout=180)
    print(out.stdout.strip())
    if out.returncode != 0:
        print(out.stderr[-500:], file=sys.stderr)
        return 1
    return 0


def _q(s):
    return "'" + s.replace("'", "'\\''") + "'"


if __name__ == "__main__":
    sys.exit(main())
