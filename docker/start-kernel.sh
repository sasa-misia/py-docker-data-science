#!/bin/bash
# Starts the Spyder/Jupyter kernel and writes the connection file the host connects with.
set -euo pipefail

KERNEL_DIR="${WORK_DIR:-/workspace}/kernel"
CONNECTION_FILE=spyder-kernel-connection.json
KERNEL_FILE="$KERNEL_DIR/$CONNECTION_FILE"
HOST_IP="127.0.0.1" # the host reaches the published ports here
MAX_WAIT_SECONDS=60

mkdir -p "$KERNEL_DIR"
rm -f "${KERNEL_DIR:?}/spyder-kernel-connection.json"

python -m spyder_kernels.console \
    --ip=0.0.0.0 \
    --shell=8888 \
    --iopub=8889 \
    --stdin=8890 \
    --control=8891 \
    --hb=8892 \
    --IPKernelApp.connection_file="$KERNEL_FILE" &
KERNEL_PID=$!
trap 'kill "$KERNEL_PID" 2>/dev/null || true' TERM INT

# the file must be complete, not only present, before it is edited
for ((waited = 0; ; waited++)); do
    if jq -e .key "$KERNEL_FILE" > /dev/null 2>&1; then break; fi
    if ! kill -0 "$KERNEL_PID" 2> /dev/null; then
        echo "The kernel stopped while starting: see the messages above." >&2
        exit 1
    fi
    if ((waited >= MAX_WAIT_SECONDS)); then
        echo "The kernel wrote no connection file in $MAX_WAIT_SECONDS seconds." >&2
        exit 1
    fi
    sleep 1
done

jq --arg ip "$HOST_IP" '.ip = $ip' "$KERNEL_FILE" > "$KERNEL_FILE.tmp"
mv "$KERNEL_FILE.tmp" "$KERNEL_FILE"

echo "Kernel ready. Connect with: kernel/$CONNECTION_FILE"
echo "Open a terminal in the container with: docker compose exec python zsh"

# the container lives as long as the kernel, so a crash is visible and restarts it
wait "$KERNEL_PID"
