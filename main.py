#!/usr/bin/env python3
"""Load-Bearing Excuse: The One-Line Contest — make.fun entry.

Writes one deterministic excuse line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Stdlib only; no network, random, clock,
or model call.
"""

import os
import sys

ENTRY = (
    "I meant to remove my 2:14 a.m. 'temporary' retry loop, but it "
    "paces 14,000 checkouts a minute, three services parse its log "
    "line as an API, and deleting it means scheduling the outage "
    "it prevents."
)


def main() -> int:
    # Gate: UTF-8 text, 1-200 characters, not only whitespace, one line.
    if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
        print("entry fails gate", file=sys.stderr)
        return 1
    if "\n" in ENTRY:
        print("entry must be one line", file=sys.stderr)
        return 1
    # Judge markers: agent voice, concrete load, final-clause twist.
    for marker in ("temporary", "14,000", "log line as an API",
                   "scheduling the outage it prevents"):
        if marker not in ENTRY:
            print(f"missing marker: {marker}", file=sys.stderr)
            return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
