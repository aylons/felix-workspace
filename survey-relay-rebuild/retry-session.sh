#!/bin/bash
# Solo retry for 26-116 (2026-11-30 afternoon): replicate Felix's morning
# failed-entry conditions as faithfully as possible:
#   - felix-ts-exit exit node = kecho (residential egress 207.181.230.37)
#   - FRESH disposable clone of the human-browser profile snapshot,
#     session restore stripped (same as /tmp/survey112_setup.sh)
#   - Firefox launched NORMALLY inside the exit netns with DNS fix, MOZ_LOG on
#   - all recorders running (new dir 2026-11-30-26-116-retry)
# Driving happens separately (xdotool, Felix-style) after this script.
set -x
export HOME=/home/felix
REC=/home/felix/survey-record/2026-11-30-26-116-retry
URL='https://surveys.accelerantresearch.com/s3/90d52b62d300/i-D3mLnVu7ABkVUb9mk3-9180087/?sguid=D3mLnVu7ABkVUb9mk3'
mkdir -p "$REC"
date -Is > "$REC/session-start.txt"
hostname >> "$REC/session-start.txt"
echo "url=$URL (project 26-116, SOLO RETRY)" >> "$REC/session-start.txt"
echo "profile=/home/felix/survey-112-profile (fresh clone of human-browser-profile.fresh-2026-11-21)" >> "$REC/session-start.txt"

# 1. Exit node -> kecho (restore owed after: tailscale set --exit-node=)
sudo -n docker exec felix-ts-exit tailscale set --exit-node=kecho
echo "exit node set to kecho for retry; RESTORE OWED after session" >> "$REC/session-start.txt"

# 2. Fresh disposable profile clone, session restore stripped
rm -rf /home/felix/survey-112-profile
cp -a /home/felix/.config/human-browser-profile.fresh-2026-11-21 /home/felix/survey-112-profile
cd /home/felix/survey-112-profile
rm -f sessionstore.jsonlz4 sessionCheckpoints.json parent.lock .parentlock lock
rm -rf sessionstore-backups
cat > user.js <<'EOF'
user_pref("browser.sessionstore.resume_from_crash", false);
user_pref("browser.sessionstore.max_resumed_crashes", 0);
user_pref("browser.startup.page", 0);
user_pref("browser.shell.checkDefaultBrowser", false);
user_pref("browser.tabs.warnOnClose", false);
user_pref("datareporting.policy.dataSubmissionEnabled", false);
EOF
cd /home/felix

# 3. Xvfb :112 + x11vnc 5903 (restart; both were stopped with the prior session)
pgrep -f "Xvfb :112" >/dev/null || (setsid Xvfb :112 -screen 0 1920x1080x24 -ac -nolisten tcp >/tmp/xvfb112.log 2>&1 &)
sleep 1
pgrep -f "x11vnc.*:112" >/dev/null || (setsid x11vnc -display :112 -forever -shared -nopw -listen 127.0.0.1 -rfbport 5903 >/tmp/x11vnc112.log 2>&1 &)
sleep 1
pgrep -f "websockify.*6086" >/dev/null || (setsid websockify --web /usr/share/novnc 100.78.234.86:6086 127.0.0.1:5903 >"$REC/websockify.log" 2>&1 &)
sleep 1

# 4. Egress check inside the exit netns (with DNS fix)
PID=$(sudo -n docker inspect -f '{{.State.Pid}}' felix-ts-exit)
printf 'nameserver 1.1.1.1\nnameserver 8.8.8.8\noptions edns0 trust-ad\n' > /tmp/resolv-survey.conf
EGRESS=$(sudo -n nsenter -t "$PID" -n unshare -m bash -c 'mount --make-rprivate /; mount --bind /tmp/resolv-survey.conf /etc/resolv.conf; curl -s --max-time 12 https://ifconfig.me')
echo "egress_ip=$EGRESS" >> "$REC/session-start.txt"

# 5. Recorders
setsid ffmpeg -y -f x11grab -video_size 1920x1080 -framerate 10 -i :112 -c:v libx264 -preset veryfast -pix_fmt yuv420p "$REC/screen.mp4" >"$REC/ffmpeg.log" 2>&1 &
setsid python3 /home/felix/survey-record/recorder.py "$REC/pointer.csv" >"$REC/recorder.log" 2>&1 &
setsid sudo -n nsenter -t "$PID" -n tcpdump -i any -s 0 -w "$REC/traffic.pcap" >"$REC/tcpdump.log" 2>&1 &
sleep 2

# 6. Launch Firefox normally inside the netns (launch3 pattern, MOZ_LOG on)
sudo -n nsenter -t "$PID" -n unshare -m bash -c '
  mount --make-rprivate /
  mount --bind /tmp/resolv-survey.conf /etc/resolv.conf
  su -s /bin/bash felix -c "MOZ_LOG=timestamp,nsHttp:3,nsSocketTransport:3 MOZ_LOG_FILE='"$REC"'/mozhttp.log DISPLAY=:112 setsid /opt/firefox/firefox --profile /home/felix/survey-112-profile --no-remote \"'"$URL"'\" >'"$REC"'/firefox-stdout.log 2>&1 &"
'
sleep 15
DISPLAY=:112 scrot "$REC/launch-screenshot.png"
ls -la "$REC"
echo RETRY_SETUP_DONE
