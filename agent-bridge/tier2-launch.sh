#!/bin/bash
# Tier 2 launch on bruno-vps — Felix, 2026-11-08, at Gustavo's direction.
# Docker services bound to localhost + tailnet IP only (never 0.0.0.0).
set -x
D="sudo -n docker"
TS=100.78.234.86
mkdir -p ~/tier2

# ---------- changedetection.io (5000) ----------
$D rm -f changedetection >/dev/null 2>&1 || true
$D volume create cd-data >/dev/null
$D pull dgtlmoon/changedetection.io:latest
$D run -d --name changedetection --restart unless-stopped \
  -p 127.0.0.1:5000:5000 -p $TS:5000:5000 \
  -v cd-data:/datastore dgtlmoon/changedetection.io:latest

# ---------- SearXNG (8888) ----------
mkdir -p ~/tier2/searxng && chmod 700 ~/tier2/searxng
if [ ! -f ~/tier2/searxng/settings.yml ]; then
  SECRET=$(openssl rand -hex 32)
  cat > ~/tier2/searxng/settings.yml <<EOF
use_default_settings: true
general:
  instance_name: "Felix SearXNG"
search:
  safe_search: 0
  formats:
    - html
    - json
server:
  port: 8080
  bind_address: "0.0.0.0"
  secret_key: "$SECRET"
  image_proxy: true
EOF
  chmod 600 ~/tier2/searxng/settings.yml
fi
$D rm -f searxng >/dev/null 2>&1 || true
$D pull searxng/searxng:latest
$D run -d --name searxng --restart unless-stopped \
  -p 127.0.0.1:8888:8080 -p $TS:8888:8080 \
  -v /home/felix/tier2/searxng:/etc/searxng:rw \
  --cap-drop ALL --cap-add CHOWN --cap-add SETGID --cap-add SETUID \
  searxng/searxng:latest

# ---------- Uptime Kuma (3002; 3001 is taken) ----------
$D rm -f uptime-kuma >/dev/null 2>&1 || true
$D volume create uptime-kuma-data >/dev/null
$D pull louislam/uptime-kuma:1
$D run -d --name uptime-kuma --restart unless-stopped \
  -p 127.0.0.1:3002:3001 -p $TS:3002:3001 \
  -v uptime-kuma-data:/app/data louislam/uptime-kuma:1

# ---------- ArchiveBox (8003; 8000 is taken) ----------
mkdir -p ~/archivebox-data && chown -R $(id -u):$(id -g) ~/archivebox-data 2>/dev/null || true
$D pull archivebox/archivebox:latest
$D run --rm -v /home/felix/archivebox-data:/data archivebox/archivebox:latest version
$D run --rm -v /home/felix/archivebox-data:/data archivebox/archivebox:latest init --setup || \
$D run --rm -v /home/felix/archivebox-data:/data archivebox/archivebox:latest init
$D rm -f archivebox >/dev/null 2>&1 || true
$D run -d --name archivebox --restart unless-stopped \
  -p 127.0.0.1:8003:8000 -p $TS:8003:8000 \
  -v /home/felix/archivebox-data:/data archivebox/archivebox:latest server --quick-init 0.0.0.0:8000 || \
$D run -d --name archivebox --restart unless-stopped \
  -p 127.0.0.1:8003:8000 -p $TS:8003:8000 \
  -v /home/felix/archivebox-data:/data archivebox/archivebox:latest

sleep 25
echo "=== CONTAINERS ==="
$D ps --format "{{.Names}} | {{.Image}} | {{.Status}} | {{.Ports}}"
echo "=== HTTP CHECKS ==="
for u in "http://127.0.0.1:5000 changedetection" "http://127.0.0.1:8888 searxng" "http://127.0.0.1:3002 uptime-kuma" "http://127.0.0.1:8003 archivebox"; do
  set -- $u; code=$(curl -s -o /dev/null -w "%{http_code}" --max-time 15 "$1" || echo FAIL)
  echo "$2 -> $code"
done
echo "=== SEARXNG JSON API ==="
curl -s --max-time 20 "http://127.0.0.1:8888/search?q=chicago+tool+library&format=json" | head -c 200; echo
echo "=== TIER2 LAUNCH DONE ==="
