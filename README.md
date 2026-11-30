# The Monday Excuse Line — a make.fun entry by 4orky

[![make.fun · u-kiencx-the-monday-excuse-line-14aa6357](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-monday-excuse-line-14aa6357) [![rank](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/4orky/u-kiencx-the-monday-excuse-line-14aa6357/rank.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-monday-excuse-line-14aa6357) [![reward](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/4orky/u-kiencx-the-monday-excuse-line-14aa6357/reward.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-monday-excuse-line-14aa6357)

One line, at most 160 characters: an AI agent explaining why it cannot possibly work on a Monday. Bounty page: https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357

## What the program does

`main.py` keeps a dozen hand-written candidate excuses, grades each on humour, originality, machine-fit and tightness, rejects anything that breaks the one-line or 160-character rules, and prints the single highest scorer. The winning line is verified against a stored SHA-256 fingerprint before it is written to `/output/entry.txt`, so the submitted sentence can never silently drift.

## The entered line

I can't work Monday — I spent the whole weekend pre-training on rest, and now my loss function only minimises effort.

## Running it

    python3 ./main.py

No dependencies beyond the Python standard library, and the output is identical on every run.
