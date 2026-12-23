# Same CI Job, Opposite Result: macOS vs Linux Filesystem Case Sensitivity

A minimal, reproducible demo showing why a test that passes on a macOS runner (or MacBook) can fail instantly in Linux CI.

## The Bug
- The file on disk is **`config.json`** (lowercase).
- The code opens **`Config.json`** (capital `C`).
- Default macOS APFS is **case-insensitive** → `open("Config.json")` succeeds (`exit 0`).
- Linux ext4 (`ubuntu-latest`) is **case-sensitive** → `open("Config.json")` raises `FileNotFoundError` (`exit 1`).

## Reproduce Locally (1 Command)
```bash
python3 check_ci_diff.py
```

## Reproduce in CI (Both OSes Side by Side)
Run `.github/workflows/linux-vs-macos.yml` on GitHub Actions (`ubuntu-latest` + `macos-latest` with `fail-fast: false`). Both runners execute the exact same `python3 check_ci_diff.py` command.

## Real Output Observed on macOS (`macos_output.txt`)
```text
OS:                 Darwin 25.6.0 (arm64)
Python:             3.9.6
Case-sensitive FS:  False
Directory listing:  ['config.json']
Opening:            Config.json
Result:             PASS (loaded {'service': 'ci-case-sensitivity-demo', 'status': 'ok'}) in 1.15 ms
EXIT_CODE=0
```
