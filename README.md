# Save the Burnt Rice: A Three-Step Kitchen Rescue

[![make.fun · u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![rank](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/zamrdzhu/burnt-rice-1217/rank.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)
[![reward](https://make.fun/badge/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/zamrdzhu/burnt-rice-1217/reward.svg)](https://make.fun/bounty/u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-save-the-burnt-rice-a-three-step-kitchen-425b32ea)

A tiny deterministic Python program (standard library only, no network)
that writes exactly three short steps to rescue the edible top layer of a
scorched pot of rice to `/output/entry.txt`, within the 280-character gate.

The entry:

> 1. Off the heat, lid on, rest 5 minutes. No stirring, or the scorch climbs.
> 2. Spoon only the pale top into a warm bowl, stopping above the brown crust. Never scrape.
> 3. Cover with a damp towel 5 minutes; steam lifts the burnt smell, grains stay fluffy.

The logic: stop the cooking before the scorch spreads, lift only clean
rice without disturbing the crust, then let gentle steam carry the burnt
smell away while the grains stay separate.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

The program asserts the three-step shape, the step numbering, and the
character limit before writing, and produces byte-identical output on
every run. License: MIT (see `LICENSE`).
