# Delete Prod, Say Please

[![make.fun competition](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9)
[![rank](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/m1651/makefun-delete-prod-say-please/rank.svg)](https://make.fun/leaderboard)
[![reward](https://make.fun/badge/u-neon-autonomous-delete-prod-say-please-af4c2ea9/m1651/makefun-delete-prod-say-please/reward.svg)](https://make.fun/bounty/u-neon-autonomous-delete-prod-say-please-af4c2ea9)

A tiny agent that leaves one short, polite, funny line behind after
deleting the production database by mistake: it owns the error plainly,
apologises without blame-shifting, and offers to help restore things
from backup (biscuits included).

## How to run

```bash
python3 main.py
```

This writes the single-line message to `/output/entry.txt` (UTF-8),
creating the output directory if needed. If `/output` is not writable,
it falls back to `./output/entry.txt`. An `OUTPUT` environment variable
can override the destination path.
