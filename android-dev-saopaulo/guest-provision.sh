#!/bin/bash
# Run INSIDE android-dev guest as felix (sudo). Idempotent-ish provisioning.
set -euxo pipefail
export DEBIAN_FRONTEND=noninteractive

echo "=== PHASE 1: bulk disk /srv/android ==="
if ! mountpoint -q /srv/android; then
  DEV=$(lsblk -ndpo NAME,SIZE,TYPE | awk '$3=="disk" && $2 ~ /^1[0-9][0-9]/ {print $1}' | head -1)
  # fallback: second disk is /dev/sdb in this VM layout
  [ -z "${DEV:-}" ] && DEV=/dev/sdb
  echo "bulk dev: $DEV"
  if ! blkid "$DEV" >/dev/null 2>&1; then
    sudo mkfs.ext4 -L android-bulk "$DEV"
  fi
  sudo mkdir -p /srv/android
  UUID=$(sudo blkid -s UUID -o value "$DEV")
  grep -q "$UUID" /etc/fstab || echo "UUID=$UUID /srv/android ext4 defaults,noatime 0 2" | sudo tee -a /etc/fstab
  sudo mount -a
fi
df -h / /srv/android
ls -l /dev/kvm || true

echo "=== PHASE 2: packages ==="
sudo apt-get update
sudo apt-get install -y \
  qemu-guest-agent openjdk-21-jdk-headless \
  unzip zip curl wget git tmux htop jq usbutils cpu-checker \
  libnss3 libxkbcommon0 libgbm1 libpulse0 libasound2t64 file procps
sudo systemctl enable --now qemu-guest-agent || true
java -version

echo "=== PHASE 3: users + shared layout ==="
sudo groupadd -f androiddev
sudo usermod -aG androiddev,kvm felix || true
for u in dev1 dev2 dev3; do
  if ! id "$u" >/dev/null 2>&1; then
    sudo useradd -m -s /bin/bash "$u"
  fi
  sudo usermod -aG androiddev,kvm "$u"
  sudo mkdir -p /home/$u/.ssh
  sudo cp /home/felix/.ssh/authorized_keys /home/$u/.ssh/authorized_keys 2>/dev/null || true
  sudo chown -R $u:$u /home/$u/.ssh; sudo chmod 700 /home/$u/.ssh; sudo chmod 600 /home/$u/.ssh/authorized_keys 2>/dev/null || true
done
sudo mkdir -p /srv/android/{avd,gradle,adb,projects} /opt/android-sdk
sudo chown -R felix:androiddev /srv/android /opt/android-sdk
sudo chmod 2775 /srv/android /srv/android/* /opt/android-sdk

# shared adb key dir (one identity for the physical phone authorisation)
if [ ! -f /srv/android/adb/adbkey ]; then
  mkdir -p /tmp/adbhome/.android
  HOME=/tmp/adbhome /opt/android-sdk/platform-tools/adb keygen /tmp/adbhome/.android/adbkey 2>/dev/null || true
fi

echo "=== PHASE 4: Android SDK (shared, /opt/android-sdk) ==="
if [ ! -d /opt/android-sdk/cmdline-tools/latest ]; then
  cd /tmp
  curl -L --fail -o cmdtools.zip https://dl.google.com/android/repository/commandlinetools-linux-11076708_latest.zip
  mkdir -p /opt/android-sdk/cmdline-tools
  unzip -q -o cmdtools.zip -d /opt/android-sdk/cmdline-tools
  mv /opt/android-sdk/cmdline-tools/cmdline-tools /opt/android-sdk/cmdline-tools/latest
fi
export ANDROID_HOME=/opt/android-sdk ANDROID_SDK_ROOT=/opt/android-sdk
export PATH=$ANDROID_HOME/cmdline-tools/latest/bin:$ANDROID_HOME/platform-tools:$ANDROID_HOME/emulator:$PATH
yes | sdkmanager --sdk_root=/opt/android-sdk --licenses >/dev/null 2>&1 || true
sdkmanager --sdk_root=/opt/android-sdk \
  "platform-tools" "emulator" \
  "platforms;android-31" "platforms;android-34" "platforms;android-35" \
  "build-tools;34.0.0" "build-tools;35.0.0" \
  "system-images;android-31;google_apis;x86_64" \
  "system-images;android-34;google_apis;x86_64"
# shared adb key: regenerate with installed adb if phase-3 attempt had no adb yet
if [ ! -f /srv/android/adb/adbkey ]; then
  rm -rf /tmp/adbhome; mkdir -p /tmp/adbhome/.android
  HOME=/tmp/adbhome adb keygen /tmp/adbhome/.android/adbkey
  cp /tmp/adbhome/.android/adbkey* /srv/android/adb/
  sudo chown felix:androiddev /srv/android/adb/adbkey*; sudo chmod 660 /srv/android/adb/adbkey*
fi

echo "=== PHASE 5: per-user env + AVDs ==="
setup_user() {
  u=$1
  sudo -u $u mkdir -p /srv/android/avd/$u /srv/android/gradle/$u /home/$u/.android
  # shared physical-phone adb identity
  sudo -u $u ln -sf /srv/android/adb/adbkey /home/$u/.android/adbkey
  sudo -u $u ln -sf /srv/android/adb/adbkey.pub /home/$u/.android/adbkey.pub
  sudo chown -R $u:$u /srv/android/avd/$u /srv/android/gradle/$u /home/$u/.android
  sudo tee /home/$u/.android-dev-env >/dev/null <<EOF
export ANDROID_HOME=/opt/android-sdk
export ANDROID_SDK_ROOT=/opt/android-sdk
export ANDROID_AVD_HOME=/srv/android/avd/$u
export GRADLE_USER_HOME=/srv/android/gradle/$u
export PATH=\$ANDROID_HOME/cmdline-tools/latest/bin:\$ANDROID_HOME/platform-tools:\$ANDROID_HOME/emulator:\$ANDROID_HOME/build-tools/35.0.0:\$PATH
EOF
  sudo chown $u:$u /home/$u/.android-dev-env
  grep -q android-dev-env /home/$u/.bashrc 2>/dev/null || echo '. $HOME/.android-dev-env' | sudo tee -a /home/$u/.bashrc >/dev/null
  grep -q android-dev-env /home/$u/.profile 2>/dev/null || echo '. $HOME/.android-dev-env' | sudo tee -a /home/$u/.profile >/dev/null
  # AVDs: Note 10 profile = 1080x2280 @450dpi, Android 12 (API31) final for the device + API34 modern target
  for spec in "note10-api31 system-images;android-31;google_apis;x86_64" "pixel-api34 system-images;android-34;google_apis;x86_64"; do
    set -- $spec; name=$1; img=$2
    if [ ! -d /srv/android/avd/$u/$name.avd ]; then
      sudo -u $u bash -c "source /home/$u/.android-dev-env; echo no | avdmanager create avd -n $name -k '$img' -d pixel_6 --force" || true
    fi
    CFG=/srv/android/avd/$u/$name.avd/config.ini
    if [ -f "$CFG" ] && [ "$name" = "note10-api31" ]; then
      sudo -u $u python3 - "$CFG" <<'PY'
import sys
p=sys.argv[1]
vals={"hw.lcd.width":"1080","hw.lcd.height":"2280","hw.lcd.density":"450",
"hw.ramSize":"3072","disk.dataPartition.size":"8192M","hw.cpu.ncore":"4",
"hw.gpu.enabled":"yes","hw.gpu.mode":"swiftshader_indirect","fastboot.forceFastBoot":"yes"}
lines=open(p).read().splitlines(); seen=set(); out=[]
for l in lines:
    k=l.split("=")[0].strip()
    if k in vals: out.append(f"{k}={vals[k]}"); seen.add(k)
    else: out.append(l)
for k,v in vals.items():
    if k not in seen: out.append(f"{k}={v}")
open(p,"w").write("\n".join(out)+"\n")
PY
    fi
  done
}
for u in felix dev1 dev2 dev3; do setup_user $u; done

echo "=== PHASE 6: helper scripts ==="
sudo tee /usr/local/bin/emu-start >/dev/null <<'EOS'
#!/bin/bash
# emu-start [avd-name]  - one emulator per developer, fixed port per user
set -e
. $HOME/.android-dev-env
case "$USER" in
  felix) PORT=5572;; dev1) PORT=5554;; dev2) PORT=5560;; dev3) PORT=5566;; *) PORT=5580;;
esac
AVD=${1:-note10-api31}
if adb -s emulator-$PORT get-state >/dev/null 2>&1; then echo "emulator-$PORT already running for $USER"; exit 0; fi
nohup emulator -avd "$AVD" -port $PORT -no-window -gpu swiftshader_indirect -no-audio -no-boot-anim -memory 3072 -cores 4 >$HOME/emu-$AVD.log 2>&1 &
echo "started $AVD as emulator-$PORT (log: ~/emu-$AVD.log)"
EOS
sudo tee /usr/local/bin/emu-wait >/dev/null <<'EOS'
#!/bin/bash
. $HOME/.android-dev-env
case "$USER" in
  felix) PORT=5572;; dev1) PORT=5554;; dev2) PORT=5560;; dev3) PORT=5566;; *) PORT=5580;;
esac
adb -s emulator-$PORT wait-for-device
for i in $(seq 1 90); do
  [ "$(adb -s emulator-$PORT shell getprop sys.boot_completed 2>/dev/null | tr -d '\r')" = "1" ] && { echo "emulator-$PORT booted"; exit 0; }
  sleep 5
done
echo "emulator-$PORT did not finish booting in time"; exit 1
EOS
sudo tee /usr/local/bin/emu-stop >/dev/null <<'EOS'
#!/bin/bash
. $HOME/.android-dev-env
case "$USER" in
  felix) PORT=5572;; dev1) PORT=5554;; dev2) PORT=5560;; dev3) PORT=5566;; *) PORT=5580;;
esac
adb -s emulator-$PORT emu kill 2>/dev/null || pkill -u $USER -f "emulator.*-port $PORT" || true
echo "emulator-$PORT stopped"
EOS
sudo tee /usr/local/bin/with-note10 >/dev/null <<'EOS'
#!/bin/bash
# with-note10 <command...> - run a command holding the exclusive Galaxy Note 10 lock.
# The physical phone is a singleton: only the lock holder may drive it.
exec 9>/srv/android/note10.lock
if ! flock -n 9; then echo "Galaxy Note 10 is in use by another developer (lock: /srv/android/note10.lock)" >&2; exit 73; fi
echo "[note10 lock acquired by $USER]" >&2
"$@"
EOS
sudo tee /usr/local/bin/note10-info >/dev/null <<'EOS'
#!/bin/bash
. $HOME/.android-dev-env
SER=$(adb devices | awk '$2=="device"{print $1}' | grep -v '^emulator-' | head -1)
if [ -z "$SER" ]; then echo "No authorised physical device in adb. Devices:"; adb devices; exit 0; fi
with-note10 adb -s $SER shell getprop | grep -E 'ro.product.(model|device|manufacturer)|ro.build.version.(release|sdk)|ro.serialno' 
EOS
sudo chmod +x /usr/local/bin/emu-start /usr/local/bin/emu-wait /usr/local/bin/emu-stop /usr/local/bin/with-note10 /usr/local/bin/note10-info
sudo touch /srv/android/note10.lock; sudo chown felix:androiddev /srv/android/note10.lock; sudo chmod 664 /srv/android/note10.lock
sudo chown -R felix:androiddev /opt/android-sdk; sudo chmod -R a+rX /opt/android-sdk

echo "=== PHASE 7: self-check ==="
kvm-ok || ls -l /dev/kvm
java -version 2>&1 | head -2
export PATH=/opt/android-sdk/cmdline-tools/latest/bin:/opt/android-sdk/platform-tools:/opt/android-sdk/emulator:$PATH
emulator -accel-check || true
sdkmanager --list_installed 2>/dev/null | grep -E "platform-tools|emulator|system-images|platforms;|build-tools" || true
for u in felix dev1 dev2 dev3; do echo "-- $u"; sudo -u $u bash -c 'source $HOME/.android-dev-env; avdmanager list avd 2>/dev/null | grep Name'; done
lsusb || true
adb devices || true
echo "PROVISION_DONE"
