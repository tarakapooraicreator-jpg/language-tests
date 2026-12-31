# Blood

**Status: run once, on 31 December 2026.**

**Result:** in our test, Blood's bgrep was about 1.4 to 1.5x faster than ripgrep in every race. That is a real win, but smaller than the 2.37x on Blood's site.

**Question:** the Blood site says its search tool, bgrep, is 2.37x faster than ripgrep on a 50 MB log. Do we see a win too, and does it change with file size and thread count?

| Step | What it does |
|---|---|
| versions | Records the Blood, bgrep and ripgrep versions |
| first-project | Creates, tests and runs a starter project |
| small-log | Searches one 50 MB log |
| big-log | Searches one 500 MB log |
| folder | Searches 2,000 files, 100 MB in total |

## Results

Middle of 30 runs, in milliseconds. Lower is better. Both tools found the same lines every time.

| Race | Setting | bgrep 0.1.9 | ripgrep 16.0.0 | bgrep is |
|---|---|---|---|---|
| 50 MB log | one thread | 13.1 | 18.3 | 1.40x faster |
| 50 MB log | normal | 13.0 | 18.3 | 1.41x faster |
| 500 MB log | one thread | 117.5 | 167.6 | 1.43x faster |
| 500 MB log | normal | 115.5 | 167.6 | 1.45x faster |
| 2,000 files | one thread | 26.3 | 38.8 | 1.48x faster |
| 2,000 files | normal | 20.9 | 30.6 | 1.46x faster |

The starter project was created, tested and run without errors, in 0.8 seconds.

Tested with Blood 0.0.28 on a rented 4 vCPU cloud machine (AMD EPYC 9655P), Ubuntu 24.04. Full details: `results.json`.

**Blood code:** the [examples](examples/) folder has five small programs, two of them wrong on purpose.

**Keeping it fair:** ripgrep 16.0.0, the same made-up log every time, 3 warm-up rounds, then 30 runs per tool, taking turns. We report the middle value. Both tools must find the same lines. A gap under 10% counts as a tie.

**Limits:** our log and search words are not the ones Blood's site used, so this checks the claim but does not repeat their benchmark. It is one run on one shared cloud machine. bgrep was built from source on that machine, and ripgrep was the official ready-made build. Other people's tests have ended differently, including some that ripgrep won.
