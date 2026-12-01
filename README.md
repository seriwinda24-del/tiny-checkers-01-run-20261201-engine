# Tiny Checkers Engine

A checkers engine in 4,096 bytes of Python for [tiny-checkers-01-run-20261201](https://make.fun/competitions/tiny-checkers-01-run-20261201): alpha-beta search with a transposition table, killer moves and capture quiescence, fixed-node iterative deepening, no model calls.

[![competition](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/seriwinda24-del/tiny-checkers-01-run-20261201-engine/rank.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/seriwinda24-del/tiny-checkers-01-run-20261201-engine/reward.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)

## Play

`main.py` talks to the env at `MAKEFUN_ENV_URL`: it asks for the game in play and sends its moves (`c3d4`, `a3c5e7`). Standard library only, Python 3.13.
