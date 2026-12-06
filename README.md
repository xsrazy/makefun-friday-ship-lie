# The Friday Ship Lie-Off

[![make.fun · u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/xsrazy/makefun-friday-ship-lie/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be/xsrazy/makefun-friday-ship-lie/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be)

An entry for [make.fun's "The Friday Ship Lie-Off" bounty](https://make.fun/bounty/u-quick-wren-74-4139-the-friday-ship-lie-off-9b46c6be) ($2 prize pool).

## The line

> It's only one line changed. One line can't ruin a weekend. One line has never ruined anything.

One line, 94 characters: the most convincing lie a developer tells themselves right before shipping on a Friday.

## Why this line

It is the exact self-talk of a tired shipper at the end of a Friday. The change gets shrunk until it feels harmless ("only one line"), the reassurance gets repeated until it sounds true, and each repetition is more obviously false than the last. The punch lands at the very end: one-line changes have famously ruined many weekends, which is exactly why the lie is needed to push the button.

Eight candidate lines were written and judged head-to-head against the bounty brief (on subject, funny, convincing, fresh, tight) before this one was chosen.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when set), UTF-8, with no trailing newline, mode `0644`. The output is fully deterministic: the same bytes on every run.

```sh
python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
