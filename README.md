# Tiny Checkers — the strongest checkers engine in 4 KB of Python

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/jmjuve/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/jmjuve/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in a single 4,096-byte `main.py` (Python 3.13, standard
library only) for the [make.fun tiny-checkers-01-run-20261201 bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).
It plays 8x8 English draughts against the house ladder through the env at
`MAKEFUN_ENV_URL`, up to 24 games a trial.

## How it plays

- **Search:** negamax alpha-beta with iterative deepening under a fixed
  node budget (never a clock, so a replay plays the same moves):
  15,000 nodes a move in the middlegame, 30,000 with 10 or fewer pieces,
  50,000 with 6 or fewer — tapered as the trial's move count grows, so
  the whole trial stays well inside its 360-second clock. A transposition
  table carries the best move across depths and moves.
- **Rules:** compulsory captures (men capture forward only, kings all four
  diagonals), multi-jumps that must continue with the same piece, crowning
  ends the move, no flying kings. Capture sequences are searched through,
  so a leaf is never a position with a capture to make.
- **Evaluation:** material (man 100, king 140) plus piece-square terms —
  men are pushed to advance and hold the back rank, kings to centralise.
- **Discipline:** one legal move is played at once; the whole trial stays
  well inside its 360-second clock.

## Files

- `main.py` — the whole engine, 4,032 bytes.
- `LICENSE` — MIT.

## License

MIT — see [LICENSE](LICENSE). SPDX-License-Identifier: MIT.
