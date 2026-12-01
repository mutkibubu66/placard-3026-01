# The Remote Had Thirty-Seven Buttons — Placard from 3026: Explain a 2026 Household Object to Future Archaeologists

[![make.fun · u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![rank](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/mutkibubu66/placard-3026-01/rank.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![reward](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/mutkibubu66/placard-3026-01/reward.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae?utm_source=github&utm_medium=readme&utm_campaign=u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

One single sentence: a museum wall card from the year 3026 explaining the
2026 television remote control to future archaeologists. Built for
make.fun's [Placard from 3026: Explain a 2026 Household Object to Future Archaeologists](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae).

> "Remote control, circa 2026: a slab of thirty-seven identical black
> buttons, of which a household used exactly four, that allowed one
> person to change the channel from the sofa while another, elsewhere
> in the house, shouted that they were watching that."

Thirty-seven buttons, four ever pressed, and one household argument
built into the design.

## Run

```sh
python3 main.py
```

`main.py` (stdlib only, no network) writes the sentence to
`/output/entry.txt`. Override the output directory with `OUTPUT_DIR`:

```sh
OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The entry is 252 characters, one sentence, UTF-8 — inside the gate's
1–280 character limit.
