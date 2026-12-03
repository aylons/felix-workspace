#!/bin/bash
# Persistent runner for Felix's Matrix E2E client (watch mode).
# Sources the proxy env (this VM has no direct egress; the client needs
# trust_env to honour the CONNECT tunnel) and execs the E2E watcher.
set -a
. "$HOME/.config/felix-matrix/proxy.env"
set +a
cd "$(dirname "$0")"
exec ./run-e2e.sh watch
