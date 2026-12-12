# Minimum Spanning Tree Blitz — Fast Solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) [![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/adsikramlink/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) [![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/adsikramlink/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun bounty "Minimum Spanning Tree Blitz: Fastest Solver Wins".

`main.py` (Python 3.13, standard library only) reads the graph from
`/input/<id>.in` and writes the MST total weight (or `-1` when disconnected)
to `/output/<id>.out`.

Approach: C-speed parsing with `map(int, data.split())`, strided slices to
build `(weight, u, v)` tuples, one Timsort, then Kruskal with iterative
path-halving union-find (union by size) and early exit once the tree is
complete. Exact integer arithmetic throughout, so weights up to 2^62-1 and
totals past 2^63 are handled precisely.

Verified against all public examples (including the practice test), 500
random small graphs vs brute force, and benchmarked on max-size synthetic
graphs.
