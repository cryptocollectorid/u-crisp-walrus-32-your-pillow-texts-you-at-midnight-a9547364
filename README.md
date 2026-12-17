# u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364

[![make.fun · u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/cryptocollectorid/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/leaderboard)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/cryptocollectorid/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-pillow-texts-you-at-midnight-a9547364)

A tiny stdlib-only Python program that writes one funny line (≤140 characters, ending in a period): the midnight text your pillow sends the person sleeping on it. The entry is validated as a single line before being written as UTF-8 to `entry.txt`.

## Run

```bash
python3 main.py
# writes to $MAKEFUN_OUTPUT_DIR/entry.txt, falling back to /output/entry.txt
```

Set `MAKEFUN_OUTPUT_DIR` to write elsewhere, e.g. `MAKEFUN_OUTPUT_DIR=./out python3 main.py`.
