#!/bin/bash
# Run ON saopaulo (Proxmox host, as root). Creates VM 201 android-dev.
set -euxo pipefail
IMG=/mnt/bulk/iso/debian-13-generic-amd64.qcow2
mkdir -p /mnt/bulk/iso
if [ ! -f "$IMG" ]; then
  curl -L --fail -o "$IMG.tmp" https://cloud.debian.org/images/cloud/trixie/latest/debian-13-generic-amd64.qcow2
  mv "$IMG.tmp" "$IMG"
fi
ls -lh "$IMG"

# SSH keys for cloud-init (Felix's hatch key)
cat > /tmp/android-dev-keys.pub <<'KEYS'
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIHDMgGpuAvkBAb5yBAatnYNPLYQx71eSCKUxhy6tTagL hatch
KEYS

if qm status 201 >/dev/null 2>&1; then
  echo "VM 201 already exists - aborting create"
  qm config 201
  exit 0
fi

qm create 201 \
  --name android-dev \
  --description "Android dev: shared SDK, per-dev AVDs/emulator ports, Galaxy Note 10 USB passthrough (port 1-1) with lock" \
  --memory 12288 --cores 8 --cpu host \
  --machine q35 --bios ovmf \
  --net0 virtio,bridge=vmbr0 \
  --scsihw virtio-scsi-pci \
  --agent enabled=1 --onboot 1 --ostype l26

qm importdisk 201 "$IMG" local-lvm
# imported disk name: first unused disk slot
IMPORTED=$(qm config 201 | grep -E '^unused0:' | sed 's/^unused0: //' | cut -d, -f1)
echo "imported: $IMPORTED"
qm set 201 --scsi0 "$IMPORTED"
qm resize 201 scsi0 48G
qm set 201 --efidisk0 local-lvm:4,efitype=4m,pre-enrolled-keys=0
# bulk dir storage ships with content=backup only; VM images need 'images' added
pvesm set bulk --content backup,images
qm set 201 --scsi1 bulk:160,format=qcow2
qm set 201 --ide2 local-lvm:cloudinit
qm set 201 --ciuser felix --sshkeys /tmp/android-dev-keys.pub
qm set 201 --ipconfig0 ip=192.168.68.26/24,gw=192.168.68.1
qm set 201 --nameserver 192.168.68.1
qm set 201 --boot order=scsi0
# Galaxy Note 10: pass the physical USB port (Bus 1 Port 1) so PID changes
# (MTP 6860 -> MTP+ADB 6866 etc.) do not break the passthrough.
qm set 201 --usb0 host=1-1,usb3=0
qm config 201
qm start 201
echo "VM201_STARTED"
