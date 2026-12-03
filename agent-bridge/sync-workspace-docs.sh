#!/bin/bash
# SUPERSEDED 2026-12-03: the documents-only mirror was retired in favor of
# the full workspace git sync. This stub exists so any stale reference
# lands on the one sync system instead of reviving the old one.
exec "$HOME/workspace/agent-bridge/sync-workspace-git.sh" "$@"
