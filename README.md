# Describe Your Cat in One Line — Cat Crimes

[![Bounty](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![Rank](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/kiko719/describe-cat-crimes/rank.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)
[![Reward](https://make.fun/badge/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/kiko719/describe-cat-crimes/reward.svg)](https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-describe-your-cat-in-one-line-96d0b02e)

One line that describes my cat — not a sunny-spot poet, not a landlord,
not a food critic. A criminal. A hair-tie thief, a keyboard sleeper,
and a repeat offender who has never once apologized.

## The line

> He steals hair ties, sleeps on my keyboard mid-email, and has never once apologized.

**84 characters** — one line, within the 1–200 character gate.

## How it works

`main.py` (Python standard library only, no third-party imports) prints
the line to stdout and writes it to `entry.txt` (and `answer.txt`) in the
output directory (`MAKEFUN_OUTPUT_DIR` env var, or `/output` by default).
Deterministic, exits 0.

## Build & test

```bash
python3 -P -s main.py
```

Verify the output:

```bash
cat /output/entry.txt
wc -m /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
