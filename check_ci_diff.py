"""Reproducible Linux vs macOS CI difference: filesystem case sensitivity.

The file on disk is `config.json` (lowercase).
This script opens `Config.json` (capital C):
- On macOS (default APFS, case-insensitive): PASSES (exit 0)
- On Linux (ext4, case-sensitive): FAILS with FileNotFoundError (exit 1)
"""

import json
import os
import platform
import sys
import tempfile
import time


def probe_case_sensitivity() -> bool:
    """Return True if the current filesystem is case-sensitive."""
    with tempfile.TemporaryDirectory() as d:
        lower = os.path.join(d, "probe.txt")
        upper = os.path.join(d, "PROBE.txt")
        with open(lower, "w", encoding="utf-8") as f:
            f.write("ok")
        return not os.path.exists(upper)


def main():
    t0 = time.perf_counter()
    target = "Config.json"  # File on disk is lowercase: config.json
    is_case_sensitive = probe_case_sensitivity()

    print(f"OS:                 {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Python:             {platform.python_version()}")
    print(f"Case-sensitive FS:  {is_case_sensitive}")
    print(f"Directory listing:  {sorted(f for f in os.listdir('.') if f.endswith('.json'))}")
    print(f"Opening:            {target}")

    try:
        with open(target, "r", encoding="utf-8") as f:
            data = json.load(f)
        elapsed_ms = (time.perf_counter() - t0) * 1000
        print(f"Result:             PASS (loaded {data}) in {elapsed_ms:.2f} ms")
        sys.exit(0)
    except FileNotFoundError as exc:
        elapsed_ms = (time.perf_counter() - t0) * 1000
        print(f"Result:             FAIL ({type(exc).__name__}: {exc}) in {elapsed_ms:.2f} ms")
        sys.exit(1)


if __name__ == "__main__":
    main()
