#!/bin/bash
# Tier 1 install on bruno-vps — Felix, 2026-11-08, authorized by Gustavo
set -x
export DEBIAN_FRONTEND=noninteractive
export PATH="$HOME/.local/bin:$PATH"

# wait for any running apt/dpkg to finish (max ~3 min)
for i in $(seq 1 36); do
  if sudo -n fuser /var/lib/dpkg/lock-frontend >/dev/null 2>&1; then sleep 5; else break; fi
done

# --- convenience symlinks for Ubuntu-named binaries ---
mkdir -p ~/.local/bin
ln -sf /usr/bin/fdfind ~/.local/bin/fd
ln -sf /usr/bin/batcat ~/.local/bin/bat

# --- Firefox runtime deps (Chrome already pulled most GTK libs) ---
sudo -n apt-get install -y -qq libdbus-glib-1-2 libasound2t64 libgtk-3-0t64 libxt6t64 2>&1 | tail -2 || true

# --- uv (Astral) ---
if ! command -v uv >/dev/null 2>&1; then
  curl -LsSf https://astral.sh/uv/install.sh | sh
fi
uv --version || true

# --- yt-dlp via uv tool ---
uv tool install -U yt-dlp 2>&1 | tail -2 || true
yt-dlp --version || ~/.local/bin/yt-dlp --version || true

# --- Firefox official ARM64 build -> /opt/firefox ---
if [ ! -x /opt/firefox/firefox ]; then
  cd /tmp
  curl -L -o firefox.tar.xz "https://download.mozilla.org/?product=firefox-latest-ssl&os=linux64-aarch64&lang=en-US"
  sudo -n rm -rf /opt/firefox
  sudo -n mkdir -p /opt/firefox
  sudo -n tar -xJf firefox.tar.xz -C /opt --strip-components=0 2>/dev/null || sudo -n tar -xf firefox.tar.xz -C /opt
  rm -f firefox.tar.xz
fi
sudo -n ln -sf /opt/firefox/firefox /usr/local/bin/firefox
firefox --version || true

# --- geckodriver ARM64 ---
if ! command -v geckodriver >/dev/null 2>&1; then
  GD_VER=$(curl -s https://api.github.com/repos/mozilla/geckodriver/releases/latest | jq -r .tag_name)
  echo "geckodriver version: $GD_VER"
  cd /tmp
  curl -L -o geckodriver.tar.gz "https://github.com/mozilla/geckodriver/releases/download/${GD_VER}/geckodriver-${GD_VER}-linux-aarch64.tar.gz"
  tar -xzf geckodriver.tar.gz
  sudo -n install -m 755 geckodriver /usr/local/bin/geckodriver
  rm -f geckodriver.tar.gz geckodriver
fi
geckodriver --version | head -1 || true

# --- gost SOCKS5 server binary ---
if ! command -v gost >/dev/null 2>&1 && [ ! -x /usr/local/bin/gost ]; then
  GOST_VER=$(curl -s https://api.github.com/repos/go-gost/gost/releases/latest | jq -r .tag_name | sed 's/^v//')
  echo "gost version: $GOST_VER"
  cd /tmp
  curl -L -o gost.tgz "https://github.com/go-gost/gost/releases/download/v${GOST_VER}/gost_${GOST_VER}_linux_arm64.tar.gz"
  tar -xzf gost.tgz gost 2>/dev/null || tar -xzf gost.tgz
  sudo -n install -m 755 gost /usr/local/bin/gost
  rm -f gost.tgz gost
fi
/usr/local/bin/gost -V || true

# --- Python tools venv: patchright + playwright + scraping libs ---
uv venv ~/tools-venv --python 3.12 2>&1 | tail -2 || true
uv pip install --python ~/tools-venv/bin/python -U patchright playwright httpx beautifulsoup4 lxml requests 2>&1 | tail -3
~/tools-venv/bin/python -c "import patchright, playwright, httpx, bs4; print('py imports OK')"

# --- browsers for playwright/patchright (firefox + chromium builds) ---
~/tools-venv/bin/python -m playwright install firefox chromium 2>&1 | tail -3
~/tools-venv/bin/python -m patchright install chromium 2>&1 | tail -3 || true

echo "=== TIER1 SCRIPT DONE ==="
