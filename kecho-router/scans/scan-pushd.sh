#!/bin/bash
# scan-pushd: EVENT-DRIVEN scan delivery, runs in thanglong as a systemd daemon.
# Replaces the 5-minute timer (Gustavo, 2026-11-14: no cron/timer for scans,
# five minutes is a lot for an interactive task - push as soon as a file lands).
#   Stage 1: a file finishes landing in /srv/scans (close_write) -> upload the
#            RAW scan to Dropbox immediately (Scanner/<stem>.pdf, or the raw
#            image under its own extension as the visible intermediate state).
#   Stage 2: Paperless writes the OCR archive PDF -> upload it to
#            Scanner/<stem>.pdf, OVERWRITING the raw PDF (or replacing a raw
#            image intermediate, which is then removed from Dropbox).
#   Side outputs that are real documents follow the same rule; genuinely temp /
#   internal files (Paperless thumbnails, db/redis data, *.tmp/*.part, dotfiles)
#   are never uploaded.
#   Purge: upload-confirmed documents older than RETENTION_DAYS are deleted via
#   the Paperless API - swept at startup and after each archive push (no timer).
set -u
export HOME=/root
STATE=/var/lib/scan-deliver
mkdir -p "$STATE"
MANIFEST="$STATE/manifest.tsv"        # id \t dropbox_path \t sha256 \t uploaded_epoch \t purged_epoch
RAWMAP="$STATE/rawmap.tsv"            # stem \t dropbox_path \t epoch
touch "$MANIFEST" "$RAWMAP"
LOG="$STATE/push.log"
RETENTION_DAYS=30
REMOTE=dropbox:Scanner
RAWDIR=/srv/scans
MEDIA=$(find /var/lib/docker/volumes -type d -path '*paperless-media/_data/documents/archive' 2>/dev/null | head -1)
ARCHDIR="${MEDIA:-/var/lib/docker/volumes/stack_paperless-media/_data/documents/archive}"
CRED=/home/felix/paperless-admin-cred.txt
API=http://172.16.68.10:8000/api
log(){ echo "$(date '+%F %T') $*" >> "$LOG"; echo "$*"; }

wait_for_remote(){
  if rclone listremotes 2>/dev/null | grep -q '^dropbox:'; then return 0; fi
  log "pushd: dropbox remote not configured - watching /root/.config/rclone for it"
  mkdir -p /root/.config/rclone
  while ! rclone listremotes 2>/dev/null | grep -q '^dropbox:'; do
    inotifywait -qq -t 30 -e close_write,create,moved_to /root/.config/rclone 2>/dev/null
  done
  log "pushd: dropbox remote appeared - delivery live"
}
api(){ curl -s -u "$(grep '^user=' $CRED | cut -d= -f2-):$(grep '^password=' $CRED | cut -d= -f2-)" "$@"; }
push_file(){ # local dest -> 0 ok (size-verified)
  local src="$1" dest="$2" size rsize
  size=$(stat -c%s "$src")
  rclone copyto "$src" "$dest" 2>>"$LOG" || { log "push FAILED $dest"; return 1; }
  rsize=$(rclone lsjson "$dest" 2>/dev/null | python3 -c 'import sys,json; a=json.load(sys.stdin); print(a[0]["Size"] if a else -1)' 2>/dev/null)
  [ "$rsize" = "$size" ] || { log "push SIZE MISMATCH $dest local=$size remote=$rsize"; return 1; }
  log "pushed $dest (${size}B, verified)"
  return 0
}
handle_raw(){
  local f="$1" name stem ext dest
  name=$(basename "$f"); stem="${name%.*}"; ext=$(printf '%s' "${name##*.}" | tr 'A-Z' 'a-z')
  case "$name" in .*|*.tmp|*.part|*.crdownload) return 0;; esac
  [ -f "$f" ] || return 0
  if [ "$ext" = "pdf" ]; then dest="dropbox:Scanner/$stem.pdf"; else dest="dropbox:Scanner/$name"; fi
  if push_file "$f" "$dest"; then
    grep -v "^$stem	" "$RAWMAP" > "$RAWMAP.tmp" 2>/dev/null; mv "$RAWMAP.tmp" "$RAWMAP"
    printf '%s\t%s\t%s\n' "$stem" "$dest" "$(date +%s)" >> "$RAWMAP"
  fi
}
handle_archive(){
  local f="$1" base id meta orig stem dest sha rawpath
  base=$(basename "$f" .pdf); id=$((10#$base)) 2>/dev/null || return 0
  meta=$(api "$API/documents/$id/")
  orig=$(printf '%s' "$meta" | python3 -c 'import sys,json; print(json.load(sys.stdin).get("original_file_name") or "")' 2>/dev/null)
  stem="${orig%.*}"; [ -n "$stem" ] || stem="scan-$id"
  dest="dropbox:Scanner/$stem.pdf"
  sha=$(sha256sum "$f" | cut -d' ' -f1)
  if push_file "$f" "$dest"; then
    rawpath=$(awk -F'\t' -v s="$stem" '$1==s{print $2}' "$RAWMAP" | tail -1)
    if [ -n "$rawpath" ] && [ "$rawpath" != "$dest" ]; then
      rclone deletefile "$rawpath" 2>>"$LOG" && log "removed raw intermediate $rawpath (replaced by OCR pdf)"
      grep -v "^$stem	" "$RAWMAP" > "$RAWMAP.tmp" 2>/dev/null; mv "$RAWMAP.tmp" "$RAWMAP"
    fi
    grep -v "^$id	" "$MANIFEST" > "$MANIFEST.tmp" 2>/dev/null; mv "$MANIFEST.tmp" "$MANIFEST"
    printf '%s\t%s\t%s\t%s\t\n' "$id" "$dest" "$sha" "$(date +%s)" >> "$MANIFEST"
    purge_sweep
  fi
}
purge_sweep(){
  local now cutoff id dest sha up purged code
  now=$(date +%s); cutoff=$(( now - RETENTION_DAYS*86400 ))
  while IFS=$'\t' read -r id dest sha up purged; do
    [ -n "${id:-}" ] || continue; [ -n "${purged:-}" ] && continue; [ "${up:-0}" -lt "$cutoff" ] || continue
    code=$(curl -s -o /dev/null -w '%{http_code}' -X DELETE -u "$(grep '^user=' $CRED | cut -d= -f2-):$(grep '^password=' $CRED | cut -d= -f2-)" "$API/documents/$id/")
    if [ "$code" = "204" ]; then
      awk -v i="$id" -v n="$now" 'BEGIN{FS=OFS="\t"} $1==i{$5=n} {print}' "$MANIFEST" > "$MANIFEST.tmp" && mv "$MANIFEST.tmp" "$MANIFEST"
      log "purged doc $id (retention ${RETENTION_DAYS}d)"
    else
      log "purge doc $id -> HTTP $code, left in place"
    fi
  done < "$MANIFEST"
}
sweep_existing(){
  local f
  for f in "$RAWDIR"/*; do [ -f "$f" ] && handle_raw "$f"; done
  for f in "$ARCHDIR"/*.pdf; do [ -f "$f" ] && handle_archive "$f"; done
  purge_sweep
}
wait_for_remote
sweep_existing
log "pushd: watching $RAWDIR and $ARCHDIR"
inotifywait -m -q -e close_write,moved_to --format '%w %f' "$RAWDIR" "$ARCHDIR" 2>/dev/null | while read -r dir file; do
  case "$dir" in
    "$RAWDIR"*) handle_raw "$dir$file" ;;
    "$ARCHDIR"*) case "$file" in *.pdf) handle_archive "$dir$file" ;; esac ;;
  esac
done
