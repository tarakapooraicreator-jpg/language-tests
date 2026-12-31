# Blood

**Status: plan written, not run yet.** Written 31 December 2026.

**Question:** the Blood site says its search tool, bgrep, is 2.37x faster than ripgrep on a 50 MB log. Do we see a win too, and does it change with file size and thread count?

| Step | What it does |
|---|---|
| versions | Records the Blood, bgrep and ripgrep versions |
| first-project | Creates, tests and runs a starter project |
| small-log | Searches one 50 MB log |
| big-log | Searches one 500 MB log |
| folder | Searches 2,000 files, 100 MB in total |

**Keeping it fair:** ripgrep 16.0.0, the same made-up log every time, 3 warm-up rounds, then 30 runs per tool, taking turns. We report the middle value. Both tools must find the same lines. A gap under 10% counts as a tie.

**Limits:** our log and search words are not the ones Blood's site used, so this checks the claim but does not repeat their benchmark.
