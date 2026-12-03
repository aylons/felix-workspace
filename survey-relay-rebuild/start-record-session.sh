#!/bin/bash
# Stand up the recorded survey-relay session for project 26-116 (2026-11-30).
# Xvfb :112 + x11vnc (rfb 5903, localhost) + noVNC on the tailnet (:6086),
# then start ALL recorders BEFORE Firefox launches:
#   - ffmpeg x11grab screen recording
#   - pointer/button CSV recorder
#   - tcpdump inside the felix-ts-exit netns (timing/endpoint pcap)
# Firefox itself is started separately by ff112_launch3.sh (MOZ_LOG on).
set -x
export HOME=/home/felix
REC=/home/felix/survey-record/2026-11-30-26-116
mkdir -p "$REC"
date -Is > "$REC/session-start.txt"
hostname >> "$REC/session-start.txt"
echo "url=https://surveys.accelerantresearch.com/s3/90d52b62d300/ (project 26-116)" >> "$REC/session-start.txt"
echo "profile=/home/felix/survey-112-profile" >> "$REC/session-start.txt"

# 1. Xvfb :112 if not running
pgrep -f "Xvfb :112" >/dev/null || (setsid Xvfb :112 -screen 0 1920x1080x24 -ac -nolisten tcp >/tmp/xvfb112.log 2>&1 &)
sleep 1

# 2. x11vnc for :112, localhost like the other displays
pgrep -f "x11vnc.*:112" >/dev/null || (setsid x11vnc -display :112 -forever -shared -nopw -listen 127.0.0.1 -rfbport 5903 >/tmp/x11vnc112.log 2>&1 &)
sleep 1

# 3. noVNC web view on the tailnet -> 5903
pgrep -f "websockify.*6086" >/dev/null || (setsid websockify --web /usr/share/novnc 100.78.234.86:6086 127.0.0.1:5903 >"$REC/websockify.log" 2>&1 &)
sleep 1

# 4. Egress check inside the exit netns (with the DNS fix applied)
PID=$(sudo -n docker inspect -f '{{.State.Pid}}' felix-ts-exit)
printf 'nameserver 1.1.1.1\nnameserver 8.8.8.8\noptions edns0 trust-ad\n' > /tmp/resolv-survey.conf
EGRESS=$(sudo -n nsenter -t "$PID" -n unshare -m bash -c 'mount --make-rprivate /; mount --bind /tmp/resolv-survey.conf /etc/resolv.conf; curl -s --max-time 12 https://ifconfig.me')
echo "egress_ip=$EGRESS" >> "$REC/session-start.txt"

# 5. Screen recording (10 fps x11grab)
pgrep -f "x11grab" >/dev/null || (setsid ffmpeg -y -f x11grab -video_size 1920x1080 -framerate 10 -i :112 -c:v libx264 -preset veryfast -pix_fmt yuv420p "$REC/screen.mp4" >"$REC/ffmpeg.log" 2>&1 &)

# 6. Pointer recorder
pgrep -f "recorder.py" >/dev/null || (setsid python3 /home/felix/survey-record/recorder.py "$REC/pointer.csv" >"$REC/recorder.log" 2>&1 &)

# 7. tcpdump inside the exit netns
pgrep -f "tcpdump.*traffic.pcap" >/dev/null || (setsid sudo -n nsenter -t "$PID" -n tcpdump -i any -s 0 -w "$REC/traffic.pcap" >"$REC/tcpdump.log" 2>&1 &)

sleep 3
ls -la "$REC"
echo START_DONE
