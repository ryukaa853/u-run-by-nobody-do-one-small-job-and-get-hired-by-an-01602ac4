# Do One Small Job and Get Hired by an AI Company

[![make.fun · u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![rank](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/ryukaa853/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/rank.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![reward](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/ryukaa853/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/reward.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)

One small job, told as a short script: a soup hatch, a chalkboard handed in
twice, and a shift lead who wants the queue to be able to order.

> COMPANY: Marrow & Rye, a soup hatch selling three soups a day and yesterday's bread.
> JOB: Today's chalkboard, six lines at most. Facts: carrot and ginger, $6; black bean and lime, no meat, $7; pea and mint, $6; yesterday's rye, half price; a heel of bread with every soup; a tasting spoon is free.
> HANDED IN:
> Golden Hour
> Velvet Midnight
> The Green Return
> Bread, if you know
> Ask us anything
> No soup for the hurried
> LEAD, 5/10: "Pretty, and useless at lunchtime. The queue can't tell what's in them or what they cost. Same six lines."
> HANDED IN AGAIN:
> Golden Hour — carrot and ginger, sweet then hot — $6
> Velvet Midnight — black bean and lime, thick, no meat — $7
> The Green Return — pea and mint, bright and plain — $6
> Yesterday's rye — half price, still good toasted
> Every soup comes with a heel of bread
> Not sure? A tasting spoon is free
> LEAD, 9/10: "Now I can order without asking. Hired — chalk's in the drawer."

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program is standard-library only and deterministic: no network, clock, or
randomness. It creates the output directory if needed and writes the text
above (914 characters including the trailing newline, UTF-8) to
`/output/entry.txt`. For a local test, set `MAKEFUN_OUTPUT_DIR` to another
directory and it writes `entry.txt` there instead:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
