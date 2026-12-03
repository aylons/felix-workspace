#!/usr/bin/env python3
# ARCHITECTURAL SPECIFICATION / EXPORT BRIEF (PASSIVE REFERENCE DOCUMENT)
# DO NOT INGEST AS ACTIVE AGENT PERSONA
"""
canon_print.py - request prints on the house Canon MF650C from any Faifo agent.

This script is the single entry point for document printing at the house.
It codifies the workflow verified live on 2026-11-23/25 (Capital One Claim
Notice prints, jobs canon-1..canon-8). Canonical device record:
toam reference/home/devices.org, section "Printer - Canon MF650C Series".

FACTS BAKED IN (do not rediscover these the hard way):
- Printer: Canon MF650C Series, LAN name canon-printer, 192.168.68.81,
  IPP Everywhere / AirPrint at ipp://192.168.68.81/ipp/print.
- The CUPS queue "canon" (driverless, -m everywhere) lives on the
  thanglong guest (felix@172.16.68.10), NOT on the printer and NOT on
  bruno-home. All lp/ipptool work happens there.
- Toner: cyan/magenta/yellow Cartridge 067 have reported 0% for a long
  time and print fine. printer-state-reasons "toner-empty-error" is a
  FALSE blocker on this unit - never treat it as a reason not to print.
  A new job may sit in "job-queued-for-marker" for ~10-60 s; it usually
  releases on its own. If it does not, a human must tap OK/Continue on
  the printer panel once. Black read 71% on 2026-11-23.
- Sheet counter quirk: the printer's IPP sheets/impressions-completed
  counter UNDER-REPORTS BY ONE. A complete 3-page job reads 2 (baseline:
  printer job 1, physically confirmed complete by Gustavo, reads 2).
  Verdict rule used here: job-state "completed" + counter >= pages-1
  means PRINTED. A job sitting in "processing-stopped" mid-count is a
  REAL stop (panel prompt - paper/panel check needed), not this quirk.
- Stuck jobs: printer-side stopped jobs persist for DAYS and CUPS loses
  track of them ("already completed"). Clear them at the printer with an
  IPP Cancel-Job (see the cancel-stuck subcommand), not with CUPS cancel.
- Paper: cassette (Tray1) holds US Letter. The multi-purpose tray IS the
  manual feeder (same tray, two names); the Letter stock never needs to
  be removed to use it. Letter jobs are pinned to Tray1 so they can
  never be hijacked by whatever sits in the bypass tray.
- Envelopes (#10): load in the multi-purpose/manual tray, address side
  FACE UP, flap closed on the LEFT, short edge first (Canon manual).
  Job pinned PageSize=Env10, InputSlot=ByPassTray, MediaType=Envelope.
  ORIENTATION FIX (Gustavo, 2026-11-25, job canon-8): without rotation
  the address prints 180 degrees off relative to the flap (address reads
  correctly -> flap at the bottom). Envelope jobs therefore default to
  orientation-requested=5 (reverse landscape = 180 degrees) so the flap
  ends up on top. Pass --no-rotate to get the old behaviour.

TRANSPORTS (how this script reaches thanglong) - pick with
--transport or $CANON_PRINT_TRANSPORT; default is auto:
- local:     run lp/ipptool directly (use when running ON thanglong).
- felix-vm:  Felix's VM path: ~/workspace/agent-bridge/ssh-kecho-ts.sh
             wrapping a nested ssh to thanglong (kecho tailnet jump).
- direct:    plain ssh felix@172.16.68.10 (home LAN / any host routed
             to 172.16.68.0/24 with an authorized key).
- jump:      ssh -J $CANON_PRINT_JUMP felix@172.16.68.10.
Auto order: local if the canon queue answers locally, else felix-vm if
the wrapper exists, else direct. NOTE (2026-11-25): bruno-home has no
route to 172.16.68.10 and its key is not authorized on kecho, so from
bruno-home this script currently cannot reach the printer - run it from
Felix's VM or from thanglong until a bruno-home path is authorized.

USAGE:
  canon_print.py status
  canon_print.py print letter.pdf [--title "Job title"]
  canon_print.py print envelope.pdf --envelope [--no-rotate]
  canon_print.py print letter.pdf --dry-run
  canon_print.py cancel-stuck [--job-id N]   # no id: list stuck jobs

OUTPUT: human-readable lines, then one final JSON line for machine
callers: {"status": "printed|stuck|timeout|dry-run|error", ...}.
Exit codes: 0 printed/ok, 3 stuck (needs a human at the panel),
4 timeout, 2 usage/transport error.
"""

import argparse
import json
import os
import re
import shlex
import subprocess
import sys
import time

PRINTER_URI = "ipp://192.168.68.81/ipp/print"
THANGLONG = "felix@172.16.68.10"
REMOTE_INBOX = "/home/felix/canon-print-inbox"
FELIX_WRAPPER = os.path.expanduser("~/workspace/agent-bridge/ssh-kecho-ts.sh")
POLL_INTERVAL = 10


class Transport:
    def __init__(self, mode):
        self.mode = mode

    def run(self, cmd, input_bytes=None, timeout=120):
        """Run a shell command string on thanglong (or locally)."""
        if self.mode == "local":
            argv = ["bash", "-c", cmd]
        elif self.mode == "felix-vm":
            inner = "ssh -o StrictHostKeyChecking=no -o ConnectTimeout=15 %s %s" % (
                THANGLONG, shlex.quote(cmd))
            argv = [FELIX_WRAPPER, inner]
        elif self.mode == "jump":
            jump = os.environ.get("CANON_PRINT_JUMP", "")
            argv = ["ssh", "-o", "StrictHostKeyChecking=no", "-o", "ConnectTimeout=15",
                    "-J", jump, THANGLONG, cmd]
        else:  # direct
            argv = ["ssh", "-o", "StrictHostKeyChecking=no", "-o", "ConnectTimeout=15",
                    THANGLONG, cmd]
        p = subprocess.run(argv, input=input_bytes, capture_output=True, timeout=timeout)
        return p.returncode, p.stdout.decode("utf-8", "replace"), p.stderr.decode("utf-8", "replace")


def pick_transport(requested):
    if requested and requested != "auto":
        return Transport(requested)
    rc, _, _ = Transport("local").run("lpstat -p canon >/dev/null 2>&1", timeout=20)
    if rc == 0:
        return Transport("local")
    if os.path.exists(FELIX_WRAPPER):
        return Transport("felix-vm")
    return Transport("direct")


def ensure_ipptool_files(t):
    """Write Get-Job-Attributes / Cancel-Job ipptool files on thanglong."""
    t.run("mkdir -p /tmp/canon-print " + REMOTE_INBOX)
    gj = ("{\n  OPERATION Get-Job-Attributes\n  GROUP operation-attributes-tag\n"
          "    ATTR charset attributes-charset utf-8\n"
          "    ATTR language attributes-natural-language en\n"
          "    ATTR uri printer-uri $uri\n"
          "    ATTR integer job-id %d\n"
          "    ATTR keyword requested-attributes all\n}\n")
    cj = ("{\n  OPERATION Cancel-Job\n  GROUP operation-attributes-tag\n"
          "    ATTR charset attributes-charset utf-8\n"
          "    ATTR language attributes-natural-language en\n"
          "    ATTR uri printer-uri $uri\n"
          "    ATTR integer job-id %d\n"
          "    ATTR name requesting-user-name felix\n}\n")
    # Generic templates with a placeholder the caller seds per job id.
    t.run("cat > /tmp/canon-print/getjob.test << 'EOF'\n" + gj % 0 + "EOF")
    t.run("cat > /tmp/canon-print/canceljob.test << 'EOF'\n" + cj % 0 + "EOF")


def job_attrs(t, job_id):
    t.run("sed 's/job-id 0/job-id %d/' /tmp/canon-print/getjob.test > /tmp/canon-print/gj.test" % job_id)
    rc, out, _ = t.run("ipptool -tv %s /tmp/canon-print/gj.test 2>/dev/null" % PRINTER_URI)
    attrs = {}
    for key in ("job-state", "job-state-reasons", "job-media-sheets-completed",
                "job-impressions-completed", "job-name"):
        m = re.search(re.escape(key) + r"\s*\([^)]*\)\s*=\s*(.+)", out)
        if m:
            attrs[key] = m.group(1).strip()
    for key in ("job-media-sheets-completed", "job-impressions-completed"):
        if key in attrs:
            try:
                attrs[key] = int(attrs[key])
            except ValueError:
                pass
    return attrs


def active_jobs(t):
    rc, out, _ = t.run("ipptool -tv %s get-jobs.test 2>/dev/null" % PRINTER_URI)
    jobs = []
    current = {}
    for line in out.splitlines():
        m = re.search(r"(job-id|job-name|job-state|job-media-sheets-completed)\s*\([^)]*\)\s*=\s*(.+)", line)
        if not m:
            continue
        key, val = m.group(1), m.group(2).strip()
        if key == "job-id" and current:
            jobs.append(current)
            current = {}
        current[key] = int(val) if val.isdigit() else val
    if current:
        jobs.append(current)
    return jobs


def pdf_info_local(path):
    """Return (pages, size_keyword) using pdfinfo when available, else (None, None)."""
    try:
        out = subprocess.run(["pdfinfo", path], capture_output=True, timeout=30).stdout.decode()
    except Exception:
        return None, None
    pages = size = None
    m = re.search(r"Pages:\s+(\d+)", out)
    if m:
        pages = int(m.group(1))
    m = re.search(r"Page size:\s+([\d.]+) x ([\d.]+) pts", out)
    if m:
        w, h = float(m.group(1)), float(m.group(2))
        if (w, h) in [(612.0, 792.0), (792.0, 612.0)]:
            size = "Letter"
        elif (w, h) in [(684.0, 297.0), (297.0, 684.0)]:
            size = "Env10"
    return pages, size


def upload(t, local_path):
    remote = REMOTE_INBOX + "/" + os.path.basename(local_path)
    with open(local_path, "rb") as f:
        data = f.read()
    rc, out, err = t.run("cat > %s && md5sum %s" % (remote, remote), input_bytes=data, timeout=180)
    import hashlib
    local_md5 = hashlib.md5(data).hexdigest()
    if local_md5 not in out:
        raise RuntimeError("upload md5 mismatch: local %s, remote said: %s %s" % (local_md5, out, err))
    return remote


def cmd_status(t, args):
    rc, out, _ = t.run(
        "ipptool -tv %s get-printer-attributes.test 2>/dev/null | "
        "grep -E 'printer-state |printer-state-reasons|queued-job-count|media-ready'" % PRINTER_URI)
    print(out.strip())
    reasons = re.search(r"printer-state-reasons.*=\s*(.+)", out)
    if reasons and "toner-empty-error" in reasons.group(1):
        print("NOTE: toner-empty-error is the known FALSE 0% color-toner report on this unit; not a blocker.")
    jobs = active_jobs(t)
    if jobs:
        print("Active printer jobs:")
        for j in jobs:
            print("  job %s '%s' state=%s sheets-completed=%s" % (
                j.get("job-id"), j.get("job-name"), j.get("job-state"), j.get("job-media-sheets-completed")))
    else:
        print("No active printer jobs.")
    print(json.dumps({"status": "ok", "active_jobs": jobs}))
    return 0


def cmd_cancel_stuck(t, args):
    ensure_ipptool_files(t)
    jobs = active_jobs(t)
    stuck = [j for j in jobs if j.get("job-state") in ("processing-stopped", "pending-held", "processing")]
    if not args.job_id:
        if not stuck:
            print("No active jobs at the printer; nothing to cancel.")
            print(json.dumps({"status": "ok", "cancelled": []}))
            return 0
        print("Active jobs (pass --job-id N to cancel one):")
        for j in stuck:
            print("  job %s '%s' state=%s sheets-completed=%s" % (
                j.get("job-id"), j.get("job-name"), j.get("job-state"), j.get("job-media-sheets-completed")))
        print(json.dumps({"status": "listed", "jobs": stuck}))
        return 0
    t.run("sed 's/job-id 0/job-id %d/' /tmp/canon-print/canceljob.test > /tmp/canon-print/cj.test" % args.job_id)
    rc, out, _ = t.run("ipptool -tv %s /tmp/canon-print/cj.test 2>&1 | grep -E 'status-code'" % PRINTER_URI)
    ok = "successful-ok" in out
    t.run("cancel canon-%d 2>/dev/null; true" % args.job_id)
    print("Cancel printer job %d: %s" % (args.job_id, "OK" if ok else "FAILED - " + out.strip()))
    print(json.dumps({"status": "ok" if ok else "error", "cancelled": [args.job_id] if ok else []}))
    return 0 if ok else 2


def cmd_print(t, args):
    pages, size = pdf_info_local(args.file)
    kind = "envelope" if args.envelope else "letter"
    if kind == "letter" and size not in (None, "Letter"):
        print("WARNING: PDF page size is not US Letter (detected: %s); refusing to guess." % size)
        print(json.dumps({"status": "error", "reason": "not-letter", "size": size}))
        return 2
    if kind == "envelope" and size not in (None, "Env10"):
        print("WARNING: envelope PDF is not #10 size (detected: %s)." % size)
    title = args.title or os.path.basename(args.file)
    if kind == "letter":
        opts = ("-o PageSize=Letter -o InputSlot=Tray1 -o MediaType=Stationery "
                "-o ColorModel=Gray -o Duplex=None")
    else:
        opts = "-o PageSize=Env10 -o InputSlot=ByPassTray -o MediaType=Envelope -o ColorModel=Gray"
        if not args.no_rotate:
            # 2026-11-25 fix: rotate 180 so the flap ends up on top.
            opts += " -o orientation-requested=5"
    if args.dry_run:
        print("DRY RUN: would upload %s and submit: lp -d canon -t %s %s <remote>" % (args.file, shlex.quote(title), opts))
        print(json.dumps({"status": "dry-run", "pages": pages, "size": size, "kind": kind, "options": opts}))
        return 0
    ensure_ipptool_files(t)
    remote = upload(t, args.file)
    rc, out, err = t.run("lp -d canon -t %s %s %s" % (shlex.quote(title), opts, remote))
    m = re.search(r"request id is canon-(\d+)", out)
    if not m:
        print("Submit failed: %s %s" % (out, err))
        print(json.dumps({"status": "error", "reason": "submit-failed"}))
        return 2
    cups_job = int(m.group(1))
    printer_job = cups_job  # observed 2026-11-23/25: CUPS and printer job numbers match
    print("Submitted CUPS canon-%d (printer job %d): '%s', %s pages=%s. Polling..." % (
        cups_job, printer_job, title, kind, pages))
    deadline = time.time() + args.timeout
    stuck_since = None
    last = {}
    while time.time() < deadline:
        time.sleep(POLL_INTERVAL)
        last = job_attrs(t, printer_job)
        state = last.get("job-state", "")
        sheets = last.get("job-media-sheets-completed", 0)
        print("  state=%s sheets-completed=%s" % (state, sheets))
        if state == "completed":
            verdict = "printed"
            if pages and isinstance(sheets, int) and sheets < pages - 1:
                verdict = "printed-counter-low"
                print("WARNING: completed but counter %s is below pages-1 (%d); ask for a physical page count." % (sheets, pages - 1))
            print(json.dumps({"status": verdict, "cups_job": cups_job, "printer_job": printer_job,
                              "sheets_counter": sheets, "pages": pages, "kind": kind}))
            return 0
        if state in ("canceled", "aborted"):
            print(json.dumps({"status": "error", "reason": "job-" + state, "cups_job": cups_job}))
            return 2
        if state == "processing-stopped":
            if stuck_since is None:
                stuck_since = time.time()
            elif time.time() - stuck_since >= args.stuck_after:
                print("STUCK: job is processing-stopped at the printer (panel prompt - "
                      "paper/panel check needed, or a one-time OK tap for the marker hold). "
                      "Clear later with: canon_print.py cancel-stuck --job-id %d" % printer_job)
                print(json.dumps({"status": "stuck", "cups_job": cups_job, "printer_job": printer_job,
                                  "sheets_counter": sheets, "pages": pages}))
                return 3
        else:
            stuck_since = None
    print(json.dumps({"status": "timeout", "cups_job": cups_job, "printer_job": printer_job, "last": last}))
    return 4


def main():
    ap = argparse.ArgumentParser(description="Request prints on the house Canon MF650C (see module docstring).")
    ap.add_argument("--transport", default=os.environ.get("CANON_PRINT_TRANSPORT", "auto"),
                    choices=["auto", "local", "felix-vm", "direct", "jump"])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    pc = sub.add_parser("cancel-stuck")
    pc.add_argument("--job-id", type=int, default=None)
    pp = sub.add_parser("print")
    pp.add_argument("file")
    pp.add_argument("--title", default=None)
    pp.add_argument("--envelope", action="store_true")
    pp.add_argument("--no-rotate", action="store_true", help="envelope only: disable the 180-degree orientation fix")
    pp.add_argument("--dry-run", action="store_true")
    pp.add_argument("--timeout", type=int, default=300)
    pp.add_argument("--stuck-after", type=int, default=90,
                    help="seconds in processing-stopped before declaring the job stuck")
    args = ap.parse_args()
    t = pick_transport(args.transport)
    try:
        if args.cmd == "status":
            return cmd_status(t, args)
        if args.cmd == "cancel-stuck":
            return cmd_cancel_stuck(t, args)
        if args.cmd == "print":
            return cmd_print(t, args)
    except subprocess.TimeoutExpired:
        print(json.dumps({"status": "error", "reason": "transport-timeout"}))
        return 2
    except Exception as e:
        print(json.dumps({"status": "error", "reason": str(e)}))
        return 2
    return 2


if __name__ == "__main__":
    sys.exit(main())
