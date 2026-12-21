#!/bin/bash
# Everything that must pass before a commit, run inside the container (docs: CONTRIBUTING.md).
set -euo pipefail
cd /workspace

uv lock --check
ruff check --no-cache .
ruff format --no-cache --check .
pytest -q -p no:cacheprovider tests
python examples/check_environment.py
zsh -ic 'whence _zsh_autosuggest_start _zsh_highlight' > /dev/null

# the kernel starts and answers, as Spyder and Jupyter need
folder=$(mktemp -d)
WORK_DIR="$folder" start-kernel &
kernel=$!
trap 'kill "$kernel" 2> /dev/null || true' EXIT
python docker/ask_kernel.py "$folder/kernel/spyder-kernel-connection.json"
echo "All checks passed ($VARIANT)"
