# Quadro K600 — clean dossier
*Everything established on 2026-11-10, with the pizza thread stripped out. Status of the idea itself: PARKED / UNDECIDED — Gustavo's call. Nothing has been installed, slotted, or built.*

## The card
- NVIDIA Quadro K600, in Gustavo's hand, obtained **free**.
- 2013 Kepler (GK107): 1 GB DDR3, 192 CUDA cores, CUDA Compute Capability 3.0, ~0.34 TFLOPS FP32.
- PCIe 2.0 x16, single-slot low-profile, 41 W, no external power connector.
- Outputs: 1× DisplayPort 1.2 + 1× DVI-I.
- First-gen NVENC: **H.264 encode only, no HEVC**. Legacy 470/474 driver branch only.
- CUDA 3.0 is dropped by current CUDA/PyTorch/Whisper stacks — no useful modern AI/compute role. Weaker raw compute than both house iGPUs (kecho UHD 630 ≈ 0.46, saopaulo UHD 770 ≈ 0.79 TFLOPS). Cannot pool with saopaulo's RTX 3060.

## Display question — settled, after a Felix correction
- **Max 2 displays total.** That limit includes anything on a DisplayPort MST daisy chain — the port has bandwidth, but the chip has only 2 display engines.
- Gustavo's memory of daisy-chaining 3 monitors must have been a different card (e.g. K2000 class), not this one.
- (Felix initially answered this badly — dragged macOS into a Linux/Proxmox question and answered too fast. Gustavo called it out; the 2-display answer above is the checked one.)

## Option A — kecho (the live proposal)
- kecho = HP ProDesk 600 G4 SFF, i7-8700, Debian 13 baremetal router (192.168.68.1), stays baremetal — do NOT convert to Proxmox (Proxmox is saopaulo's job).
- **Slot verified live 2026-11-10** (read-only SSH, dmidecode + lspci): PCIe x16 Slot 1 = **AVAILABLE** and fits the K600 (subject only to the low-profile bracket being fitted); PCIe x4 Slot 2 = in use by the dual-port Intel I226-V NIC (WAN/LAN); both M.2 slots free. 180 W PSU is ample.
- Shape: a KVM/libvirt VM inside kecho with the K600 passed through, hard-capped (≈1 core or less, per Gustavo's tentative framing) so it can never contend with the router.
- Why not just use kecho's iGPU: the **UHD 630 is reserved for real-time voice work** — that reservation is the whole reason the K600 is interesting here.
- Workload Gustavo actually meant: **media streaming/transcoding** to the projector and other dumb devices (Apple TV HD, HAKO mini — 1080p H.264 class). Desktop/game streaming to the Yoga was an earlier variant; another computer may end up driving the projector instead.
- Other video-engine work orphaned by the iGPU reservation: (1) media transcode for dumb clients, (2) camera-stream codec conversion (go2rtc-style republish/downscale for HA/Frigate — detection itself cannot move, it needs saopaulo's OpenVINO), (3) batch video chores (re-encodes, clip exports, thumbnails/trickplay). None is an unmet emergency — saopaulo covers (1)–(2) today.

### The doctrine (Gustavo's clarification, 2026-11-10)
- The kecho doctrine is a **priority hierarchy, not a prohibition**: network + latency-sensitive functions are king and must be preserved even at the expense of wasting/idling resources.
- The blanket "nothing else on kecho" posture is a *strategy* — more restrictive than the doctrine — revisable if a load is provably isolated (hard CPU/IO caps, reserved cores) and non-interfering.
- Gustavo: the kecho conflict "is what hurts" — he wants to think about it. **Do not slot the card or build the VM without his explicit go.**

### DMA / contention ground truth (established in-thread)
- Proper zero-copy pipeline: NIC DMAs into RAM; GPU DMAs the compressed bitstream RAM→VRAM itself; NVDEC/NVENC are fixed-function. CPU per-byte cost ≈ zero. Real CPU costs: ffmpeg orchestration (a few % of a core per 1080p stream), audio transcode (passthrough ≈ free), and VM networking (virtio/vhost + NAT hairpin in/out the same LAN port).
- Traps that break the model: non-zero-copy frame pipelines (~93 MB/s each way for uncompressed 1080p30), subtitle burn-in, and above all **disk** — kecho's single slow laptop HDD is the biggest contention channel. Mitigation: media/caches stay on saopaulo, guest writes almost nothing; the free M.2 SSD slot is the clean isolation move if the idea ever graduates.
- Residual shared-uncore contention (L3 / memory bandwidth) is tiny at these bitrates — to be *measured* by the proposed acceptance test (stream 1080p while watching routing jitter and voice latency; flat = pass), not argued.

## Option B — saopaulo (considered, argued down 2026-11-10 evening)
- Gustavo's variant: put the K600 in saopaulo, Frigate coordinates and offloads real-time transcoding/compression to it.
- Verdict: mechanically workable, but no real gain. Frigate decodes at low detect fps by design, and saopaulo's UHD 770 Quick Sync already transcodes H.264/HEVC better in-box; the K600 adds a pipeline hop and is H.264-only. Kecho remains the only host where the K600 is the best available video engine.
- Camera-fleet context from the same discussion: 3 cameras active now, a 4th ready; worst case discussed was 8 cameras, with maybe only 2–3 detecting at any moment and the rest recording/motion-triggered (undecided). Eight detecting at once is within the UHD 770's ability at Frigate-style settings (low detect fps, substream resolutions) — the iGPU is not the bottleneck there.

## Yoga 2 Pro — Gustavo's stated FIRST priority
- Lenovo Yoga 2 Pro, unused for years; he loves its 3200×1800 panel.
- Status (Gustavo, 2026-11-10): physically good, no battery swelling; boots Windows 10; SSD + **8 GB RAM**; CPU not remembered (8 GB config suggests Haswell i7-U class; email hunt in both Gmail accounts found no purchase record — the ~2013-14 purchase predates the mailboxes' coverage); charger in hand; no thermal issues as of ~2 years ago, to be measured.
- Direction: **Linux on it regardless** of the Windows state; preferred use **tablet-first** — candidate role: Home Assistant tablet/kiosk.
- Felix's proposals (not decided): optional pre-wipe grab of CPU model (Settings → About) and `powercfg /batteryreport`; live-USB test of touch/rotation/WiFi/HiDPI before installing; GNOME (Wayland touch, auto-rotation, on-screen keyboard, 200% scaling = effective 1600×900); stationary tent/stand use over handheld (1.39 kg); check charge-limit/conservation mode for always-plugged life; possible later role as a Wyoming voice satellite for HA Assist. HD 4400 decodes H.264 in hardware; HEVC/VP9 fall to CPU (fine at 1080p).

## NOT part of this topic (context-crossing that caused confusion)
- **MacBook Pro 4-screen question** — separate, unresolved: which MacBook/chip and whether "4 screens" means 4 external or 3 external + lid are still unknown. Established only: the limit is SoC display engines (base M1/M2 = 1 external, Pro = 2, Max = 4); docks don't raise it; macOS doesn't do MST extended; no eGPU on Apple Silicon; DisplayLink is the one real workaround (60 Hz cap, latency, HDCP video can go black). The K600 cannot help a MacBook.

## Round 2 (2026-11-10 evening) — hard limits from the references + ranked uses

### Verified hard limits (NVIDIA matrices / driver docs / software docs)
- **NVENC session cap = 2 concurrent encodes.** Low-end Quadros are "non-qualified" in NVIDIA's Video Codec SDK notes; the later cap relaxations are tied to drivers ≥530 that Kepler can never install. The encoder silicon itself could do ~8× realtime 1080p30 aggregate — the session cap binds first. **Plan on 2 simultaneous encodes, ever.**
- **NVDEC:** H.264 / MPEG-2 / VC-1 only. No HEVC, no VP9, no VP8.
- **Driver ceiling:** R470 is the last branch (final Linux 470.256.02, final Windows 475.x); professional support ended Jan 2023. Unpatched 470 doesn't build on kernels ≥6.8; Ubuntu is retiring its 470 packages in 2026. This is exactly why the card is being pulled from its donor box.
- **The passthrough loophole:** the host never loads an NVIDIA driver — VFIO doesn't care. The card stays usable *only* inside a **frozen guest**: Debian 12 (kernel 6.1) / Ubuntu 22.04 GA / Windows 10, driver 470/475.
- **Software ceilings inside that guest:** current ffmpeg refuses the 470 driver (needs NVENC API ≥12 / driver 520+); an ffmpeg built on nv-codec-headers ≤11.1 (ffmpeg ~4.4–6.x era) works. Current Jellyfin (10.11+) requires driver 520+ — a K600 Jellyfin would have to be ≤~10.10, frozen. Current Sunshine on Kepler: unverified, presumed broken; period builds only. **CUDA is simply dead**: last toolkit for CC 3.0 was 10.2; PyTorch/TensorFlow/ONNX/whisper all refuse the card.
- **Displays:** 2 max, but DP 1.2 can do 3840×2160@60 — moot in practice: **kecho physically sits in the pantry** (plugged into the pantry Deco's rear switch, the house distribution point) with no display anywhere near it. Its outputs are network-irrelevant and room-irrelevant.
- **Resource premise, verified live 2026-11-10 19:28 CT:** kecho = 12 threads, 15 GiB RAM, **559 MB used total, load 0.00** with networkd/dnsmasq/nftables/Tailscale all active. Reserving 1 core + 1 GB for network services (incl. the designed AdGuard Home behind dnsmasq) is generous. A Tier-2 guest with 2–3 vCPU / 4 GB still leaves the router side untouched, with host IO priority as the real protection (single spinning HDD).

### Ranked potential uses (grounded in the actual house inventory)
1. **Camera viewing/restream conversion on kecho** — the one genuinely *uncovered* need found in the records. Frigate detection is covered (OpenVINO on saopaulo), but the viewing layer is verifiably broken: go2rtc hass:// restreams failed for all cameras, HA HLS playlists 404, only the MJPEG camera_proxy works, and the persistent Eufy RTSP path is still a pending at-home session. A pinned ffmpeg/go2rtc in the frozen guest converting camera streams to clean H.264 for HA dashboards / the Yoga kiosk is exactly the card's one competent job — bounded by the cap: **2 converted streams live at a time**, not a whole fleet.
2. **Always-on fallback transcode node for the projector** — not a capability play (saopaulo's UHD 770 does this better, with HEVC) but an *availability* play: kecho never sleeps and saopaulo has a documented firmware hang Felix won't reboot remotely. One 1080p H.264 stream for the Apple TV / HAKO while saopaulo is down = movie night survives. Cost: it means running a frozen old Jellyfin (≤10.10) or a plain ffmpeg HLS service in a NAT'd Tier-2 guest.
3. **Batch H.264 chores, overnight** — re-encoding family/his own videos to projector-friendly H.264, camera-clip exports, timelapses. Latency-insensitive, one job at a time so the session cap doesn't bind, up to ~8× realtime at the performance preset. Real, but honestly covered by saopaulo — the value is isolation/offload, not new capability.
4. **Bench/diagnostic display spare** — already discussed; Gustavo said "meh." Fallback only.

### Honest dead ends (checked, don't revive)
- AI anything (Whisper, Frigate detection, embeddings) — CUDA 3.0 is refused by every current stack; voice belongs to the iGPU/CPU/RTX by design.
- HEVC in or out, VP9, anything >1080p-class transcode, >2 simultaneous encodes.
- Desktop/game streaming (Sunshine/Moonlight, incl. the karaoke pipeline — already decided for the ATX/RTX) — current Sunshine presumed broken on Kepler.
- Office/MacBook displays (kecho is in the pantry; Apple Silicon has no eGPU), whole-house audio, the vacuums' map "cameras," anything on the VPS.
- No synergy found in the records for 3D printing, SDR/ham, retro gaming, Plex, or OBS — he doesn't have/do those.

## Open decisions, in Gustavo's order
1. **Yoga rehab first** — live-USB Linux test when he digs the machine out.
2. **K600 in kecho** — parked, awaiting his decision on the doctrine question. If he says go: IOMMU-group check on the x16 slot → capped KVM guest → legacy-driver-friendly guest OS → acceptance test against voice latency + routing jitter under transcode load.
3. K600 in saopaulo — argued down; revive only if he disagrees with the reasoning above.
