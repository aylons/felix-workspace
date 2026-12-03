#!/usr/bin/env python3
"""Submit a Faifo paper request: AXI procedure felix.paper_request, target felix.

This is the bridge-facing intake for the paperfetch service on bruno-home
(~/paper-retrieval/paperfetch). It follows the same pattern as the existing
Felix doorbell procedures (felix.whatsapp_doorbell / felix.matrix_doorbell):
the felix endpoint is an existing ONLINE caller endpoint (HTTP_POLL), so the
request queues there and the bridge-axi-wake worker claims it and runs the
handler contract in paper-request-handler.md.

Usage:
  submit_paper_request.py --doi 10.1111/acps.12133 \
      --requester hienanh --channel whatsapp --delivery whatsapp
  submit_paper_request.py --title "Trust in automation" --author Lee \
      --requester regis --channel matrix --delivery regis-inbox
  submit_paper_request.py --url https://doi.org/10.xxxx/yyyy \
      --requester gustavo --channel chat --delivery chat

Prints the AXI submit response (HTTP status + req_id). The bridge token is
read from ~/.config/felix-bridge/token and never printed.
"""
import argparse
import json
import os
import subprocess
import sys
import tempfile


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--doi")
    ap.add_argument("--url")
    ap.add_argument("--title")
    ap.add_argument("--author")
    ap.add_argument("--year", type=int)
    ap.add_argument("--pick", type=int)
    ap.add_argument("--requester", required=True,
                    help="gustavo | hienanh | regis")
    ap.add_argument("--channel", required=True,
                    help="chat | whatsapp | matrix")
    ap.add_argument("--delivery", required=True,
                    help="chat | whatsapp | regis-inbox")
    args = ap.parse_args()
    if not (args.doi or args.url or args.title):
        ap.error("one of --doi, --url, --title is required")

    params = {
        "service": "paperfetch",
        "cli": "/home/felix/paper-retrieval/paperfetch",
        "requester": args.requester,
        "channel": args.channel,
        "delivery": args.delivery,
    }
    for key in ("doi", "url", "title", "author", "year", "pick"):
        value = getattr(args, key)
        if value is not None:
            params[key] = value

    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
        json.dump(params, fh)
        pfile = fh.name
    try:
        out = subprocess.run(
            ["python3",
             os.path.expanduser("~/workspace/agent-bridge/felix_axi_dispatch.py"),
             "felix", "felix.paper_request", pfile, "604800"],
            capture_output=True, text=True, timeout=120)
        print(out.stdout.strip())
        if out.returncode != 0:
            print(out.stderr[-500:], file=sys.stderr)
            return 1
        return 0
    finally:
        os.unlink(pfile)


if __name__ == "__main__":
    sys.exit(main())
