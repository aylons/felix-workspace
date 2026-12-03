#!/bin/bash
# emu-shot.sh <outfile.png> [tap_x tap_y]
# Tap (optional) on emulator-5572, screenshot it, save the PNG locally.
# Talks to VM 201 via the Proxmox guest agent (no SSH needed).
set -e
OUT=$1; TX=$2; TY=$3
TAP=""
if [ -n "$TX" ]; then TAP="adb -s emulator-5572 shell input tap $TX $TY; sleep 2;"; fi
ssh -F ~/workspace/android-dev-saopaulo/ssh-config saopaulo-jump "qm guest exec 201 -- sudo -u felix bash -c \"source ~/.android-dev-env; $TAP adb -s emulator-5572 exec-out screencap -p > /tmp/shot.png; base64 -w0 /tmp/shot.png\"" > /tmp/shot-b64.json
python3 - "$OUT" <<'PYEOF'
import json, base64, sys
d = json.load(open('/tmp/shot-b64.json'))
if d.get('out-truncated'):
    print('WARNING: screenshot truncated', file=sys.stderr)
data = base64.b64decode(d.get('out-data',''))
open(sys.argv[1],'wb').write(data)
print('saved', sys.argv[1], len(data), 'bytes')
PYEOF
