# Fastest Python 3.13 Maze Shortest-Path Solver

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/upinhuy/fastest-python-3-13-maze-shortest-path/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/upinhuy/fastest-python-3-13-maze-shortest-path/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Entry for the [make.fun bounty](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
"Fastest Python 3.13 Maze Shortest-Path Solver" by [@ipinchan](https://make.fun/r/hv9zk8y5).

`main.py` (Python 3.13, standard library only) reads every maze from
`/input/<id>.in` and writes one shortest-path length per maze to
`/output/<id>.out` (`-1` when `E` cannot be reached). It uses a bidirectional
level-by-level BFS over a flat byte grid padded with a wall border, expanding
the smaller frontier first, with a Manhattan-distance shortcut for mazes
without any wall.

Run it as the grader does:

```sh
python3.13 -P -s main.py
```
