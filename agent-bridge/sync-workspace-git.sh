#!/bin/bash
# sync-workspace-git.sh — the ONE workspace git sync (supersedes sync-workspace-docs.sh).
#
# Flow (Gustavo's architecture, decided 2026-12-03):
#   1. Commit any changes in ~/workspace (guard: no credential-pattern, no >50 MiB).
#   2. Push the FULL tracked set to the bruno-home bare repo; fast-forward
#      Gustavo's bruno-home working clone.
#   3. Export the committed tree to the GitHub mirror repo, EXCLUDING the
#      sensitive paths in SENSITIVE_PATHS below (the single canonical list)
#      and any credential-pattern files; commit the mirror if changed.
#   4. Push the mirror to its GitHub origin. Until Gustavo runs
#      `gh auth login` on this VM (and the private repo exists), this push
#      fails: the failure is reported on stderr and the script exits 3,
#      after every other leg has completed. It is not retried in a loop.
#
# Sensitive set boundary: SENSITIVE_PATHS live ONLY in the workspace repo
# and the bruno-home repos (Gustavo's hardware). They never reach GitHub.
# Credential-pattern files are never tracked in any repo (see .gitignore).
#
# Idempotent: a no-change run creates no commits. flock-guarded.
# Exit codes: 0 = full success; 3 = all legs done except GitHub push;
#             1 = a real failure before/within the local+bruno legs.
set -uo pipefail

SRC="$HOME/workspace"
MIRROR="$HOME/workspace-github-mirror"
SSH_WRAPPER="$HOME/workspace/agent-bridge/ssh-vps.sh"
BRUNO_HOST="100.78.234.86"
BRUNO_BARE="/home/felix/felix-workspace.git"
BRUNO_CLONE="/home/felix/felix-workspace"
GITHUB_REMOTE="git@github.com:aylons/felix-workspace.git"
MAX_BYTES=$((50 * 1024 * 1024))

# === THE sensitive path list (single canonical copy — mirror exclusions
# === and verification both read this array; do not duplicate it elsewhere)
SENSITIVE_PATHS=(
  "benefits-assessment-2027"
  "french-civil-status"
  "vietnamese-passport-leo"
  "ynab"
  "phone_transcripts"
  "journal"
  "email"
  "finance-research"
  "gift-card-register.md"
  "user/files"
  "user/cvs-gift-card.txt"
  "goals/amazon-return-policy-settlement-claims-both-spouses"
  "goals/argonne-2027-open-enrollment"
  "goals/bank-search-and-split-away-from-capital-one"
)

LOCK="$HOME/.cache/sync-workspace-git.lock"
mkdir -p "$HOME/.cache"
exec 9>"$LOCK"
if ! flock -n 9; then
  echo "sync-workspace-git: another run is in progress; skipping" >&2
  exit 0
fi

fail() { echo "sync-workspace-git: ERROR: $*" >&2; exit 1; }

[[ -d "$SRC/.git" ]] || fail "workspace repo missing ($SRC/.git)"
[[ -x "$SSH_WRAPPER" ]] || fail "ssh wrapper missing: $SSH_WRAPPER"
command -v rsync >/dev/null || fail "rsync not found"

BRUNO_SSH="ssh -o ConnectTimeout=15 -o ServerAliveInterval=30 -o ServerAliveCountMax=20 -o UserKnownHostsFile=$HOME/.ssh/known_hosts -o ProxyCommand=\"python3 $HOME/workspace/agent-bridge/tsconnect.py %h %p\" -i $HOME/.ssh/id_ed25519"
TS="$(date '+%Y-%m-%d %H:%M %Z')"

# --- Guard over the staged tree (same rules as the pre-commit hook) ------
guard_staged() {
  local repo="$1"
  python3 - "$repo" "$MAX_BYTES" <<'PYEOF'
import re, subprocess, sys
repo, maxb = sys.argv[1], int(sys.argv[2])
BAD = re.compile(r'(secret|credential|token|password|\.env($|[./])|\.key$|\.pem$|\.p12$|\.keystore$|\.ovpn$)', re.I)
def out(*a):
    return subprocess.check_output(['git', '-C', repo, *a])
names = [n.decode('utf-8', 'surrogateescape') for n in
         out('diff', '--cached', '--name-only', '-z').split(b'\0') if n]
bad = [f'credential-pattern: {n}' for n in names if BAD.search(n)]
todo = [n for n in names if not BAD.search(n)]
if todo:
    entries = {}
    for rec in out('ls-files', '-s', '-z').split(b'\0'):
        if not rec:
            continue
        meta, path = rec.split(b'\t', 1)
        entries[path.decode('utf-8', 'surrogateescape')] = meta.split()[1].decode()
    keys = [n for n in todo if n in entries]
    p = subprocess.run(['git', '-C', repo, 'cat-file', '--batch-check=%(objectname) %(objectsize)'],
                       input='\n'.join(entries[n] for n in keys).encode(), capture_output=True)
    for line, n in zip(p.stdout.decode().splitlines(), keys):
        parts = line.split()
        if len(parts) == 2 and int(parts[1]) > maxb:
            bad.append(f'oversized ({parts[1]} > {maxb}): {n}')
if bad:
    print('guard rejected staged files:', *bad, sep='\n  ', file=sys.stderr)
    sys.exit(1)
PYEOF
}

# --- 0. Ensure bruno-home bare repo + working clone ----------------------
"$SSH_WRAPPER" "bash -s" <<EOF || fail "bruno-home repo setup failed"
set -euo pipefail
if [ ! -d "$BRUNO_BARE" ]; then
  git init -q --bare -b main "$BRUNO_BARE"
fi
if [ ! -d "$BRUNO_CLONE/.git" ]; then
  git clone -q "$BRUNO_BARE" "$BRUNO_CLONE"
  git -C "$BRUNO_CLONE" config user.name Felix
  git -C "$BRUNO_CLONE" config user.email felix@aylons.com
fi
EOF

# Workspace remote for bruno (standard remote config only).
if ! git -C "$SRC" remote get-url bruno >/dev/null 2>&1; then
  git -C "$SRC" remote add bruno "felix@$BRUNO_HOST:$BRUNO_BARE" || fail "could not add bruno remote"
fi

# Protect bruno-side commits: if bruno/main has commits the workspace lacks, stop.
GIT_SSH_COMMAND="$BRUNO_SSH" git -C "$SRC" fetch -q bruno main 2>/dev/null || true
if git -C "$SRC" rev-parse -q --verify refs/remotes/bruno/main >/dev/null 2>&1 && \
   git -C "$SRC" rev-parse -q --verify HEAD >/dev/null 2>&1 && \
   ! git -C "$SRC" merge-base --is-ancestor refs/remotes/bruno/main HEAD; then
  fail "bruno/main has commits not in the workspace repo; reconcile before syncing"
fi

# --- 1. Commit workspace changes -----------------------------------------
git -C "$SRC" add -A || fail "git add failed"
guard_staged "$SRC" || fail "guard rejected staged files in workspace"
if git -C "$SRC" diff --cached --quiet; then
  echo "sync-workspace-git: workspace NO_CHANGES"
else
  git -C "$SRC" commit -q -m "Sync workspace $TS" || fail "workspace commit failed"
  echo "sync-workspace-git: workspace COMMITTED $(git -C "$SRC" rev-parse HEAD)"
fi

# --- 2. Push full set to bruno-home + fast-forward the clone -------------
GIT_SSH_COMMAND="$BRUNO_SSH" git -C "$SRC" push -q bruno main:main || fail "push to bruno-home failed"
"$SSH_WRAPPER" "git -C $BRUNO_CLONE pull -q --ff-only origin main" \
  || fail "bruno-home clone fast-forward failed (local edits there?)"
echo "sync-workspace-git: bruno-home updated"

# --- 3. Export non-sensitive mirror --------------------------------------
if [ ! -d "$MIRROR/.git" ]; then
  mkdir -p "$MIRROR"
  git init -q -b main "$MIRROR" || fail "mirror init failed"
  git -C "$MIRROR" config user.name Felix
  git -C "$MIRROR" config user.email felix@aylons.com
fi
if ! git -C "$MIRROR" remote get-url origin >/dev/null 2>&1; then
  git -C "$MIRROR" remote add origin "$GITHUB_REMOTE" || fail "could not add mirror origin"
fi

EXPORT="$(mktemp -d "$HOME/.cache/ws-export.XXXXXX")"
trap 'rm -rf "$EXPORT"' EXIT
git -C "$SRC" archive HEAD | tar -x -C "$EXPORT" || fail "git archive export failed"
for p in "${SENSITIVE_PATHS[@]}"; do
  rm -rf -- "$EXPORT/$p"
done
# Defensive: strip any credential-pattern file that somehow got tracked.
python3 - "$EXPORT" <<'PYEOF'
import os, re, sys
root = sys.argv[1]
BAD = re.compile(r'(secret|credential|token|password|\.env($|[./])|\.key$|\.pem$|\.p12$|\.keystore$|\.ovpn$)', re.I)
for dirpath, _dirs, files in os.walk(root):
    for fn in files:
        rel = os.path.relpath(os.path.join(dirpath, fn), root)
        if BAD.search(rel):
            os.remove(os.path.join(dirpath, fn))
PYEOF
rsync -a --delete --exclude='.git/' "$EXPORT/" "$MIRROR/" || fail "mirror rsync failed"

git -C "$MIRROR" add -A || fail "mirror git add failed"
# The mirror must contain NONE of the sensitive paths — verify, don't trust.
for p in "${SENSITIVE_PATHS[@]}"; do
  if git -C "$MIRROR" ls-files --error-unmatch -- "$p" >/dev/null 2>&1 || \
     git -C "$MIRROR" ls-files -- "$p" | grep -q .; then
    fail "sensitive path present in mirror index: $p"
  fi
  if [ -e "$MIRROR/$p" ]; then
    fail "sensitive path present in mirror tree: $p"
  fi
done
guard_staged "$MIRROR" || fail "guard rejected staged files in mirror"
if git -C "$MIRROR" diff --cached --quiet; then
  echo "sync-workspace-git: mirror NO_CHANGES"
else
  git -C "$MIRROR" commit -q -m "Mirror workspace (non-sensitive) $TS" || fail "mirror commit failed"
  echo "sync-workspace-git: mirror COMMITTED $(git -C "$MIRROR" rev-parse HEAD)"
fi

# --- 4. Push mirror to GitHub (known-blocked until Gustavo's gh auth) ----
if git -C "$MIRROR" push -q origin main:main 2>/tmp/sync-gh-push.err; then
  echo "sync-workspace-git: github pushed"
  echo "sync-workspace-git: done"
  exit 0
else
  echo "sync-workspace-git: GITHUB_PUSH_FAILED (exit $?) — GitHub leg still blocked; all other legs completed. Error:" >&2
  sed 's/^/  github: /' /tmp/sync-gh-push.err >&2
  exit 3
fi
