#!/usr/bin/env python3
"""Call-recording intake pipeline (Felix).

Pulls completed call recordings from the Syncthing landing folder on
bruno-home (/home/aylons/Syncthing/CallRecordings, folder id
felix-call-recordings, receive-only there), transcribes each new file
locally with faster-whisper, and files audio + transcript under
~/workspace/phone_transcripts/auto-<slug>/.

State: ~/workspace/call-recording-pipeline/state.json (name+size -> done)
Stdout: one JSON object per newly processed file, plus a summary line.
Safe to re-run: processed files are skipped.
"""
import hashlib, json, os, re, shutil, subprocess, sys, time

BASE = os.path.expanduser("~/workspace/call-recording-pipeline")
INBOX = os.path.join(BASE, "inbox")
STATE = os.path.join(BASE, "state.json")
OUTROOT = os.path.expanduser("~/workspace/phone_transcripts")
SSH = ["ssh", "-o", "ConnectTimeout=15",
       "-o", "UserKnownHostsFile=/home/hatch/.ssh/known_hosts",
       "-o", "ProxyCommand=python3 /home/hatch/workspace/agent-bridge/tsconnect.py %h %p",
       "-i", "/home/hatch/.ssh/id_ed25519"]
REMOTE = "felix@100.78.234.86:/home/aylons/Syncthing/CallRecordings/"
VENV_PY = os.path.expanduser("~/workspace/kitchen-recording-2026-11-25/venv/bin/python")
MODELS = os.path.expanduser("~/workspace/kitchen-recording-2026-11-25/models")
AUDIO_EXT = {".m4a", ".wav", ".mp3", ".ogg", ".opus", ".amr", ".3gp", ".aac", ".flac"}

TRANSCRIBE = r"""
import json, sys
from faster_whisper import WhisperModel
path, models = sys.argv[1], sys.argv[2]
model = WhisperModel("medium", device="cpu", compute_type="int8",
                     cpu_threads=2, download_root=models)
segs, info = model.transcribe(path, vad_filter=True, beam_size=5)
rows = [{"start": s.start, "end": s.end, "text": s.text.strip()} for s in segs]
print(json.dumps({"language": info.language,
                  "language_probability": info.language_probability,
                  "segments": rows}, ensure_ascii=False))
"""

def slugify(name):
    stem = os.path.splitext(name)[0]
    s = re.sub(r"[^A-Za-z0-9]+", "-", stem).strip("-").lower()
    return s[:80] or "call"

def fmt(t):
    m, s = divmod(int(t), 60)
    return f"{m:02d}:{s:02d}"

def main():
    os.makedirs(INBOX, exist_ok=True)
    os.makedirs(OUTROOT, exist_ok=True)
    state = {}
    if os.path.exists(STATE):
        state = json.load(open(STATE))
    # 1. Pull (rsync only transfers new/changed; Syncthing temp files excluded)
    r = subprocess.run(["rsync", "-rltz", "-e", os.path.join(BASE, "rsync-ssh.sh"),
                        "--exclude=.stfolder", "--exclude=.stversions",
                        "--exclude=.syncthing.*", "--exclude=*.tmp",
                        REMOTE, INBOX + "/"],
                       capture_output=True, text=True, timeout=300)
    if r.returncode != 0:
        print(json.dumps({"error": "rsync failed", "stderr": r.stderr[-500:]}))
        return 1
    done = []
    for name in sorted(os.listdir(INBOX)):
        path = os.path.join(INBOX, name)
        if not os.path.isfile(path) or os.path.splitext(name)[1].lower() not in AUDIO_EXT:
            continue
        key = f"{name}:{os.path.getsize(path)}"
        if key in state:
            continue
        # 2. File + transcribe
        outdir = os.path.join(OUTROOT, "auto-" + slugify(name))
        os.makedirs(outdir, exist_ok=True)
        local_audio = os.path.join(outdir, name)
        shutil.copy2(path, local_audio)
        sha = hashlib.sha256(open(local_audio, "rb").read()).hexdigest()
        dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                              "format=duration", "-of", "json", local_audio],
                             capture_output=True, text=True)
        try:
            duration = float(json.loads(dur.stdout)["format"]["duration"])
        except Exception:
            duration = None
        tr = subprocess.run([VENV_PY, "-c", TRANSCRIBE, local_audio, MODELS],
                            capture_output=True, text=True, timeout=3600)
        if tr.returncode != 0:
            print(json.dumps({"file": name, "error": "transcribe failed",
                              "stderr": tr.stderr[-500:]}))
            continue
        result = json.loads(tr.stdout.strip().splitlines()[-1])
        with open(os.path.join(outdir, "transcript.txt"), "w") as f:
            f.write(f"# Call recording: {name}\n# language: {result['language']} "
                    f"({result['language_probability']:.2f})\n\n")
            for s in result["segments"]:
                f.write(f"[{fmt(s['start'])}-{fmt(s['end'])}] {s['text']}\n")
        meta = {"source_file": name, "sha256": sha, "duration_s": duration,
                "language": result["language"],
                "segments": len(result["segments"]),
                "processed_at": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
                "audio": local_audio,
                "transcript": os.path.join(outdir, "transcript.txt")}
        with open(os.path.join(outdir, "metadata.json"), "w") as f:
            json.dump(meta, f, indent=1)
        state[key] = meta
        with open(STATE, "w") as f:
            json.dump(state, f, indent=1)
        done.append(meta)
        print(json.dumps({"processed": meta}))
    print(json.dumps({"summary": f"{len(done)} new file(s) processed"}))
    return 0

if __name__ == "__main__":
    sys.exit(main())
