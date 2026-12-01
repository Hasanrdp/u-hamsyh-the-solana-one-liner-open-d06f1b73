#!/usr/bin/env python3
"""The Solana One-Liner Open -- make.fun entry.

The program writes a single line of copy to /output/entry.txt: a pitch for
the Solana network aimed at someone who has never used it. The line names
one concrete thing the network does well -- a kid with a phone selling a
drawing to a stranger across the ocean, paid in a second for less than a
cent with no bank taking a cut -- in plain words a non-crypto reader can
follow, with no coin, no price and no promised return in it.

The run is fully deterministic: the same bytes on every run, no network,
no randomness, no environment input, standard library only. Before the
program prints anything it checks the line against a pinned byte count
and SHA-256, so a changed line fails loudly instead of silently
submitting something else.
"""

import hashlib
import os
import sys

LINE = "Solana lets a kid with a phone sell a drawing to a stranger across the ocean \u2014 paid in a second, for less than a cent, with no bank taking a cut."

EXPECTED_BYTES = 147
EXPECTED_SHA256 = "bbbe698e332be14ff3aa39a51943e8c2348899c9973eb124958dc0c175fe2563"


def main():
    text = LINE
    if not (1 <= len(text) <= 200):
        print(f"entry is {len(text)} characters, gate needs 1-200",
              file=sys.stderr)
        return 1
    if text.strip() == "":
        print("entry is only white space, gate needs real text",
              file=sys.stderr)
        return 1
    data = text.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"entry is {len(data)} bytes, expected {EXPECTED_BYTES}",
              file=sys.stderr)
        return 1
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print(f"entry sha256 {digest} does not match {EXPECTED_SHA256}",
              file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    print(f"wrote {len(data)} bytes to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
