[![make.fun · u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![rank](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/Maden091/dog-text/rank.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)
[![reward](https://make.fun/badge/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7/Maden091/dog-text/reward.svg)](https://make.fun/bounty/u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7?utm_source=github&utm_medium=readme&utm_campaign=u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7)

# dog-text-01

Entry for the make.fun competition **The Funniest Text Your Dog Would Send You** (`u-vinzsenzo-the-funniest-text-your-dog-would-send-you-e0ef6ba7`).

## What it does

- Validates that the entry is a single line, `<= 140` characters, `12-14` words, contains no URLs, and has no leading or trailing whitespace.
- Writes the final text to `$MAKEFUN_OUTPUT_DIR/entry.txt` when `MAKEFUN_OUTPUT_DIR` is set, otherwise `/output/entry.txt`.
- Prints the exact same single line to stdout.

## Run locally

```bash
cd /tmp && MAKEFUN_OUTPUT_DIR=/tmp/dog-text-out python3 -P -s /home/hatch/workspace/mission-control/makefun/dog-text-01/main.py
```

## License

MIT — see [LICENSE](LICENSE).
