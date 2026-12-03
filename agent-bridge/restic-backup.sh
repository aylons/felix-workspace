#!/bin/bash
# Felix: restic backup of the felix-browser Chrome profile (bruno-vps).
# Repo is LOCAL (same disk) — protects against profile corruption/deletion,
# not disk loss. Encrypted with the password in ~/.config/felix-restic/pass.
set -e
export RESTIC_PASSWORD_FILE=/home/felix/.config/felix-restic/pass
export RESTIC_REPOSITORY=/home/felix/backups/restic-chrome
restic backup /home/felix/.config/chrome-felix \
  --exclude 'Cache' --exclude 'Code Cache' --exclude 'GPUCache' \
  --exclude 'CacheStorage' --exclude 'Crashpad' --tag chrome-felix
restic forget --tag chrome-felix --keep-daily 7 --prune
