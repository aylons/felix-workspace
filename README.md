# Felix workspace — git architecture

This workspace (`~/workspace` on Felix's VM) is a git repository, set up
2026-12-03 on Gustavo's instruction. This README is plain (non-sensitive)
and describes the arrangement as built.

## The three copies

- **Workspace repo (this one):** the full tracked set — documents, specs,
  code, configs, plus the sensitive document sets listed below. This is
  Felix's working tree and the source of truth.
- **bruno-home (full remote, Gustavo's hardware):** bare repo
  `~/felix-workspace.git` on bruno-home, plus a full working clone
  `~/felix-workspace` there that Gustavo can view and edit. The clone
  holds the FULL set, sensitive documents included, in plaintext — it
  never leaves Gustavo's hardware.
- **GitHub (non-sensitive mirror only):** a separate mirror repo on this
  VM (`~/workspace-github-mirror`) whose tree is the tracked set MINUS
  the sensitive paths, with origin `aylons/felix-workspace` (private).
  The sensitive set never goes to GitHub in any form. git-crypt is NOT
  used (Gustavo's decision, 2026-12-03: sensitive set stays off GitHub
  entirely rather than encrypted on it).

## The sensitive set (never on GitHub)

The canonical list lives in ONE place: `SENSITIVE_PATHS` in
`agent-bridge/sync-workspace-git.sh`. It currently enumerates:
`benefits-assessment-2027/`, `french-civil-status/`,
`vietnamese-passport-leo/`, `ynab/`, `phone_transcripts/`, `journal/`,
`email/`, `finance-research/`, `gift-card-register.md`, `user/files/`,
`user/cvs-gift-card.txt`, and the goal directories
`goals/amazon-return-policy-settlement-claims-both-spouses/`,
`goals/argonne-2027-open-enrollment/`,
`goals/bank-search-and-split-away-from-capital-one/`.
These are ordinary tracked paths in the workspace and bruno-home repos.

## What is never tracked anywhere

- Credential files, in any form: `.env`, `*.key`, `*.pem`, and any path
  matching secret/credential/token/password patterns. Credentials belong
  in the Secure Vault, not in git. A guard in the sync script checks
  every staged file before each commit it makes and rejects
  credential-pattern files and any file over 50 MiB. (This VM's git
  wrapper does not run repo hooks at all, so the guard lives in the
  sync script, not in `.git/hooks`.)
- Media/recordings, model blobs, browser profiles and session state
  (`.hatch-browser/`), venvs, caches, build artifacts, tool binaries,
  archives, databases, and agent tool-output trees — see `.gitignore`.
  Untracked material stays local to this VM.

## Sync

`~/workspace/agent-bridge/sync-workspace-git.sh` runs about every
15 minutes (cron job `workspace-docs-sync`): commit workspace changes if
any → push the full set to bruno-home and fast-forward Gustavo's clone →
rebuild the GitHub mirror from the committed tree with the sensitive
paths removed → commit the mirror → push to GitHub. It is flock-guarded
and idempotent; a no-change run creates no commits. Success is silent;
failures are reported.

Editing in the bruno-home clone: commit and push there (to the bare
repo); if bruno/main ever carries commits the workspace lacks, the sync
stops and reports instead of overwriting — Felix reconciles.

## GitHub leg — status and the step Gustavo owes

As of 2026-12-03 the GitHub leg is READY BUT BLOCKED:
- Creating `aylons/felix-workspace` through the GitHub connector failed:
  the Muse GitHub integration returned 403 "Resource not accessible by
  integration" for repository creation.
- `gh` is not authenticated on this VM, and direct SSH to github.com is
  reset by this VM's egress proxy.
- Owed by Gustavo, on this VM: create the private repo `felix-workspace`
  under his account (or grant the integration repo-creation access),
  then run `gh auth login` and `gh auth setup-git` so HTTPS pushes work.
  Until then every sync completes the local + bruno-home legs, builds
  and commits the mirror locally, attempts one push, and reports the
  GitHub failure (exit 3) — no retry loop.

## History note

This repo supersedes the documents-only mirror
`felix-workspace-documents` built earlier on 2026-12-03. That repository
remains in place on bruno-home as history; its updates stopped when this
sync took over (the old `sync-workspace-docs.sh` is now a stub that
forwards here). Its content is a subset of this repo's tracked set.
