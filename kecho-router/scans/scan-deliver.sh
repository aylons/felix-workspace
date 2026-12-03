#!/bin/bash
# scan-deliver: runs in thanglong guest (systemd timer, every 5 min, nice/ionice).
# 1) For every Paperless ARCHIVE pdf (the OCR'd, text-layer version) not yet in the
#    manifest: upload one-way to Dropbox /Scanner/<year>/ via rclone (NO local
#    Dropbox folder, NO sync daemon; rclone push only, bandwidth-limited).
# 2) Verify each upload (size match via rclone lsjson) before recording it.
# 3) Purge: documents whose upload is confirmed AND older than RETENTION_DAYS are
#    deleted through the Paperless API (record + local files), so thanglong's disk
#    only ever holds a rolling window. Manifest (small text log) is the only trace.
# No Dropbox remote configured yet -> log once per run and exit 0 (waiting state).
set -u
export HOME=/root
STATE=/var/lib/scan-deliver
mkdir -p "$STATE"
MANIFEST="$STATE/manifest.tsv"          # doc_id \t dropbox_path \t sha256 \t uploaded_epoch \t purged_epoch
touch "$MANIFEST"
RETENTION_DAYS=30
REMOTE=dropbox:Scanner
MEDIA=/var/lib/docker/volumes/stack_paperless-media/_data/documents/archive
[ -d "$MEDIA" ] || MEDIA=$(find /var/lib/docker/volumes -type d -path '*paperless-media/_data/documents/archive' 2>/dev/null | head -1)
[ -n "${MEDIA:-}" ] && [ -d "$MEDIA" ] || { echo "deliver: archive dir not found"; exit 0; }
if ! rclone listremotes 2>/dev/null | grep -q '^dropbox:'; then
  echo "deliver: dropbox remote not configured yet (Gustavo OAuth step pending) - skipping"
  exit 0
fi
CRED=/home/felix/paperless-admin-cred.txt
PUSER=$(grep '^user=' "$CRED" | cut -d= -f2-)
PPASS=$(grep '^password=' "$CRED" | cut -d= -f2-)
API=http://172.16.68.10:8000/api
now=$(date +%s)
# --- upload new archive pdfs ---
find "$MEDIA" -name '*.pdf' -mmin +3 -type f | while read -r f; do
  base=$(basename "$f" .pdf)
  id=$((10#$base)) 2>/dev/null || continue
  grep -q "^$id	" "$MANIFEST" && continue
  meta=$(curl -s -u "$PUSER:$PPASS" "$API/documents/$id/" 2>/dev/null)
  title=$(printf '%s' "$meta" | python3 -c 'import sys,json; d=json.load(sys.stdin); print(d.get("title") or "")' 2>/dev/null)
  created=$(printf '%s' "$meta" | python3 -c 'import sys,json; d=json.load(sys.stdin); print((d.get("created") or "")[:10])' 2>/dev/null)
  year=${created%%-*}; [ -n "$year" ] || year=$(date +%Y)
  safe=$(printf '%s' "$title" | tr '/\\:*?"<>|' '_________' | head -c 80)
  [ -n "$safe" ] || safe="scan-$id"
  dest="$REMOTE/$year/$safe.pdf"
  sha=$(sha256sum "$f" | cut -d' ' -f1)
  size=$(stat -c%s "$f")
  if rclone copyto --bwlimit 5M "$f" "$dest" 2>>"$STATE/deliver.log"; then
    rsize=$(rclone lsjson "$dest" 2>/dev/null | python3 -c 'import sys,json; a=json.load(sys.stdin); print(a[0]["Size"] if a else -1)' 2>/dev/null)
    if [ "$rsize" = "$size" ]; then
      printf '%s\t%s\t%s\t%s\t\n' "$id" "$dest" "$sha" "$now" >> "$MANIFEST"
      echo "deliver: uploaded doc $id -> $dest (size verified)" >> "$STATE/deliver.log"
    else
      echo "deliver: SIZE MISMATCH doc $id (local $size vs remote $rsize) - not recorded, will retry" >> "$STATE/deliver.log"
    fi
  else
    echo "deliver: upload FAILED doc $id - will retry next run" >> "$STATE/deliver.log"
  fi
done
# --- purge old, confirmed-uploaded documents via the Paperless API ---
cutoff=$(( now - RETENTION_DAYS*86400 ))
while IFS=$'\t' read -r id dest sha up purged; do
  [ -n "$id" ] || continue
  [ -n "$purged" ] && continue
  [ "$up" -lt "$cutoff" ] || continue
  code=$(curl -s -o /dev/null -w '%{http_code}' -X DELETE -u "$PUSER:$PPASS" "$API/documents/$id/")
  if [ "$code" = "204" ]; then
    awk -v i="$id" -v n="$now" 'BEGIN{FS=OFS="\t"} $1==i{$5=n} {print}' "$MANIFEST" > "$MANIFEST.tmp" && mv "$MANIFEST.tmp" "$MANIFEST"
    echo "deliver: purged doc $id (uploaded $up, retention ${RETENTION_DAYS}d)" >> "$STATE/deliver.log"
  else
    echo "deliver: purge of doc $id returned HTTP $code - left in place" >> "$STATE/deliver.log"
  fi
done < "$MANIFEST"
exit 0
