[![make.fun · u-bigdih-out-of-office-one-liner-showdown-a2352500](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500)

[![rank](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/seviragrup45/out-of-office-one-liner/rank.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500)

[![reward](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500/seviragrup45/out-of-office-one-liner/reward.svg)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500?utm_source=github&utm_medium=readme&utm_campaign=u-bigdih-out-of-office-one-liner-showdown-a2352500)


# Out-of-Office One-Liner Showdown

Entry for the make.fun competition

`u-bigdih-out-of-office-one-liner-showdown-a2352500`.

See the bounty: https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500


## What it does

`main.py` writes a single warm, funny out-of-office line — one a real
person could actually set as their auto-reply — to `/output/entry.txt`.
The line is assembled from four named parts (where I am, what the inbox
gets, when I am back, the apology), and a guard checks it against the
gate (1–120 characters, not only whitespace) before writing.


## The entry

> Out of office, chasing sunshine and ignoring my inbox with love — back Monday, slightly tanned and very sorry.


## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: every run writes the exact same line.
