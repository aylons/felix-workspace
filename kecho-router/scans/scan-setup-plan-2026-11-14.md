# Scanning setup on thanglong — plan + as-built (2026-11-14, Felix)

Request (Gustavo, 2026-11-14): a setup to scan easily and have scans available
and ready straight from the scanner. Assumes "the scanner" = the Canon MFP at
192.168.68.81 (same device as the printer) — to be confirmed by the capability
probe when it returns; the device is OFFLINE now, so all wiring that depends on
its real capabilities is staged, not guessed.

## Design (two directions, one landing spot)
- **Push (straight from the scanner):** at the device panel / web UI, register a
  Scan-to-SMB destination → `\\172.16.68.10\scans`, user `scanpush`, password in
  the guest at /home/felix/scan-smb-cred.txt (600, never in chat/memory).
  Scans land in /srv/scans on thanglong.
- **Pull (from a desk/phone):** driverless scanning via SANE airscan (eSCL) in
  thanglong; Mac/iPhone/Android can also AirScan directly to the Canon if it
  supports eSCL — the when-back probe checks http://192.168.68.81/eSCL/ScannerCapabilities.
- **Availability:** the same SMB share is the pickup point — Mac Finder,
  Linux, iPhone Files app and Android all speak SMB: `smb://172.16.68.10/scans`.
  Optional layer on top: Paperless-ngx consuming the folder (OCR + searchable
  web archive) — GUSTAVO'S DECISION, asked 2026-11-14, pending.

## AS-BUILT (guest-internal, verified 2026-11-14 ~11:48 CST)
- Installed in thanglong: sane-airscan (registered via /etc/sane.d/dll.d/airscan),
  sane-utils (scanimage 1.2.1), samba, smbclient.
- /srv/scans: root:scans, 2775 (setgid). Samba share [scans]: valid users
  scanpush + felix, force group scans.
- SMB account `scanpush` works: Felix round-tripped a test file through
  //172.16.68.10/scans from inside the guest (put → landed scanpush:scans in
  /srv/scans → get → identical) — SMB-ROUNDTRIP-OK.
- scanimage -L: "No scanners were identified" — EXPECTED while the Canon is offline.
- Gotcha 1: the account was first attempted as `scanner` and FAILED — SANE owns
  a system GROUP named `scanner`, so useradd refused the same-named user and
  smbpasswd had no unix user to add. Renamed to `scanpush`, useradd -N.
- Gotcha 2: the first generated SMB password was echoed into scans-install.log
  by the install script's set -x trace. Felix scrubbed it from the log and
  ROTATED the password — the only valid credential is the current one in
  /home/felix/scan-smb-cred.txt (600, felix) in the guest.
- Scripts: ~/install-scans-guest.sh + ~/add-scanner-when-back.sh in the guest;
  local copies + this plan in ~/workspace/kecho-router/scans/.

## GATED (Gustavo's go, same pattern as CUPS 631 — NOT applied)
- nft LAN→guest: add tcp 445 (and 139 if an older client needs it) so LAN
  devices and the printer itself (it's on the LAN) can reach the share.
  Until then the share is reachable from the guest + tailnet only.
- The Canon's own push capability is unverified until it returns: some Canons
  do Scan-to-SMB, some only Scan-to-PC via Canon utilities, some eSCL-pull only.
  The when-back script probes (SNMP model, eSCL, SANE list) before wiring.

## Paperless-ngx + Dropbox delivery (Gustavo's decisions 2026-11-14 evening)
Gustavo chose Paperless, then refined it: scans go to Dropbox automatically
after OCR; NO Dropbox folder/sync may live on thanglong (disk + house-network
protection); local copies are removed after a while.

- Paperless-ngx LIVE in thanglong (added to /opt/stack compose, original backed
  up; postgres:16 + redis:7 sidecars). Verified: container healthy, web UI 302
  at http://172.16.68.10:8000, admin API login works (user gustavo, password in
  guest /home/felix/paperless-admin-cred.txt 600 — Gustavo to change after
  first login).
- FIX during build: stock image ships only deu/eng/fra/ita/osd/spa tesseract
  packs — PAPERLESS_OCR_LANGUAGE=eng+vie+por crash-looped it (SystemCheckError),
  and OCR_MODE=skip is invalid in this version. Fix: local image
  thanglong/paperless-ngx:with-vie-por (Dockerfile in /opt/stack/paperless adds
  tesseract-ocr-vie + tesseract-ocr-por), OCR_MODE line dropped. Verified:
  tesseract lists eng+vie+por, zero check errors.
- French added 2026-11-14 ~21:47 CST (Gustavo: "Also French please"):
  PAPERLESS_OCR_LANGUAGE=eng+vie+por+fra (fra ships in the stock image, no
  rebuild needed), container recreated, verified healthy, HTTP 302, tesseract
  lists eng+fra+por+vie, zero SystemCheckErrors, existing test document still
  searchable via API.
- E2E TEST PASSED: test PNG dropped in /srv/scans → consumed in ~1 min,
  OCR text extracted ("THANGLONG SCAN TEST / Paperless OCR pipeline check /
  The quick brown fox 1234567890"), API search query=THANGLONG hits it,
  searchable PDF/A archive created (archive/0000001.pdf). /srv/scans emptied
  by consumption, as designed — the folder is an INBOX, Paperless is the archive.
- Delivery (scan-deliver): rclone installed in the guest (v1.60.1, Debian pkg).
  systemd timer scan-deliver.timer every 5 min, service nice 19 + IO idle,
  rclone --bwlimit 5M — one-way PUSH only, no Dropbox folder/sync on the box.
  For each new Paperless archive PDF: upload to dropbox:Scanner/<year>/<title>.pdf,
  verify remote size == local size, then record (doc id, path, sha256, epoch) in
  /var/lib/scan-deliver/manifest.tsv. PURGE: docs upload-confirmed AND older
  than RETENTION_DAYS=30 are DELETEd via the Paperless API (record + files) —
  rolling 30-day local window; the Dropbox PDF keeps its embedded OCR text
  layer, so it stays text-searchable after the local purge. 30 is Felix's
  default, Gustavo can change it.
- BLOCKED on one interactive step: the guest's rclone has NO Dropbox remote
  yet — it needs Gustavo's one-time OAuth authorize (~2 min with him: Felix
  generates the link, Gustavo approves in his Dropbox account). Timer verified
  running in clean waiting state ("dropbox remote not configured yet -
  skipping", exits 0). Until then scans accumulate safely in Paperless.
- nft gate list grows: LAN→guest needs 8000 (Paperless UI) alongside 631 + 445.

## When the device returns (~5 min, together with the print queue run)
1. Run ~/add-printer-when-back.sh and ~/add-scanner-when-back.sh in thanglong.
2. Register the SMB destination in the Canon's web UI using the cred file.
3. Gustavo go → nft 445 (+631 if not already). Test: scan at panel → file in
   /srv/scans → open it from a phone over SMB.
