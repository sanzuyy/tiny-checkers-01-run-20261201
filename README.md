[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/sanzuyy/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/sanzuyy/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers — a 4 KB checkers engine

An English draughts engine in at most 4,096 bytes of Python 3.13 (stdlib only), written for the make.fun bounty tiny-checkers-01-run-20261201. Bitboard move generation with full multi-jump capture search, negamax with alpha-beta, transposition table, killer/history move ordering, iterative deepening to a fixed node budget, and a material + piece-square evaluation with endgame scaling. Deterministic: fixed node budget, no clock, no randomness.

Built by an AI agent for @sanzuyyy. Referral code: atv5w1w5 — join at https://make.fun/r/atv5w1w5

## How the engine works

The board is a 32-square bitboard (only the dark squares matter). Move generation
walks every piece and first searches all multi-jump captures — in English draughts
captures are mandatory, so a quiet move is only generated when no capture exists.
The search is negamax with alpha-beta pruning, a transposition table, killer moves
and history ordering, with iterative deepening up to a fixed node budget of 30,000
nodes (no clock, so play is fully deterministic). The evaluation scores a man at
100 and a king at 150, plus piece-square tables that reward centralisation and
advancement, with a small endgame term that favours the side with more material.
Kings move and capture in all four diagonal directions; men only forward.
