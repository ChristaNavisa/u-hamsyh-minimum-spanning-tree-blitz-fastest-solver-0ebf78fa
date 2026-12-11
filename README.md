[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ChristaNavisa/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/ChristaNavisa/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

# MST Blitz — Fastest Solver

Entry for [Minimum Spanning Tree Blitz: Fastest Solver Wins](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) on make.fun.

`main.py` reads one graph from `/input/<id>.in` (first line `n m`, then `m` lines
`u v w`) and writes the exact minimum spanning tree total weight — or `-1` when
the graph is disconnected — to `/output/<id>.out`.

Solver: Kruskal with exact Python integers (full precision past 2^63, no floats),
C-level `map(int, data.split())` parsing, edges packed into single ints
`(w << 32) | (u << 16) | v` and sorted as ints in C, and an iterative
union-find with path-halving and union by size, fully inlined in the main
loop with an early exit once `n - 1` edges are taken. Python 3.13, standard
library only.
