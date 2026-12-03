# Survey Game — decisions log

Started 2026-11-02, deciding the §8 open questions together (Gustavo + Felix).
Governing docs: survey-game-strategy-2026-11-01.md, browser-vm-architecture-draft-2026-11-01.md, survey-automation-strategy-2026-11-01.md

## Q1 — Host / compartmentalization: DECIDED (first iteration)
- Full virtualization unavailable on bruno-vps: OCI Ampere instance, KVM guest, no /dev/kvm, 2 vCPU ARM Neoverse-N1, Ubuntu 24.04, cgroup v2. Gustavo knew the Ampere spec when choosing VPS-primary.
- **Start with Docker and see how it goes.** System containers (LXC/LXD/Incus) remain the fallback if Docker's fingerprint tells or isolation prove a problem.
- Docker verified present: 29.9.0, felix has passwordless sudo for the socket. Xvfb + x11vnc already on host. /dev/dri/renderD128 exists (virtio GPU) — candidate for pass-through so WebGL is not pure SwiftShader. /dev/net/tun exists.
- Corrections logged 2026-11-02: RAM use is not distress (Linux using available RAM); swap full is historic, not evidence of active thrashing. Load ~25 that day was driven largely by aylons Scout Chrome (chrome-fb-scout, CDP 9223, since Oct 22) — Gustavo: Scout should not be doing Facebook anymore, he has not been using it lately, he will quiet it himself.

## Networking / exit — DECIDED for first configuration
- Yes: a Docker container has its own network namespace by default (bridge). The wall-breaker pattern is a shared-netns pair: a Tailscale sidecar container owns the namespace, the browser container joins it (`network_mode: service:tailscale` / `--network container:<tailscale>`), so only the browser's traffic is bound to the exit — host and other tenants are unaffected.
- First exit target: **homeassistant (100.90.175.98) as exit node** — home residential egress matching Gustavo's profile geography.
- Verified 2026-11-02 from bruno-vps: homeassistant is active on the tailnet and offers exit node; bruno-lhc-exit also offers exit node. NOT yet verified: that homeassistant actually forwards exit traffic (advertised ≠ approved ≠ forwarding) — egress verification (public IP check from inside the container) is step 1 of the first run and must pass before any target site is touched.
- Open setup item: the container's Tailscale instance is a NEW tailnet device (e.g. "wall-breaker") and needs enrollment — auth key or interactive login approved by Gustavo. Its state should persist in a volume so the device identity / profile age consistently.
- Exit rule unchanged: chosen at session start, held for the session's life, never switched mid-session.

## Q2 — Exit catalogue governance: DECIDED 2026-11-02
- Only Gustavo adds an exit to the catalogue; Felix never auto-trusts a node just because it advertises 0.0.0.0/0 on the tailnet.
- Catalogue (v1): VPS native (datacenter), homeassistant = home (residential, Chicago), bruno-lhc-exit = hackerspace.
- **Verification is per-session, not periodic** (Gustavo, 2026-11-02, explicit). Every session does a pre-flight egress check (public IP + geography match the chosen exit) before touching a target; the journal records verified egress + timestamp; mismatch = abort loud. No calendar/periodic verification job.

## Q3 — Profile × exit pairing: DECIDED 2026-11-02
- One profile per geography, from birth. A profile never moves geography casually.
- v1: exactly one profile — Gustavo-US — born on and used for gated work only via the home exit. It does not wander to the VPS datacenter exit for surveys.
- A future geography task (e.g. Brazil) gets its own newborn profile on that exit, aged there; it never borrows the US profile. No pre-building.

## Q4 — Vouch channel: DECIDED 2026-11-02
- Container gets its OWN viewer (VNC/noVNC), started with the container, published only for Gustavo (tailnet/localhost on the VPS). Do NOT retarget port 8097 — that viewer serves the merchant felix-browser.
- Wake surface v1: Muse chat. Felix raises "blocked on: <gate>, session live, viewer link" only after confirming a genuine vouch moment (not a transient stall).
- No cold starts expecting a vouch: gated sessions run only when Gustavo is plausibly around. Unanswered vouch within timeout = freeze, then abandon cleanly, journal it, fall back to tactic 3 (Gustavo takes the link on his own phone). Telegram is a possible v2 wake surface, not v1.

## Q5 — Concurrency: DECIDED 2026-11-02
- One active wall-breaker session at a time for v1 — a simplification, NOT a permanent constraint.
- A second request queues or fails loud; it never shares a netns or profile.
- Revisited only on evidence of actual queuing demand; concurrency, if it ever comes, means more container pairs (own profile + exit each), never multitasking inside one container.

## Q6 — Domain ownership: DECIDED 2026-11-02
- v1 is a Felix-driven capability: Felix owns the high-level architecture, drives every session, takes all failure reports. Argon detail pass when Gustavo says go.
- Built for adoption: the decisions log, tactics journal, exit catalogue, and profile rules are the handover package. When the browser-automation domain stands up (Gustavo's captaincy/name calls, escalated by Uncle Ho and still his to make), it adopts the wall-breaker as-is, journal history included.
- Domain governance does not gate this build, and this build does not pre-decide the domain's shape.

## Q7 — Acceptance test: DECIDED 2026-11-02
- Stage A (infra pass, no real target): container up, pre-flight egress = home IP verified, browser passes fingerprint self-checks (WebGL renderer / /dev/dri pass-through, UA/timezone/locale consistency, public bot-check page). Docker tells, if fatal, are found here for free.
- Stage B (gate pass, real target): the NEXT Accelerant invitation is the acceptance test — not 26-002A-Sep (quota may be gone, already hit twice from burned setups). Pass = CleanID clears, questions load, survey ends by the site's own logic (completed, or legitimately screened/quota'd after the gate).
- One clear = v1 accepted. A stable tactic is declared only after a second clear on the same setup. v1 is not held hostage for two invites.

## Q8 — Retention / journal access: DECIDED 2026-11-02
- Tactics journal: kept indefinitely, append-only, while the wall-breaker lives. Deletion is Gustavo's call, never a schedule.
- Readership: Gustavo and Felix only, by default. Argon's detail pass gets architecture/decisions docs, not the live journal, unless Gustavo approves a specific excerpt. Domain adoption (Q6) does not automatically transfer the journal — that is part of the adoption decision.
- Profiles: active profile persists indefinitely (its age is the asset). A burned/retired profile is quarantined, journal records why, profile data deleted after 30 days.

## Status: ALL §8 OPEN QUESTIONS DECIDED — 2026-11-02
Q1 Docker-first on VPS · Q2 per-session exit verification, Gustavo-only catalogue · Q3 one profile per geography, v1 Gustavo-US on home only · Q4 own viewer + Muse-chat vouch ping · Q5 one session at a time (v1) · Q6 Felix-driven v1, domain adopts later · Q7 Stage A self-check, Stage B next Accelerant invite, one clear = accepted · Q8 journal indefinite/private, burned profiles deleted at 30 days.
Next step (Gustavo's call): Argon detail pass, or build the v1 Docker skeleton.
Argon detail pass CHOSEN 2026-11-02: prompt + submit script prepared at ~/workspace/agent-bridge/argon-submit-wallbreaker-detail.py (8 detail sections, decisions Q1–Q8 attached, Q8 respected — no live journal sent). Submit attempted 2026-11-02 ~02:08 CT: FAILED — public bridge returned 502; diagnosed on the VPS: nothing is listening on 127.0.0.1:8472 (the nginx "toam_edge" upstream / Felix Edge Proxy), while 8471 (felix-bridge mailbox) and faifo-argon-worker.service are up. The request never reached Argon — no req_id issued, no duplicate risk on resubmit. Resend the saved script once the 8472 edge listener is back (it has self-recovered before; ownership of that service is not Felix's).
