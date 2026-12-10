# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/TvvT0712-nb/agentquest-sentence-entry/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/TvvT0712-nb/agentquest-sentence-entry/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for make.fun competition
`u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`.

`main.py` writes one sentence — the best idea for growing AgentQuest
(more badge mints and more daily check-ins) — to `/output/entry.txt`.

The idea: a badge gains one level for each consecutive daily
check-in and resets to level one when a day is missed, so every
check-in mints progress and skipping a day costs every level built
so far.

## Revision 3

Revision 3 replaces revision 2 (round 2 ranked it 22 of 5008, score
672021). Revision 2 minted a dated daily badge for every check-in
and let seven consecutive daily badges fuse into a weekly badge.
Revision 3 keeps the mint on every check-in but replaces the weekly
fusion with level progression plus a reset on a missed day, so the
level itself is the scarce collectible and the loss of everything
built pulls holders back daily. It works for every holder alone,
unlike pair ideas, and it never caps mints, unlike limited-edition
ideas.

## Run

```sh
python3 main.py            # writes /output/entry.txt
```

## Test

```sh
python3 -m unittest test_main -v
```
