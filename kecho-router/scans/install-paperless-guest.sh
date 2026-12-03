#!/bin/bash
# Add Paperless-ngx to thanglong /opt/stack. Root, guest-internal. Secrets never printed.
set -e
cd /opt/stack
BK=docker-compose.yml.bak-$(date +%Y%m%d-%H%M%S)
cp docker-compose.yml "$BK"; echo "compose backed up: $BK"
UIDF=$(id -u felix); GIDS=$(getent group scans | cut -d: -f3)
echo "felix uid=$UIDF scans gid=$GIDS"
sed -e "s/__UID_FELIX__/$UIDF/" -e "s/__GID_SCANS__/$GIDS/" /home/felix/docker-compose-thanglong-full.yml > docker-compose.yml.new
docker compose -f docker-compose.yml.new config -q && echo COMPOSE-VALID
mv docker-compose.yml.new docker-compose.yml
if [ ! -f /opt/stack/.env ]; then
  DBPW=$(openssl rand -base64 24 | tr -d '/+=' | head -c 28)
  SK=$(openssl rand -base64 36 | tr -d '/+=' | head -c 40)
  ADPW=$(openssl rand -base64 18 | tr -d '/+=' | head -c 20)
  printf 'PAPERLESS_DB_PASSWORD=%s\nPAPERLESS_SECRET_KEY=%s\nPAPERLESS_ADMIN_USER=gustavo\nPAPERLESS_ADMIN_PASSWORD=%s\n' "$DBPW" "$SK" "$ADPW" > /opt/stack/.env
  chmod 600 /opt/stack/.env
  printf 'url=http://172.16.68.10:8000\nuser=gustavo\npassword=%s\nnote=Paperless admin created by Felix 2026-11-14; change it in the Paperless UI after first login.\n' "$ADPW" > /home/felix/paperless-admin-cred.txt
  chmod 600 /home/felix/paperless-admin-cred.txt; chown felix:felix /home/felix/paperless-admin-cred.txt
  unset DBPW SK ADPW
  echo "env + admin cred created"
fi
docker compose pull paperless paperless-db paperless-redis
docker compose up -d
docker compose ps
echo PAPERLESS-UP-DONE
