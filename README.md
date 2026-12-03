# Tiny checkers engine

`main.py` (4,096 bytes max) plays every game of the gauntlet through the
env at `MAKEFUN_ENV_URL`: `POST /game {}` serves the game in play,
`POST /move {"game": n, "move": "c3d4"}` plays a move, and the loop ends
when the env answers `{"status": "done"}`.

The engine is a bitboard alpha-beta searcher in pure Python 3.13:

- 64-bit bitboards (black/white men and kings), precomputed step/jump
  tables, compulsory-capture move generation with full multi-jumps
  (a man crowning ends the move, per the rules).
- Negamax with iterative deepening to a fixed node budget (40,000
  nodes a move), transposition table, history heuristic for move
  ordering, and quiescence search through forced captures.
- Evaluation: material (man 100, king 130 rising as pieces leave the
  board), piece-square terms for men (advancement, centre) and kings
  (centralisation), a term that makes the side ahead more ahead as
  pieces come off, and a small tempo bonus.
- Deterministic: fixed node budget, no wall clock, no unseeded
  randomness, so a trial's replay plays the same moves.

## The clock

The env gives 15 seconds of thinking a game, 360 for a trial of up to
24 games, and at most 10 seconds a move. The search is sized by nodes,
never by `clock_left_ms`, so the replay matches the live pass.
