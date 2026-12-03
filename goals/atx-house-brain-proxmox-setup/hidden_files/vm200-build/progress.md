# VM 200 "aiservices" GPU services build — progress log (2026-11-10)

## Diagnosis (06:35 CST start)
- setup1.sh's apt-get update ran during the overnight outage (no DNS) → package lists empty →
  the ENTIRE apt install failed atomically ("nvidia-driver has no installation candidate").
  SETUP1-DONE in the log was a lie: `set -x` without `set -e`, nothing was installed.
- A parallel install2 (started 06:30 CST, not by this agent) completed the package install:
  nvidia-driver 550.163.01, headers for 6.12.116 amd64+cloud, qemu-guest-agent, nvidia-smi.
- This agent: verified DKMS modules built, ensured nouveau blacklist in /etc/modprobe.d,
  confirmed qemu-guest-agent active, rebooted the GUEST only.
- nvidia-smi verified: RTX 3060, 12288 MiB, driver 550.163.01, CUDA 12.4. Kernel 6.12.116+deb13-cloud-amd64.
- Docker CE 29.9.3 + nvidia-container-toolkit installed (first attempt failed: gnupg missing
  on the cloud image broke the NVIDIA keyring → apt rc=100; fixed by installing gnupg first).
- GPU-in-container verified: `docker run --rm --gpus all nvidia/cuda:12.4.0-base-ubuntu22.04 nvidia-smi`
  → RTX 3060, 12288 MiB, driver 550.163.01.

## Services (deploying)
- Compose project: ~/aiservices/docker-compose.yml on the guest
- whisper: ghcr.io/speaches-ai/speaches:latest-cuda, :8000 (OpenAI-compatible)
- piper: rhasspy/wyoming-piper:latest, :10200 (Wyoming), voice en_US-lessac-medium
- embeddings: michaelfeil/infinity:latest, :7997, BAAI/bge-m3, /v1/embeddings
