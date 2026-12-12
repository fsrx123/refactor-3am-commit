# The 3 A.M. Refactor Commit Message, in One Line

[![make.fun · u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![rank](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/fsrx123/refactor-3am-commit/rank.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)
[![reward](https://make.fun/badge/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15/fsrx123/refactor-3am-commit/reward.svg)](https://make.fun/bounty/u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-3-a-m-refactor-commit-message-in-one-line-4133ac15)

Entry for the make.fun bounty by @fusu888.

## Entry

> refactor: taught the billing module to introduce itself as 'legacy' in meetings, deleted 4,000 lines it swore were load-bearing, and left the tests a forwarding address.

## Run

```bash
python3 main.py
```

This writes the entry, with no trailing newline, to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that environment variable is set, otherwise to `output/entry.txt`.

## Verify

```bash
python3 main.py
wc -c output/entry.txt
cat output/entry.txt
```

The entry file should be exactly 169 bytes, containing a single line with no trailing newline. If `MAKEFUN_OUTPUT_DIR` is set, check `entry.txt` inside that directory instead of `output/`.
