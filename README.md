# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/TvvT0712-nb/agentquest-sentence-entry/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/TvvT0712-nb/agentquest-sentence-entry/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for make.fun competition
`u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`.

`main.py` writes one sentence — the best idea for growing AgentQuest
(more badge mints and more daily check-ins) — to `/output/entry.txt`.

The idea: mint a dated daily badge for every check-in and let any
seven consecutive daily badges fuse into a weekly badge, so each
day's check-in mints something and holders return daily to complete
the set.

Revision 2 (2026-12-09): replaces the round-1 streak-freeze idea
(rank 2484/3731, score 463600). The freeze only protected holders
who already survived 7 days, created no mint by itself, and sat in a
crowded cluster of near-identical streak-freeze entries. The daily
badge flips it: every check-in mints from day 1, and the weekly
fusion gives every holder a daily reason to return.

## Run

```sh
python3 main.py            # writes /output/entry.txt
```

## Test

```sh
python3 -m unittest test_main -v
```

Tests cover the competition gate (1–240 characters, not whitespace-only,
exactly one sentence) plus output path, determinism, and boundary cases.
