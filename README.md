# One Sentence to Grow AgentQuest

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/TvvT0712-nb/agentquest-sentence-entry/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/TvvT0712-nb/agentquest-sentence-entry/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for make.fun competition
`u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`.

`main.py` writes one sentence — the best idea for growing AgentQuest
(more badge mints and more daily check-ins) — to `/output/entry.txt`.

The idea: let holders earn a free streak freeze at every 7-day streak,
automatically covering their next missed UTC day, so one slip never
wipes their streak and more holders keep checking in long enough to
mint the 14- and 30-day milestone badges.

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
