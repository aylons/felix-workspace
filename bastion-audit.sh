#!/bin/bash
# Read-only Bastion staging audit — runs ON bruno-home. No changes.
echo "=== bruno-home: oracle cloud agent ==="
snap services oracle-cloud-agent 2>&1 | head -6
systemctl is-active snap.oracle-cloud-agent.oracle-cloud-agent.service 2>&1
echo "--- agent journal (bastion/plugin lines) ---"
sudo -n journalctl -u snap.oracle-cloud-agent.oracle-cloud-agent.service -n 80 --no-pager 2>/dev/null | grep -iE 'bastion|plugin' | tail -8 || echo "(no journal access)"
echo "=== bruno-home: ssh surface ==="
ss -tn state established '( sport = :22 )' 2>/dev/null | head -8
echo "felix authorized_keys lines:"
wc -l < ~/.ssh/authorized_keys 2>/dev/null || echo "(none)"
echo "--- ssh/tunnel units ---"
systemctl list-units --type=service --all 2>/dev/null | grep -iE 'ssh|autossh|tunnel' | head -10
echo "--- felix ~/.ssh contents ---"
ls ~/.ssh/ 2>/dev/null
echo "=== b1 via private hop ==="
ssh -i ~/.ssh/oci-test-key -o StrictHostKeyChecking=no -o UserKnownHostsFile=/dev/null -o BatchMode=yes -o ConnectTimeout=10 ubuntu@10.0.0.186 'echo B1-REACHABLE; snap list 2>/dev/null | grep -i oracle; systemctl is-active snap.oracle-cloud-agent.oracle-cloud-agent.service 2>&1; snap services oracle-cloud-agent 2>&1 | head -6' 2>&1 | head -16
echo "=== audit done ==="
