#!/usr/bin/env python3
"""Pointer recorder for the survey relay display.

Polls the XTEST pointer position (xdotool) and button state (xinput)
at ~30 Hz and appends timestamped rows to a CSV. Recreated 2026-11-30
from the 2026-11-11 recorder.py design (original deleted with
~/survey-relay on 2026-11-28).
"""
import csv
import os
import subprocess
import sys
import time

DISPLAY = os.environ.get("REC_DISPLAY", ":112")
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/pointer.csv"
DEVICE = os.environ.get("REC_DEVICE", "Virtual core XTEST pointer")

env = dict(os.environ, DISPLAY=DISPLAY)


def mouse_xy():
    try:
        out = subprocess.run(
            ["xdotool", "getmouselocation", "--shell"],
            env=env, capture_output=True, text=True, timeout=2,
        ).stdout
        x = y = None
        for line in out.splitlines():
            if line.startswith("X="):
                x = int(line[2:])
            elif line.startswith("Y="):
                y = int(line[2:])
        return x, y
    except Exception:
        return None, None


def buttons():
    try:
        out = subprocess.run(
            ["xinput", "query-state", DEVICE],
            env=env, capture_output=True, text=True, timeout=2,
        ).stdout
        pressed = []
        for line in out.splitlines():
            line = line.strip()
            if line.startswith("button[") and line.endswith("=down"):
                pressed.append(line.split("]")[0].split("[")[1])
        return "+".join(pressed)
    except Exception:
        return ""


def main():
    with open(OUT, "a", buffering=1) as fh:
        w = csv.writer(fh)
        w.writerow(["epoch", "x", "y", "buttons_down"])
        while True:
            t = time.time()
            x, y = mouse_xy()
            w.writerow([f"{t:.3f}", x, y, buttons()])
            dt = time.time() - t
            time.sleep(max(0.0, 0.033 - dt))


if __name__ == "__main__":
    main()
