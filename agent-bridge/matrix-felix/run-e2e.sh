#!/bin/bash
# Wrapper for felix_e2e.py: libolm lives in ./native, code in ./e2e-venv.
cd "$(dirname "$0")"
export LD_LIBRARY_PATH="$PWD/native/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
exec "$PWD/e2e-venv/bin/python" "$PWD/felix_e2e.py" "$@"
