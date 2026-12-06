#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Writes one sentence predicting Bitcoin in 2027 to
MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output).

Anchors re-grounded live at build time (6 Dec ~07:45 WIB, Finnhub /
Oreum / TokenTimes): spot ~$43,000 (Oreum 08:00 UTC hour close
$42,993.12), flush low $40,832.87, recovery high $44,997.69, 5 Dec daily
close $45,028.17, 4 Dec close $45,500. The tape has not moved from the
riset anchors, so the line stands unchanged.
"""
import os

# Measured from the written entry.txt: 136 chars, 136 bytes for the line
# (137 bytes with the trailing newline), 1 line, 1 period (terminal).
# Gate is 1-200 chars: inside.
ENTRY = (
    "In 2027 Bitcoin reclaims $100,000 by June, and the same people who "
    "sold $40,832 will call the bounce 'obvious' from their $43,000 entry."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
