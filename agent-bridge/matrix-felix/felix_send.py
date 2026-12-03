#!/usr/bin/env python3
"""Queue a message (or key request) for Felix's E2E daemon — the ONLY way
to send since 2026-11-15. Standalone on purpose (stdlib only, any python3):
it never imports mautrix, never opens the crypto store and never calls
/sync; it drops a job JSON into the daemon's outbox.

Usage:
  felix_send.py <room_id> <textfile> [--wait SECONDS]
  felix_send.py --key-request <job.json> [--wait SECONDS]

--wait polls ~/.config/felix-matrix/sent-e2e.log for the job's result and
prints it (event_id for messages).
"""
import json, os, secrets, sys, time

CFG = os.path.expanduser("~/.config/felix-matrix")
OUTBOX = os.path.join(CFG, "outbox")
SENT_LOG = os.path.join(CFG, "sent-e2e.log")


def drop_job(job):
    os.makedirs(OUTBOX, exist_ok=True)
    job.setdefault("id", f"{int(time.time() * 1000)}-{secrets.token_hex(3)}")
    path = os.path.join(OUTBOX, job["id"] + ".json")
    with open(path, "w") as f:
        json.dump(job, f)
    return job["id"]


def wait_result(job_id, seconds):
    deadline = time.time() + seconds
    seen = 0
    while time.time() < deadline:
        try:
            with open(SENT_LOG) as f:
                lines = f.readlines()
        except OSError:
            lines = []
        for line in lines[seen:]:
            seen += 1
            try:
                rec = json.loads(line)
            except Exception:
                continue
            if rec.get("id") == job_id:
                return rec
        time.sleep(1)
    return None


if __name__ == "__main__":
    argv = sys.argv[1:]
    wait = 0
    if "--wait" in argv:
        i = argv.index("--wait")
        wait = int(argv[i + 1])
        del argv[i:i + 2]
    if argv and argv[0] == "--key-request":
        with open(argv[1]) as f:
            job = json.load(f)
        job["type"] = "key_request"
        jid = drop_job(job)
        print(f"Queued key request (job {jid}).")
    else:
        with open(argv[1]) as f:
            body = f.read()
        jid = drop_job({"type": "message", "room": argv[0], "body": body})
        print(f"Queued for the E2E daemon (job {jid}).")
    if wait:
        rec = wait_result(jid, wait)
        print("Result:", json.dumps(rec) if rec else
              f"no result yet (check {SENT_LOG})")
