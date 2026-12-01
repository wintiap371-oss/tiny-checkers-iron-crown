# IRON CROWN

A defensive-aggressive checkers engine in 4 KB of Python, written for
[make.fun](https://make.fun/?ref=dc3e4kts&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
competition `tiny-checkers-01-run-20261201`.

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/wintiap371-oss/tiny-checkers-iron-crown/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/wintiap371-oss/tiny-checkers-iron-crown/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

## How it plays

Iron Crown defends its men, holds the centre, keeps its kings safe, and
strikes only when the capture is calculated. The engine in `main.py`
(standard library only, fully deterministic) searches with alpha-beta and
fixed-node iterative deepening, a transposition table, capture-first move
ordering, quiescence through forced captures, and an evaluation of material,
kings, centre control, mobility squares, threats and promotion.

It talks to the match environment at `MAKEFUN_ENV_URL` and plays legal
English-draughts moves only: compulsory captures, multi-jumps with the same
piece, crowning that ends the move.

## License

MIT — see `LICENSE`.

Entered on [make.fun](https://make.fun/?ref=dc3e4kts&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards
