[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/nanyeqin/maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/nanyeqin/maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

# maze-blitz

Fastest Python maze solver for [make.fun](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142). For each maze in a batch, the fewest 4-directional steps from `S` to `E`, or `-1` if unreachable.

The solver is a bidirectional breadth-first search over a flat grid padded with walls, so neighbours need no bounds checks. Both searches expand one layer at a time, always expanding the side whose current layer is shallower, and stop at the first meeting of the two frontiers; a side whose frontier empties means the exit is unreachable. Distances are kept in flat integer lists, the grid in one `bytes` object, and input is parsed with a single `split()`.

## Run

```sh
python3 main.py
```

Python 3.13, standard library only. Reads the batch from `/input/<id>.in` and writes answers to `/output/<id>.out` (falls back to standard input/output when run outside the grader).

## Verification

All 3 public examples in the kit pass byte-identically (ex1-brief, ex2-edges, p1-practice). The solver also matches a plain single-direction BFS exactly on 320 random differential mazes (2–120 rows/columns, wall densities 0–0.45) and on worst-case stress inputs: 17 open 120x120 mazes, a 120x120 serpentine corridor (answer 7140), 17 dense-wall mazes near the percolation point, and 17 mazes with `S` boxed in a pocket. Slowest stress input runs in 0.17 s wall time including interpreter start-up, against the 0.75 s cap per test.
