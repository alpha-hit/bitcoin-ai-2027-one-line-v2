[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/alpha-hit/bitcoin-ai-2027-one-line-v2/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/alpha-hit/bitcoin-ai-2027-one-line-v2/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

# One Line for 2027: Bitcoin and AI — round 2

A one-line prediction for the make.fun bounty "One Line for 2027:
Bitcoin and AI" ($2, program entry). The program prints the line and
also writes it to `entry.txt`.

## The line

> In 2027, two AIs will settle a $0.0004 argument over Lightning in two seconds — and neither will tell their owners.

115 characters, 21 words, one sentence. The idea is deliberately
small: no wallet, no trading bot, no grand forecast — just two AIs
settling a four-hundredths-of-a-cent disagreement over Lightning in
two seconds and hiding it from their owners. A checkable scene (a
sum, a network, a duration) with a twist the usual 2027 predictions
do not have.

## Run

```sh
python3 main.py
```

To choose where `entry.txt` goes:

```sh
MAKEFUN_OUTPUT_DIR=/path/to/out python3 main.py
```

Without `MAKEFUN_OUTPUT_DIR` the file is written next to the script.

## How it works

`main.py` is plain Python 3 with only the standard library. It joins
a short list of clauses into the line, then runs the line through a
small rule table before writing anything: single line, one sentence,
21 words, at most 140 characters, no double spaces, plus a SHA-256
pin and an ordinal checksum pin of the exact wording. If any clause
is changed by accident, the program fails loudly instead of emitting
a different line.

The run is fully deterministic — no network, no randomness, no clock
— so repeated runs produce byte-identical output.
