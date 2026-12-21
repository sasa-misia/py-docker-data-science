"""Asks the running kernel for a sum, the way Spyder and Jupyter talk to it."""

import sys
import time
from pathlib import Path

from jupyter_client import BlockingKernelClient

WAIT_SECONDS = 90


def main(connection_file: Path) -> None:
    deadline = time.monotonic() + WAIT_SECONDS
    # start-kernel writes this address when the file is complete
    while '"127.0.0.1"' not in _read(connection_file):
        if time.monotonic() > deadline:
            sys.exit(f"no connection file in {WAIT_SECONDS} seconds")
        time.sleep(0.5)

    client = BlockingKernelClient(connection_file=str(connection_file))
    client.load_connection_file()
    client.start_channels()
    client.wait_for_ready(timeout=WAIT_SECONDS)
    reply = client.execute_interactive("assert 1 + 1 == 2", timeout=WAIT_SECONDS)
    client.stop_channels()
    if reply["content"]["status"] != "ok":
        sys.exit(f"the kernel answered: {reply['content']}")


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


if __name__ == "__main__":
    main(Path(sys.argv[1]))
