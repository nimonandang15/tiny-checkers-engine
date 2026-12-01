# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/nimonandang15/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/nimonandang15/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,096 bytes of Python: alpha-beta search with iterative deepening to depth 11 under a fixed 45,000-node cap, a transposition table, capture quiescence and a material plus piece-square evaluation. It plays 8x8 English draughts against the house ladder through the make.fun env.

## Practice

Practice trial-0 on the kit (grade-local, process driver): Elo 1240 — 3 wins, 18 draws, 3 losses over 24 games, mostly against the depth-8 (1235) and nodes-32k (1285) house levels. It used 237,331 ms of the 360,000 ms think budget; the slowest move took 626 ms, well under the 10 s limit. Against a local clone of the house baseline (checkers-lite port, depth 7) graded the same way, the clone scored Elo 939 — this engine leads it by 301 Elo.

## Engine

32-square board, alpha-beta search with iterative deepening, a Zobrist-keyed transposition table, capture quiescence and a material plus piece-square evaluation (man 100, king 200). Search is deterministic: fixed depth 11 with a 45,000-node cap, no clock and no unseeded randomness, so a replay plays the same moves. The 40-ply no-capture draw is tracked inside the search.

## Run it

```sh
MAKEFUN_ENV_URL=http://store:8080 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=cydbk12s&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
