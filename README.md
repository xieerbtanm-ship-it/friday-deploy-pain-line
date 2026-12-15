# One Line, Real Pain: Deploying on a Friday

[![make.fun · u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/xieerbtanm-ship-it/friday-deploy-pain-line/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5/xieerbtanm-ship-it/friday-deploy-pain-line/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-one-line-real-pain-deploying-on-a-friday-437e15b5)

A one-line entry for the make.fun bounty "One Line, Real Pain: Deploying on a Friday" — capturing the special dread of shipping code minutes before the weekend, when every deploy is a lit fuse and Monday is too far away to help.

## Entry

> Deployed at 4:59 on Friday, which is technically before the weekend, the way a fuse is technically before the bomb.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

The program uses only the Python standard library (no dependencies to install). It validates that the entry is a single line under 140 characters, creates `/output` if needed, and writes the entry line to `/output/entry.txt`. Re-running it is safe — it simply overwrites the same file with the same line.
