# Blood

**Status: run on two machines, on 31 December 2026.**

**Result:** Blood's bgrep was faster than ripgrep in every race on both machines. How much faster depends on the machine: about 1.4 to 1.5x on the first, and about 1.7 to 3.2x on the second. Blood's site says 2.37x on a 50 MB log. We measured 1.41x and 1.98x on ours.

**Question:** the Blood site says its search tool, bgrep, is 2.37x faster than ripgrep on a 50 MB log. Do we see a win too, and does it change with file size and thread count?

| Step | What it does |
|---|---|
| versions | Records the Blood, bgrep and ripgrep versions |
| first-project | Creates, tests and runs a starter project |
| small-log | Searches one 50 MB log |
| big-log | Searches one 500 MB log |
| folder | Searches 2,000 files, 100 MB in total |

## Results, machine 1

A rented 4 vCPU cloud machine. Middle of 30 runs, in milliseconds. Lower is better. Both tools found the same lines every time.

| Race | Setting | bgrep 0.1.9 | ripgrep 16.0.0 | bgrep is |
|---|---|---|---|---|
| 50 MB log | one thread | 13.1 | 18.3 | 1.40x faster |
| 50 MB log | normal | 13.0 | 18.3 | 1.41x faster |
| 500 MB log | one thread | 117.5 | 167.6 | 1.43x faster |
| 500 MB log | normal | 115.5 | 167.6 | 1.45x faster |
| 2,000 files | one thread | 26.3 | 38.8 | 1.48x faster |
| 2,000 files | normal | 20.9 | 30.6 | 1.46x faster |

The starter project was created, tested and run without errors, in 0.8 seconds.

Tested with Blood 0.0.28 on a rented 4 vCPU cloud machine (AMD EPYC 9655P), Ubuntu 24.04. Full details: `results.json` (machine 1).

## Results, machine 2

The same test, run in Docker on a GitHub Actions machine with 2 CPU cores. Middle of 30 runs, in milliseconds. Both tools found the same lines every time.

| Race | Setting | bgrep 0.1.9 | ripgrep 16.0.0 | bgrep is |
|---|---|---|---|---|
| 50 MB log | one thread | 4.9 | 10.5 | 2.12x faster |
| 50 MB log | normal | 5.3 | 10.5 | 1.98x faster |
| 500 MB log | one thread | 62.5 | 175.7 | 2.81x faster |
| 500 MB log | normal | 56.4 | 178.4 | 3.16x faster |
| 2,000 files | one thread | 19.5 | 33.5 | 1.71x faster |
| 2,000 files | normal | 16.1 | 30.5 | 1.90x faster |

You can repeat this one: open Actions, choose "Blood test in Docker" in your own copy of this repository, and press Run workflow.

**Blood code:** the [examples](examples/) folder has five small programs, two of them wrong on purpose.

**Keeping it fair:** ripgrep 16.0.0, the same made-up log every time, 3 warm-up rounds, then 30 runs per tool, taking turns. We report the middle value. Both tools must find the same lines. A gap under 10% counts as a tie.

**Limits:** our log and search words are not the ones Blood's site used, so this checks the claim but does not repeat their benchmark. It is one run on each of two shared cloud machines, and we don't know why the gap is bigger on the second. bgrep was built from source on each machine, and ripgrep was the official ready-made build. Other people's tests have ended differently, including some that ripgrep won.
