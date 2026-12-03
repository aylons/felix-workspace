#!/bin/bash
# Scan landing setup INSIDE thanglong guest. Guest-internal only; LAN cannot reach
# SMB until Gustavo approves the nft 445 gate. Run as root. Never prints the SMB password.
set -x
export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get install -y sane-airscan sane-utils samba smbclient
# --- landing dir + group ---
getent group scans >/dev/null || groupadd scans
id scanpush >/dev/null 2>&1 || useradd -M -N -s /usr/sbin/nologin -G scans scanpush  # NOT "scanner": SANE owns that group name, useradd refuses
usermod -aG scans felix
mkdir -p /srv/scans
chown root:scans /srv/scans
chmod 2775 /srv/scans
# --- dedicated SMB account for the scanner to push into (and Gustavo to pull with) ---
CRED=/home/felix/scan-smb-cred.txt
if [ ! -f "$CRED" ]; then
  PW=$(openssl rand -base64 18 | tr -d '/+=' | head -c 20)
  printf 'server=172.16.68.10\nshare=scans\nuser=scanpush\npassword=%s\npath=/srv/scans\n' "$PW" > "$CRED"
  chmod 600 "$CRED"; chown felix:felix "$CRED"
  printf '%s\n%s\n' "$PW" "$PW" | smbpasswd -a -s scanpush
  unset PW
fi
smbpasswd -e scanpush
# --- share definition (idempotent) ---
grep -q '^\[scans\]' /etc/samba/smb.conf || cat >> /etc/samba/smb.conf <<'EOF'

[scans]
   comment = Scanner inbox (thanglong)
   path = /srv/scans
   browseable = yes
   read only = no
   valid users = scanpush felix
   force group = scans
   create mask = 0664
   directory mask = 2775
EOF
testparm -s >/dev/null && echo SMB-CONFIG-OK
systemctl enable --now smbd
systemctl restart smbd
sleep 2
echo "=== VERIFY ==="
systemctl is-active smbd
ss -ltn | grep -E '445|139'
scanimage --version | head -1
ls -la /etc/sane.d/airscan.conf 2>/dev/null; grep -c airscan /etc/sane.d/dll.conf 2>/dev/null || true
echo "INSTALL-SCANS-DONE"
