#!/bin/bash
# Launch the survey Firefox inside the felix-ts-exit netns (kecho/residential
# egress) with the resolv.conf bind-mount fix, MOZ_LOG HTTP logging enabled,
# on the NEW 26-116 survey URL. Based on /tmp/ff112_launch2.sh (2026-11-30).
set -x
REC=/home/felix/survey-record/2026-11-30-26-116
URL='https://surveys.accelerantresearch.com/s3/90d52b62d300/i-D3mLnVu7ABkVUb9mk3-9180087/?sguid=D3mLnVu7ABkVUb9mk3'
printf 'nameserver 1.1.1.1\nnameserver 8.8.8.8\noptions edns0 trust-ad\n' > /tmp/resolv-survey.conf
PID=$(sudo -n docker inspect -f '{{.State.Pid}}' felix-ts-exit)
sudo -n nsenter -t "$PID" -n unshare -m bash -c '
  mount --make-rprivate /
  mount --bind /tmp/resolv-survey.conf /etc/resolv.conf
  su -s /bin/bash felix -c "MOZ_LOG=timestamp,nsHttp:3,nsSocketTransport:3 MOZ_LOG_FILE='"$REC"'/mozhttp.log DISPLAY=:112 setsid /opt/firefox/firefox --profile /home/felix/survey-112-profile --no-remote \"'"$URL"'\" >'"$REC"'/firefox-stdout.log 2>&1 &"
'
sleep 15
DISPLAY=:112 scrot "$REC/launch-screenshot.png"
ls -la "$REC/launch-screenshot.png"
echo LAUNCH3_DONE
