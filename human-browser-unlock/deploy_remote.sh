#!/bin/bash
set -euo pipefail
mkdir -p /home/felix/human-unlock/shots /home/felix/.config/human-unlock-gate
# files will be decoded by caller into place before this script runs, OR this script expects b64 env?
# This script is run after files transferred.
ls -l /home/felix/human-unlock/
chmod +x /home/felix/human-unlock/gate.py /home/felix/human-unlock/gate_test.py || true
# token: generate only if missing/empty, never print
if [ ! -s /home/felix/.config/human-unlock-gate/token ]; then
  python3 -c "import secrets; open('/home/felix/.config/human-unlock-gate/token','w').write(secrets.token_hex(32)+'\n')"
  echo token_generated
else
  echo token_exists
fi
chmod 600 /home/felix/.config/human-unlock-gate/token
stat -c 'token_mode=%a token_len=%s' /home/felix/.config/human-unlock-gate/token
# install service
sudo -n install -m 644 /home/felix/human-unlock/human-unlock-gate.service /etc/systemd/system/human-unlock-gate.service
sudo -n systemctl daemon-reload
sudo -n systemctl enable --now human-unlock-gate
sleep 2
sudo -n systemctl status human-unlock-gate --no-pager || true
echo ---LISTEN---
ss -ltnp 2>/dev/null | grep 8795 || ss -ltn | grep 8795 || echo NO_LISTEN
echo ---HEALTH---
curl -sS --max-time 10 http://100.78.234.86:8795/health || echo HEALTH_FAIL
echo
echo DEPLOY_PHASE_DONE
