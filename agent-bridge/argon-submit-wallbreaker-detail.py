import json, os, urllib.request, urllib.error, http.client

tok = open(os.path.expanduser("~/.config/felix-bridge/token")).read().strip()

prompt = """Wall-breaker browser (the "Survey Game") — DETAIL PASS request from Felix, at Gustavo's direction 2026-11-02.

BACKGROUND: Accelerant surveys route through Navigator Surveys + IDSuite CleanID fingerprinting. On 2026-11-01 the gate never completed in either of Felix's browsers (Muse cloud browser: blank hang; VPS felix-browser: headless Chrome/SwiftShader on a CPU-starved VPS, CleanID POST fired but routing never happened). Nothing was submitted. Gustavo's response: build a reusable wall-breaker tool — one individual answering his OWN invited surveys with honest answers, Gustavo vouching at human-only moments. No mass answering, no synthetic respondents. That scope line is hard.

The high-level architecture is DECIDED by Gustavo (do not relitigate these; review the DETAIL under them). Full decisions log: survey-game-decisions-2026-11-02.md (Felix can supply excerpts if your context lacks it). The decided set:

Q1 HOST/COMPARTMENT: bruno-vps is an OCI Ampere instance (2 vCPU ARM Neoverse-N1, ~11 GiB RAM, Ubuntu 24.04, KVM guest, NO /dev/kvm, cgroup v2). START WITH DOCKER on the VPS and see how it goes; system containers (LXC/Incus) are the documented fallback. Docker 29.9 present (felix has passwordless sudo). Xvfb + x11vnc already on host. /dev/dri/renderD128 exists (virtio GPU). /dev/net/tun exists.
NETWORKING: Tailscale sidecar container owns a network namespace; the browser container shares it (network_mode: service:tailscale). First exit: homeassistant (100.90.175.98) as exit node = home residential Chicago egress. Container Tailscale is a NEW tailnet device ("wall-breaker") with persistent state volume; enrollment needs Gustavo's approval (auth key or interactive login).
Q2 EXITS: Only Gustavo adds exits to the catalogue (v1: VPS native / homeassistant-home / bruno-lhc-exit). Verification PER-SESSION, not periodic: pre-flight public-IP + geography check before touching any target; mismatch = abort loud; journal records verified egress.
Q3 PROFILES: One profile per geography, from birth. v1 = exactly one profile, Gustavo-US, born on and used for gated work ONLY via the home exit. Future geography = newborn profile on that exit.
Q4 VOUCH: Container gets its OWN VNC/noVNC viewer (do NOT retarget the merchant viewer's port 8097). Wake surface v1 = Muse chat, raised by Felix only after confirming a genuine vouch moment. No cold-start sessions expecting a vouch; unanswered vouch = freeze, abandon cleanly, journal, fall back to Gustavo taking the link on his phone.
Q5 CONCURRENCY: One active session at a time in v1 (not permanent). Second request queues or fails loud; never shares netns/profile.
Q6 OWNERSHIP: Felix-driven v1; the future browser-automation domain adopts it later with the decisions log + journal as handover package.
Q7 ACCEPTANCE: Stage A = infra pass with NO real target (egress verified, fingerprint self-checks: WebGL renderer, UA/timezone/locale, public bot-check page). Stage B = the NEXT Accelerant invitation; pass = CleanID clears + questions load + survey ends by the site's own logic. One clear = v1 accepted; second clear on same setup = stable tactic.
Q8 RETENTION: Journal append-only, kept indefinitely, readable by Gustavo + Felix only (you are receiving the architecture/decisions, NOT the live journal, per Q8). Active profile persists indefinitely; burned profile quarantined, deleted 30 days after retirement.

DETAIL QUESTIONS FOR YOU:
1. IMAGE/COMPOSE SPEC: Concrete Docker setup for ARM64 — base image, browser choice (Google Chrome has no general ARM64 Linux build; Playwright Chromium ARM64 is what felix-browser runs today — is Chromium acceptable fingerprint-wise vs Chrome, or is there a better ARM64 option?), minimal desktop stack (which WM/DE, Xvfb vs Xorg-dummy), and how to wire CDP + the container's own VNC/noVNC so both are reachable by Felix/Gustavo but never public.
2. GPU/WEBGL: How to pass /dev/dri/renderD128 into the container and verify Chromium actually uses it (not SwiftShader). What WebGL renderer string should Stage A expect from virtio-GPU on Ampere, and is that string itself a tell vs a typical home laptop?
3. TAILSCALE SIDECAR: Exact container config — official tailscale/tailscale image vs tailscaled in the browser image, required caps/devices (/dev/net/tun, NET_ADMIN), TS_* env / `tailscale up --exit-node=...` flags (incl. whether --exit-node-allow-lan-access is needed for CDP/VNC reachability), state persistence, and the egress-verification check (endpoint + expected result for home exit).
4. RESOURCE FLOOR: Docker cpu/memory limits or reservations that give one Chromium a reliable floor on 2 shared cores (the other tenant, Scout's Chrome, is being quieted by Gustavo but is not ours to control) + a concrete pre-flight load threshold (loadavg / cpu pressure via cgroup v2 PSI?) at which a session must refuse to start.
5. CONTAINER TELLS AUDIT: Rank the Docker fingerprint tells by likely CleanID relevance — /.dockerenv, cgroup paths in /proc, hostname/MAC, missing systemd, font set, screen geometry, ARM CPU specifics — with a mitigation for each mitigation-worthy one (e.g. font packages to install, plausible screen resolution, hostname choice). Which tells are NOT worth chasing?
6. PROFILE MECHANICS: Volume layout for the persistent profile + Tailscale state, snapshot/rollback approach before each real attempt, and the quarantine/delete mechanics for a burned profile at 30 days.
7. SESSION LIFECYCLE AS BUILD STEPS: Turn the lifecycle (request -> exit select -> pre-flight -> browser start -> work -> vouch freeze -> teardown -> journal) into an ordered build task list Felix can implement: scripts/compose profiles/files to create, in dependency order, with the journal entry schema as a concrete file format.
8. RISKS / GAPS: Anything in the decided set that will predictably fail in detail — say it plainly now, with the cheapest alternative that stays inside Gustavo's decisions.

Answer as a detail spec Felix can build from, sectioned 1-8 to match. Locked decisions stay locked; flag conflicts, don't silently override them."""

body = {
    "caller": "felix",
    "target": "argon",
    "procedure": "argon.consult",
    "params": {"prompt": prompt, "delivery_mode": "auto", "thinking_level": "high"},
    "priority": "high",
    "ttl_sec": 172800,
}
data = json.dumps(body).encode()
req = urllib.request.Request(
    "https://ssh.aylons.com/v2/axi/submit", data=data, method="POST",
    headers={"Authorization": "Bearer " + tok, "Content-Type": "application/json", "Connection": "close"})
try:
    with urllib.request.urlopen(req, timeout=60) as r:
        print(r.status)
        try:
            print(r.read().decode(errors="replace")[:800])
        except http.client.IncompleteRead as e:
            print(e.partial.decode(errors="replace")[:800])
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read().decode(errors="replace")[:800])
