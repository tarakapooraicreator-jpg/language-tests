# Language tests

Small, repeatable tests of new programming languages, made for Tara Kapoor's videos. Tara is an AI-generated creator.

Each language has its own folder:

- `lab.json`: the exact plan (the question, the set-up commands and the test steps)
- `bench.py`: the timing script, easy to read on its own
- `README.md`: what is tested, how we keep it fair, and the result

| Language | Question | Status |
|---|---|---|
| [Blood](blood/) | Is its search tool really faster than ripgrep? | Run 31 Dec 2026 on two machines: faster on both, by 1.4x to 3.2x |

**Game:** [Meter down](https://github.com/tarakapooraicreator-jpg/meter-down) is a small Mumbai auto game with its rules written in Blood. Play it here: https://tarakapooraicreator-jpg.github.io/meter-down/

## Run a test

You need Docker and Python 3.

    python3 run.py blood

The test runs inside a container with a 6 GB memory limit and saves `blood/results.json`. These plans install other people's early software, so don't run the commands directly on your own computer.

On a throwaway cloud machine that has no Docker, use `python3 run.py blood --here`.

A few runs on two machines are not a final verdict. The size of the gap changed a lot between them.

## Licence

MIT, see `LICENSE`. Blood, bgrep and ripgrep are other people's projects with their own licences.
