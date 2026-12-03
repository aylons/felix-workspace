# android-dev on saopaulo — VM 201

Built 2026-11-12 (Felix). Proxmox VM 201 `android-dev`, 192.168.68.26, onboot.
8 vCPU (cpu host, nested KVM verified usable in-guest), 12 GB RAM.
Disks: scsi0 48 GB SSD (local-lvm — OS + shared SDK + sources), scsi1 160 GB
bulk HDD (qcow2 on /mnt/bulk — per-dev AVDs + Gradle caches at /srv/android).
Note: `bulk` storage content types were extended to `backup,images` for this.

## Access
- From Felix's VM: `~/workspace/android-dev-saopaulo/android-dev-ssh.sh`
  (ProxyJump via saopaulo; users felix / dev1 / dev2 / dev3, same hatch key)
- On the LAN / tailnet: `ssh felix@192.168.68.26` (also dev1/dev2/dev3)

## Layout
- Shared SDK (read-only use, do not per-user install): `/opt/android-sdk`
  JDK 21, cmdline-tools, platform-tools 37.0.1, emulator 37.2.13,
  platforms android-31/34/35, build-tools 34+35,
  system-images android-31 + android-34 (google_apis x86_64)
- Per-dev env auto-loaded from `~/.android-dev-env`:
  ANDROID_AVD_HOME=/srv/android/avd/$USER, GRADLE_USER_HOME=/srv/android/gradle/$USER
- All users share ONE adb key (/srv/android/adb/adbkey, group androiddev) so the
  physical phone only needs one USB-debugging authorisation.
- AVDs per user: `note10-api31` (1080x2280 @450dpi, Android 12 — the Note 10's
  final OS) and `pixel-api34`.

## Emulators (one per developer, fixed ports)
felix=5572, dev1=5554, dev2=5560, dev3=5566
- `emu-start [avd]` (default note10-api31, headless, swiftshader, 3 GB RAM)
- `emu-wait` — blocks until sys.boot_completed
- `emu-stop`
Verified: dev1+dev2 emulators booted Android 12 concurrently (~30 s each,
KVM-accelerated), guest RAM 8/11 GB used with two running — 2 comfortable,
a 3rd is tight. Full chain verified: javac → d8 → aapt2 → apksigner →
adb install → package present on emulator-5554.

## Galaxy Note 10 (physical)
- USB passthrough by physical port (host=1-1, usb3=0) so Samsung PID changes
  (MTP 6860 ↔ MTP+ADB) don't break it. Phone enumerates inside the guest
  (Bus 009, 04e8:6860 MTP).
- Singleton discipline: wrap every physical-device session in `with-note10`
  (flock on /srv/android/note10.lock; verified contention refusal + handover).
  `note10-info` prints model/Android version once authorised.
- STILL NEEDED from Gustavo, on the phone itself: enable Developer options →
  USB debugging, and accept the RSA prompt (shared adb key) once. Until then
  adb sees no physical device — everything else is ready for that moment.
  Wireless debugging (Android 12 supports it) can be paired after first USB auth.

## Scripts
- host-create-vm.sh — the Proxmox-side creation (run on saopaulo)
- guest-provision.sh — in-guest provisioning (idempotent-ish; run as felix)
- A baseline vzdump of VM 201 was taken to bulk storage after verification.

## App-driving notes (2026-11-27, verified live)
- VM 201 host key changed since build; re-accepted 2026-11-27 on Gustavo's go after verifying the fingerprint via `qm guest exec` (SHA256:TXhQnsUFDYyfQhXfqqu0/zFMXz287tUe2AnNICoUA3o). Non-interactive SSH does NOT auto-load `~/.android-dev-env` — source it explicitly for adb/emulator on PATH.
- `emu-shot.sh <outfile.png> [tap_x tap_y]` (in this dir) taps + screenshots emulator-5572 via the Proxmox guest agent — works even without SSH. Screenshots come back as base64 through `qm guest exec` (no truncation seen up to ~1.6 MB PNGs).
- Aurora Store 4.8.4 installed from F-Droid; anonymous session works for browsing, but anonymous Play downloads failed twice with "server busy". Working installer path: APKMirror .apkm bundle → unzip → `adb install-multiple base.apk + matching arch/dpi/lang splits` (Target 2026.44.0: base + x86_64 + xxhdpi + en).
- `adb shell input text` takes ONE token: real spaces break it (only the first word is typed); `%20` stays literal in the field but Target's search tokenizes it fine. Searching by TCIN returns exactly 1 result.
- Target app 2026.44.0 verified live 2026-11-27: store set to Chicago Wilson Yard by ZIP 60640 with no sign-in; product pages show live stock + aisle (website does not publish aisles): up&up jasmine bubble bath (TCIN 90097180) Aisle B33, Mr. Bubble fragrance-free (TCIN 13304452) Aisle M17.
