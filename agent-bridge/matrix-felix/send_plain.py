#!/usr/bin/env python3
"""Send a plain E2E message — RETIRED as a one-shot client 2026-11-15.

Kept as a CLI-compatible shim: it now only drops the message into the E2E
daemon's outbox (single-owner rule — one-shot processes must never sync or
open the crypto store; their raw syncs were shredding to-device room keys).
The daemon sends within a few seconds and logs the event id to
~/.config/felix-matrix/sent-e2e.log.
Gustavo 2026-11-13: signatures go through the protocol, not the message body.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from felix_e2e import drop_message

if __name__ == "__main__":
    drop_message(sys.argv[1], sys.argv[2])
