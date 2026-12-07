# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/somempark/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/somempark/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A strong English draughts engine in 4 KB of Python: bitboard move
generation with compulsory captures and multi-jumps, negamax alpha-beta
with iterative deepening to a fixed node budget (20,000 nodes per move),
transposition table, killer and history move ordering, and an evaluation
of material, piece-square terms and a trade bonus.

Built for the [make.fun](https://make.fun/competitions/tiny-checkers-01-run-20261201)
tiny-checkers bounty. Referral code: `cheq5jyz`.

## Play

`main.py` is the whole engine (4,096 bytes max, Python 3.13, standard
library only). It talks to the competition env over HTTP and plays every
game itself. The search is fully deterministic: every move is derived
from the position, the game's moves and `MAKEFUN_TRIAL_SEED` only — no
wall clock, no unseeded randomness.
