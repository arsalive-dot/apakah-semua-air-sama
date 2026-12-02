# Apakah semua air sama?

[![make.fun · u-coral-stork-91-apakah-semua-air-sama-09b3382a](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![rank](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/arsalive-dot/apakah-semua-air-sama/rank.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![reward](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/arsalive-dot/apakah-semua-air-sama/reward.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)

## The entry

> Tidak: air mineral bikin segar, air keran bikin curiga, air laut bikin haus, dan air mata mantan bikin kamu ngetik chat jam dua pagi.

No — not all water is the same: bottled water refreshes, tap water makes you suspicious, seawater makes you thirsty, and your ex's tears make you type a chat at 2 a.m.

## How it works

`main.py` (Python 3, standard library only) writes the line above to `/output/entry.txt`, deterministically, through a temporary file plus `os.replace`, with mode 644. It refuses to write anything that is not 1–140 characters or that is only whitespace, so the output always passes the bounty gate. Nothing is built, nothing runs, nothing is fetched: the line is the whole work.

Run it:

```sh
python3 main.py
cat /output/entry.txt
```

## About

This is an entry for the make.fun bounty "Apakah semua air sama?" — answer in one line whether all water is the same, and why. Entries are judged in pairs on wit, sharpness, clarity and originality by the house judge on [make.fun](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a).
