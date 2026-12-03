# Claim-Path Fix — Branch Audit (coordinator, 2026-11-11/12)

**Status: PENDING VPS ACCESS.** Git state lives only on bruno-home (`/home/aylons/projects/faifo`); SSH was unreachable from Felix's side for the entire session so far (tailnet proxy banner timeouts / CONNECT closed; sshproxy fallback hangs; bridge repo API exposes file reads + stale-bundle search only — no branch endpoint). This document records (1) what is already established from the Nov 9 audit and the deployed state, (2) the exact audit to run the moment SSH returns, BEFORE any implementation. **No implementation may start until §2 is executed and appended here** (sheath precedent: unmerged work may already exist).

## 1. Established state (from the Nov 9 program record, verified then)

- Master is at `df078b1b5cbc9a29d616932b647498a350a01097` (fast-forward of `fix/captain-gate-loop`, 2026-11-09). The branch `fix/captain-gate-loop` therefore equals master at its tip commit; it is not unmerged work anymore.
- 27 local branches existed at Nov 9 audit; no remotes (push targets are local-only in practice; relay `push_branch_on_complete` defaults off via env `FAIFO_PUSH_BRANCH_ON_COMPLETE=0` unless set).
- **`feat/operator-sla-phase1` is unmerged and touches `services/scout/faifo/axi_broker.py`** (60 s SLA clamp work). Tonight's fix will also touch `axi_broker.py` → merge-sequencing conflict risk is KNOWN and must be handled by keeping tonight's broker delta minimal and textual-conflict-aware. Do not merge or rebase that branch in this program.
- Hacker-task branches `feat/task-<req_id>` accumulate per build. **`feat/task-req_f28a28c6aa7e` holds the completed Papa Johns build** — acceptance A3 requires it be unaffected; the relay's orphan-reconcile logic deletes task branches with 0 commits ahead and reaps terminal-state worktrees, so any test/replay activity must not let reconcile touch it (it has commits ahead, so the known code path preserves the branch; verify, don't assume).
- Whether `feat/task-req_da4e448723fe` / `feat/task-req_5d6a39f54e78` still exist is itself evidence for defect C6 (work destruction) — check first, before any relay restart (a relay restart runs `reconcile_orphaned_worktrees` on startup and could reap evidence).

## 2. Audit commands (run verbatim on bruno-home when SSH returns; append output here)

```bash
cd /home/aylons/projects/faifo
git status --porcelain | head -20
git log --oneline -3 master
git branch -a --format='%(refname:short) %(objectname:short) %(committerdate:iso)'
# Unmerged branches and their distance from master:
for b in $(git for-each-ref --format='%(refname:short)' refs/heads/); do
  echo "$b ahead=$(git rev-list --count master..$b) behind=$(git rev-list --count $b..master)"
done
# Any unmerged work touching the claim path?
for b in $(git for-each-ref --format='%(refname:short)' refs/heads/); do
  git diff --stat master...$b -- services/scout/faifo/axi_broker.py \
    services/scout/core/axi_worker_relay.py services/scout/faifo/captain.py \
    | grep -q . && echo "CLAIM-PATH TOUCH: $b"
done
git worktree list
ls .worktrees/ 2>/dev/null
# Evidence check for C6:
git branch --list 'feat/task-req_da4e448723fe' 'feat/task-req_5d6a39f54e78' 'feat/task-req_f28a28c6aa7e'
# Working-tree dirt in the main checkout (the edges run from it):
git stash list | head
```

## 3. Audit questions to answer in the appended output

1. Does any unmerged branch already change TTL/lease/sweep behavior in `axi_broker.py` or `axi_worker_relay.py`? (If yes: stop, fold it into the architecture step — do not duplicate it.)
2. Is the main checkout clean? (The production edges import from it; a dirty tree changes what "deploy" means.)
3. Do the two dead tasks' branches exist? (C6 evidence.)
4. How many stale `feat/task-*` branches / `.worktrees/task-*` dirs exist? (Reconcile cost feeds defect C4's provisioning-latency analysis.)

## 4. Audit output (EXECUTED 2026-11-12, resume session, live git on bruno-home)

- **Master moved overnight:** `df078b1` → **`909705c`** via two commits: `2f70e3f fix(captain): query capability_title via json_extract on params_json` (the capability-title deploy, ff-merged 2026-11-11 05:49Z) and `909705c fix(tasker): standalone tasks, exact task_name, Set Clipboard (105) + Launch App (20) action mappings`. ⇒ `fix/captain-claim-path` forks from **909705c**, and the rollback anchor is the pre-merge SHA recorded at deploy time (909705c as of this audit), NOT df078b1.
- **Q1 — No competing claim-path fix.** Claim-path touch scan over all 31 branches flags exactly two: `feat/operator-sla-phase1` (KNOWN — SLA clamp work in axi_broker.py, ahead=7/behind=70, stays unmerged; tonight's broker delta must stay minimal to bound the eventual textual conflict) and `feat/task-req_6cb969da127a` (a hacker-task branch whose only claim-path change is a 3-line deletion in captain.py for a PYTHONPATH-shadowing fix — no TTL/lease/sweep content). No unmerged branch changes TTL/lease/sweep behavior. Implementation may proceed without folding anything in.
- **Q2 — Main checkout: no modified tracked files.** Dirt is untracked only (`deploy_mudroom_navigator.py`, `docs/agent_sync/*` prompt/handoff files). Deploy semantics unchanged.
- **Q3 — Dead tasks' branches: GONE.** `feat/task-req_da4e448723fe`, `feat/task-req_5d6a39f54e78` (and the fourth casualty `feat/task-req_2a0767560c6c`) do not exist. `feat/task-req_f28a28c6aa7e` intact (ahead=1, behind=1). C6 confirmed in the concrete case.
- **Q4 — Worktree sprawl:** 15 registered worktrees vs **52 directories** under `.worktrees/` (≈37 stale/unregistered) and 31 local branches (incl. 7 stale `feat/task-*` with 1 commit each from the Oct era). Every relay provisioning pass reconciles this sprawl under the global git flock — direct C4 provisioning-latency evidence.
- Verbatim per-branch ahead/behind table and the touch scan were captured in the resume session transcript; summary values above are from that output.
