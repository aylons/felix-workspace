# Claim-Path Fix — Implementation Record (coordinator, 2026-11-12)

**Status: IMPLEMENTATION BLOCKED on VPS reachability — nothing was implemented, merged, or deployed in this session, and no service was restarted.** This record states exactly what is staged and the resume sequence. Felix should not treat this program as shipped.

## What happened

- Assessment and architecture were completed from the bridge's HTTPS surfaces (ledger reads + repo file API), which worked for the first ~40 minutes and intermittently after.
- **SSH to bruno-home never worked in this session** — every attempt across ~1 hour failed: tailnet path (`ssh-vps.sh` / tsconnect) died at proxy CONNECT or banner exchange; the sshproxy fallback to ssh.aylons.com hung or timed out at banner exchange. The bridge HTTPS API alternated between working and 504 gateway timeouts (consistent with the known edge-proxy failure mode in AGENTS.md; it self-recovered partially by session end — the last Argon status read succeeded).
- Everything past the architecture step runs on the VPS: Flash/Argon-model via `agy`, the coding agents via `opencode`, git for the branch audit and the fix branch, the hub DB and journals for the pending evidence. With no SSH, none of it can execute. The repo file API is read-only, so the fix cannot be authored or tested from Felix's side either — and per the orchestration doctrine the coordinator does not hand-write an unverified implementation in any case.

## What IS done (artifacts in this directory)

- `assessment.md` — root cause from code + ledger, spec Q1–Q4 answered, defects C1–C7 with file:line citations. Two evidence items marked PENDING (relay journal windows; hub aggregates + dead-branch existence).
- `branch-audit.md` — established branch state from the Nov 9 record + the exact audit commands (§2) to run before any implementation. **The audit has NOT been run against live git.**
- `architecture.md` — coordinator design: work items F1–F6, parameter table, R1–R6 trace, 8 named tests, rollout/rollback. §7 Argon reconciliation is open.
- `flash_prompt.txt` — the Flash assessment prompt, ready to fire.
- `impl_prompt.txt` — the implementation task prompt (self-contained spec of F1–F6 + tests), ready to hand to opencode/agy.
- **Argon (bridge agent) consult submitted:** `req_33641ca2b2b3`, target argon, procedure argon.consult, TTL 172800 s. Last observed state (2026-11-12 ~01:20 CST): QUEUED, attempt_count 0 — Argon's worker had not claimed it yet. Its answer will arrive as an `argon.consult_result` to felix via the wake hook; harvest it into `architecture.md` §7 before implementing (if it contradicts the coordinator design, reconcile explicitly, Nov 9 pattern). Note the consult is itself riding the claim machinery under repair — QUEUED-and-unclaimed is tonight's defect in miniature; its 48 h TTL means it survives to be claimed when Argon's daemon cycles.

## Resume sequence (run in this order when SSH is back)

1. **Evidence first, before any relay restart** (a relay restart runs `reconcile_orphaned_worktrees` and can reap forensic state):
   - `journalctl -u faifo-worker-relay --since "2026-11-11 05:40 UTC" --until "2026-11-11 06:40 UTC"` and `--since "2026-11-11 18:20 UTC" --until "2026-11-11 19:05 UTC"`, grepping the three task req_ids — settles "heartbeating then TTL-killed" vs "claimer died" (assessment Q3 residual).
   - Read-only hub queries: all `opencode.execute_task` rows by state; full rows for the three tasks.
   - `git branch --list 'feat/task-req_da4e448723fe' 'feat/task-req_5d6a39f54e78'` — C6 work-destruction evidence.
   - Append findings to `assessment.md`.
2. **Branch audit:** run `branch-audit.md` §2 verbatim; append output. If any unmerged branch already touches TTL/lease/sweep behavior, stop and fold it into the architecture step.
3. **Flash pass:** `sudo -n -u aylons env HOME=/home/aylons bash -c 'cd /home/aylons/projects/faifo && nohup /home/aylons/.local/bin/agy -p "$(cat <flash_prompt file uploaded to VPS>)" --mode plan --model gemini-3.8-flash-high > /tmp/flash_claim.log 2>&1 &'`, poll the log; save output as the Flash section of `assessment.md`.
4. **Argon reconciliation:** fold req_33641ca2b2b3's answer (or an agy gemini-4-argon pass with `argon_prompt.txt`) into `architecture.md` §7.
5. **Implement:** dispatch `impl_prompt.txt` to opencode under aylons (model litellm/gemini-3.8-flash; branch `fix/captain-claim-path`), coordinator reviews the diff critically against F1–F6, independently re-runs the full offline suite in the branch worktree, records counts here.
6. **Report to Felix** with the deploy recommendation. Deploy remains Felix's step.

## Deploy steps (for Felix, post-implementation — unchanged from architecture.md)

1. Record pre-merge master SHA; `git merge --ff-only fix/captain-claim-path` in `/home/aylons/projects/faifo`.
2. Restart `faifo-worker-relay` (new registration TTL 86400 upserts; relay F4/F5/F6b live).
3. Restart `faifo-operator-edge`, then `faifo-felix-edge` (broker F1/F2/F6a + captain F3 live in-process; expect felix-edge's known ~90 s slow stop).
4. Verify: hub_procedures shows execute_task TTL 86400; a synthetic execute_task probe is claimed within seconds and its heartbeat extends ttl_expires_at; Nov 9 checks unchanged (captain_dispatch registrations, gate TTLs 86400, QUEUED gates 0). Then Felix's A1–A3 acceptance per the spec (A1 re-mints the exit-rule retrofit as wanted work; R6: the AliExpress task is NOT revived).

## Rollback (exact)

```bash
sudo -u aylons git -C /home/aylons/projects/faifo checkout master
sudo -u aylons git -C /home/aylons/projects/faifo reset --hard df078b1b5cbc9a29d616932b647498a350a01097
sudo systemctl restart faifo-worker-relay.service
sudo systemctl restart faifo-operator-edge.service
sudo systemctl restart faifo-felix-edge.service
```
Code-only; no schema changes exist in the design. Caveat: rows minted under the new 86400 s TTL keep that row-level value after rollback and are again subject to the old lease-blind sweep — keep any rollback window short. The fix branch and worktree remain for forensics.
