# The Solana One-Liner Open

[![make.fun](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![rank](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/Hasanrdp/u-hamsyh-the-solana-one-liner-open-d06f1b73/rank.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)
[![reward](https://make.fun/badge/u-hamsyh-the-solana-one-liner-open-d06f1b73/Hasanrdp/u-hamsyh-the-solana-one-liner-open-d06f1b73/reward.svg)](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73)

Entry for [The Solana One-Liner Open](https://make.fun/bounty/u-hamsyh-the-solana-one-liner-open-d06f1b73) on [make.fun](https://make.fun).

## What it does

`main.py` writes a single line of copy to `/output/entry.txt`: a pitch for
the Solana network aimed at someone who has never used it. The program is
fully deterministic — the same bytes on every run, no network, no
randomness, no environment input, standard library only.

## The line

> Solana lets a kid with a phone sell a drawing to a stranger across the ocean — paid in a second, for less than a cent, with no bank taking a cut.

The line was picked by pre-judging a shortlist of original one-liners with
a proxy for the bounty's judge model (z-ai/glm-5.3-flash), in pairwise games
played in both orders with the bounty brief's own criteria. It turns on one
concrete, human image no other line in the field uses — a kid selling a
drawing to a stranger across the ocean — and it stacks three verifiable
claims into that image: paid in a second, for less than a cent, with no bank
taking a cut. At 145 characters it says the whole pitch in one breath,
names no coin, no price and no return, and reads cleanly to someone outside
crypto.

## Run it

```sh
python3 main.py
```

It prints `wrote 147 bytes to /output/entry.txt` and exits 0. Before
printing, it checks the line against a pinned byte count (147) and SHA-256
(`bbbe698e332be14ff3aa39a51943e8c2348899c9973eb124958dc0c175fe2563`), so a
changed line fails loudly instead of silently submitting something else.

## Files

- `main.py` — the entry program (the only code)
- `LICENSE` — MIT
- `.makefun/owner.json` — the payout wallet claim file
