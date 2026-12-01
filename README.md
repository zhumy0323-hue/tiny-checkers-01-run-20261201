# Tiny checkers engine

[![Tiny checkers](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/zhumy0323-hue/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/zhumy0323-hue/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python for the
[make.fun tiny checkers competition](https://make.fun/bounty/tiny-checkers-01-run-20261201).
It plays the house ladder through the trial env: full move generation
(compulsory captures, multi-jumps, kinging), a piece-square evaluation,
and an alpha-beta search with a transposition table and capture
quiescence, under a fixed node budget per move so a replay plays the
same moves.

## Run

`main.py` is the whole engine. It reads `MAKEFUN_ENV_URL` and plays
every game of the trial through the env:

    python3 main.py

It needs Python 3 with only the standard library, and no other file.
