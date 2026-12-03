# Wall-Breaker Browser Capability — High-Level Architecture (DRAFT)

For Gustavo's review, 2026-11-01 evening. Design thinking only — no implementation, no detail pass (Argon's, later). Governing decisions: `survey-game-strategy-2026-11-01.md` (strategy) and `browser-automation-domain-brief.md` (domain shape). Where this draft and Uncle Ho's eventual domain direction disagree, Ho's direction governs.

## 0. What this is

A standing tool inside the browser-automation domain: a real, headed browser running in a minimal desktop VM on the VPS, with a persistent identity and a dynamically selectable network exit. Felix reaches for it when a normal automated browser hits an anti-bot / anti-AI wall — fingerprint gates (e.g. IDSuite CleanID), soft IP blocks, and challenge pages designed for a human.

It is an *escalation tier*, not the default browser. Cheap paths stay cheap: plain fetch and the existing felix-browser handle unwalled work. The wall-breaker is spent only when a wall is actually in evidence.

**Scope line (unchanged from the strategy):** Gustavo's own accounts, his own invited surveys, his real profile and honest answers. One individual answering with machine help — never mass answering, never synthetic respondents. This is both the ethical boundary and the technical strategy: the gates are tuned to catch scale, and this rig deliberately has none.

## 1. Components and fit with the domain's service shape

| Component | Role | Plugs into |
|---|---|---|
| **Browser VM** | Minimal desktop VM on the VPS host; real Chrome, headed, one persistent profile per identity class. Isolated from the host and from other tenants' workloads. | Execution runtime — it's the runtime's heavy browser backend, alongside (not replacing) felix-browser. |
| **Exit fabric** | The VM is a tailnet member that binds one exit per session: VPS native egress (default), home (homeassistant node), Brazil (future node), hackerspace (bruno-lhc-exit), or any exit Gustavo adds later. | Session & credential custody — exit identity is part of session state, held and audited like a credential. |
| **Profile vault** | Persistent browser profiles (cookies, fingerprint history, per-site state) stored with the VM, versioned/snapshotted so a profile can be rolled back or retired. One profile per identity class; never mixed across purposes. | Session & credential custody — humans still enter credentials once via viewer; profiles age in place. |
| **Vouch relay** | Detects human-only moments mid-session, freezes the session in place, raises a structured "blocked on X" to the driver, and hands Gustavo a live viewer on demand. | Human-step relay — same mechanism the domain brief specifies, extended from MFA codes to fingerprint/CAPTCHA presence checks. |
| **Session controller** | Owns the lifecycle in §2: takes a run request, selects and verifies the exit, starts/attaches the browser, enforces the guardrails, tears down, writes the journal. | Procedure registry + execution runtime — procedures declare "needs wall-breaker" and an exit policy; the controller provisions accordingly. |
| **Tactics journal** | Append-only record of every attempt (§6). The domain's institutional memory for walls. | Cross-cutting — read by the controller at session start, written at teardown, mined when a procedure is re-registered. |

Guardrail fit: wall-breaker sessions inherit per-procedure guardrails wholesale — read-only by default, action whitelists, per-site backoff, fail-loud validation. The capability adds exactly two guardrails of its own: **no exit switching mid-session**, and **no wall-breaker use without a journal entry** (an unlogged attempt teaches nothing and risks the profile).

## 2. Session lifecycle

1. **Request.** A procedure run (or Felix directly, as driver) requests a wall-breaker session, declaring: target site/procedure, exit policy (a named exit, or "match profile geography"), identity class/profile, and the action whitelist already registered for the procedure.
2. **Exit selection.** Controller resolves the policy to one concrete exit. Default: VPS native egress. Home or Brazil are chosen when the task's identity or geography calls for them. The selection is recorded before anything starts.
3. **Pre-flight.** Controller brings the VM to the bound exit and *verifies* egress (§3) and host headroom (§4). Pre-flight failure is a loud failure — the session never starts on an unverified exit or a starved host; starting anyway is how profiles get burned.
4. **Browser start.** Chrome starts headed against the VM's desktop, loading the persistent profile for the declared identity class. The exit is now **held** — it cannot change for the life of the session.
5. **Work.** Felix drives (CDP over the tailnet-facing interface only). The procedure's whitelist constrains actions as usual. Session state — exit, profile, start time — is pinned to the run record.
6. **Vouch moments.** On a human-only gate, work pauses *in place* (§5). The browser does not navigate away, retry, or idle-loop; it waits in state until vouched or timed out by policy.
7. **Teardown.** Browser closes (profile persists), exit binding is released, and the controller writes the journal entry (§6) before reporting the run's outcome to the driver. A session that ends without a journal entry is treated as a failed session regardless of its result.

## 3. Exit-selection mechanics

- **Binding mechanism (architecture level):** the VM runs a Tailscale client configured per session to use one exit node — or none, for native VPS egress. Binding happens at session start, from a clean network state, and is locked until teardown. One VM ⇒ one active session at a time; concurrency, if ever needed, means more VMs, never exit-sharing tricks.
- **Exit catalogue:** named exits with metadata — geography, connection class (datacenter / residential / other), owning node, last-verified timestamp. New exits (e.g. a Brazil node) join by being added to the catalogue, not by reconfiguring the browser.
- **Verification before work:** after binding, the controller confirms the session's public egress IP and checks it against the expected exit's known address/geography, plus a coarse connection-class sanity check. Mismatch ⇒ abort before the browser touches the target. This check also catches the failure mode where an exit node advertises routes but isn't actually carrying traffic (advertised ≠ approved ≠ forwarding — all three states exist and only forwarding counts).
- **Consistency rule:** exit geography, profile history, and the account's declared geography must tell one story. A profile that has always exited from Chicago does not suddenly exit from Brazil unless the task itself is Brazilian — and then, ideally, a Brazil-consistent profile does the work (profile/exit pairing is a catalogue decision, flagged in §8).

## 4. Resource protection on a shared, oversubscribed VPS

The 2026-11-01 failure is the design constraint: during the CleanID attempt the VPS host sat at load ~9–10 with another tenant's Chrome consuming most CPU, and the fingerprint stage is exactly the workload that cannot tolerate starvation — heavy JS, timing-sensitive, and judged partly on behaving like a real machine.

Architecture-level answers, in order of preference:

- **CPU reservation for the browser VM.** The VM gets a guaranteed minimum CPU allocation (hypervisor-level shares/reservation or cgroup CPU weights with a floor on the host), sized for one Chrome under fingerprint load. The guarantee matters more than the peak: the gate needs *responsive*, not fast.
- **Pinning as the stronger option.** Dedicate/pin vCPUs to the VM if reservation alone proves insufficient under tenant contention. Costs the host flexibility; held in reserve as the escalation if journal data shows load-correlated failures persisting after reservation.
- **Pre-flight load gate.** The controller samples host load before starting; above a threshold, the session waits or fails loud rather than starting starved. A deferred session is recoverable; a burned profile may not be.
- **Tenant hygiene.** The browser VM is the only browser workload the domain runs on this host under its own control; other tenants' browsers are outside its authority, which is precisely why the guarantee has to be structural (reservation/pinning), not cooperative.
- **Fallback host stays documented.** The ProDesk-at-home variant (VM guest on Gustavo's Proxmox, home egress by construction, no tenant contention) remains the documented fallback if the VPS cannot be made reliable — it is not the plan of record.

## 5. Human vouch relay

- **Detection.** The controller/driver watches for the signatures of a human-only moment: a visible challenge widget, a fingerprint stage that stalls past its normal completion envelope, or a page state that matches a known gate pattern for that site. Detection is conservative — a false vouch request costs Gustavo ten seconds; a missed one can cost the profile.
- **Freeze, don't fidget.** On detection, the session freezes in place: no reloads, no retries, no navigation. The gate sees a person who has paused, which is the most human thing available.
- **Surface to the driver.** A structured "blocked on: fingerprint gate, site X, session Y" goes to Felix (the driver), never directly to Gustavo as a raw alarm. Felix confirms it's a genuine vouch moment (not a transient stall) before involving him — Gustavo is never the escalation path for anything Felix can resolve, and vouching is reserved for what only a human presence resolves.
- **The vouch.** Gustavo gets a live view of the VM desktop (viewer on demand — the felix-remote-viewer pattern, retargeted at the VM) and performs the human step: letting the fingerprint stage complete with a real person present, solving a CAPTCHA, tapping a confirmation. Target cost: ~10 seconds of his attention.
- **Hand-back.** Control returns to Felix in the same session, same page state, same exit. The vouch is logged in the journal as part of the attempt — vouch frequency per site is itself tactical data (a site that demands a vouch every session wants a different tactic than one that demanded it once).

## 6. Tactics journal

Append-only; one entry per attempt, written at teardown. Minimum fields:

- **Context:** procedure/site, date-time, driver, session id.
- **Setup:** exit used (and verified egress), profile id + profile age + rough session count on that profile, host load at start, VM resource mode (reserved/pinned/neither).
- **Encounter:** gate type if any (fingerprint vendor/stage, CAPTCHA, soft block, none), where in the flow it appeared, vouch required (y/n, count).
- **Course:** stop point or completion point, time-in-session, any mid-session anomalies (renderer stalls, navigation quirks).
- **Outcome:** completed / screened or terminated by the site / blocked at gate / failed pre-flight / abandoned — with the site's own terminal text where one exists.

How tactics evolve: before a session on a previously attempted site, the controller surfaces the site's journal history — which exits and profiles have passed its gate, under what host load, with how many vouches. Registration and re-registration of procedures can then encode the winning combination as the default tactic, and demote combinations with repeated failures. New gate types get named and added to the taxonomy (§7) rather than living as anecdotes in chat logs. The journal is the difference between a game that learns and a game replayed from zero every invitation.

## 7. Failure taxonomy — 2026-11-01 evidence, mapped to the architecture

| # | Failure class | 2026-11-01 evidence | Architectural answer |
|---|---|---|---|
| F1 | **Egress soft-block** — datacenter IP silently distrusted; page loads but the flow never releases. | Muse cloud browser on the Navigator/CleanID router: blank hang, no error, no gate shown. | Exit fabric (§3): residential-class exits (home) for identity-bound work; egress verification so the block is attributed to the exit, not guessed at. |
| F2 | **Headless fingerprint failure** — fingerprint stage (CleanID) never completes in a headless browser; its POST fires but routing never happens. | VPS felix-browser (HeadlessChrome): CleanID POST fired ~60 s in, no `/api/survey` POST, no navigation, flow died in the router. | Browser VM (§1): real headed Chrome in a real (if minimal) desktop, persistent profile — the browser presents as a browser, not an automation runtime. |
| F3 | **Renderer wedge under load** — the tab's main thread goes unresponsive; CDP reads time out; the session is unrecoverable in place. | Both attempts: renderer busy/timeouts, worsening with host load ~9–10 from a co-tenant's Chrome. | Resource protection (§4): CPU reservation/pinning + pre-flight load gate; session freeze discipline so a stall is diagnosed, not thrashed. |
| F4 | **Silent-failure ambiguity** — no error surface from the site; cause must be reconstructed from indirect evidence. | Router's own error state exists in page source but was never observed rendered; terminal state unverifiable. | Tactics journal (§6) + verification checks (§3): every attempt leaves evidence, so the next attempt starts from data. |

Not yet observed, expected eventually: exit-node silently not forwarding (covered by §3 verification), profile aging into suspicion from overuse on one site (covered by journal session counts), and gates that demand a vouch on *every* session for a given profile/exit pairing (covered by §5's vouch-frequency data).

## 8. Open questions — for Gustavo / Argon, NOT resolved here

1. **Hypervisor reality on the VPS:** what virtualization layer, if any, is available for the browser VM on bruno-vps — full VM, container with a desktop stack, or a second service beside felix-browser? Reservation/pinning mechanics follow from this. (Argon detail pass.)
2. **Exit catalogue governance:** who approves new exits (Brazil node, future nodes), and what verification cadence keeps "advertised ≠ forwarding" from silently rotting? (Gustavo + Argon.)
3. **Profile/exit pairing policy:** one profile per identity class, or per identity-class × geography? When the Brazil exit is used for Brazil-related tasks, does it get its own profile from birth? (Gustavo.)
4. **Vouch channel:** is the existing remote-viewer pattern (port 8097 service) retargeted at the VM, or does the VM get its own viewer path? What wakes Gustavo — which notification surface, and what quiet-hours policy applies to vouch pings? (Gustavo.)
5. **Session concurrency:** is one active wall-breaker session a permanent constraint, or a v1 simplification? It bounds how the domain schedules gated work. (Argon.)
6. **Domain ownership interaction:** the domain brief leaves the ComEd build ticket's transfer (bancada vs. new domain) and the domain's captaincy to Uncle Ho. Does the wall-breaker register as a domain-owned tool from day one, or as a Felix-driven capability the domain adopts? (Gustavo / Ho, via the pending brief.)
7. **Acceptance test:** which real, low-stakes gated flow bloods the rig first — the next Accelerant invitation, or a deliberately chosen test site? What counts as "passed" — gate cleared once, or cleared with a stable tactic across repeats? (Gustavo.)
8. **Retention:** how long do journal entries and retired profiles live, and who can read the journal (it will contain a map of Gustavo's accounts' gate behavior)? (Gustavo.)

---

*Draft status: high-level only, written 2026-11-01 for Gustavo's evening review. Detail pass to Argon (argon.consult) when Gustavo says go. No AXI submissions made from this draft.*
