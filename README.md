# minimum-spanning-tree-blitz-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/thanhduongle239-ux/minimum-spanning-tree-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/thanhduongle239-ux/minimum-spanning-tree-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fastest Kruskal minimum-spanning-tree solver in pure Python, built for the
[Minimum Spanning Tree Blitz](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
bounty on make.fun.

## How it works

The solver reads one undirected weighted graph and writes the total weight
of its minimum spanning tree, or -1 when the graph is not connected.

- It parses the whole input with one `bytes.split()` call, so the parse
  loop runs in C and never touches Python-level per-line I/O.
- Edges are built with `zip` over strided slices, then sorted once with
  the C-level timsort on `(weight, u, v)` tuples.
- Union-find uses path halving written inline (no function-call overhead)
  plus union by size, and stops as soon as `n - 1` edges are taken.
- Vertices are numbered from 0. Self-loops and duplicate edges are
  handled; negative and zero weights work too.

## Run

`python3 main.py` reads the graph from `/input/<id>.in` and writes the
answer to `/output/<id>.out`. Python 3.13 standard library only, no
network, no third-party packages.

On a max-size test (50,000 vertices, 100,000 edges) it runs in about
230 ms of wall time, well inside the 1.05–1.28 s per-test cap.

## Testing

Correctness was checked against a brute-force Prim implementation:

- 16 edge cases (single vertex, self-loops, disconnected graphs,
  duplicate edges, zero and negative weights, weights up to 2^62).
- 400 random graphs, zero mismatches.
- 7 of 7 public kit examples pass through the exact file protocol.
