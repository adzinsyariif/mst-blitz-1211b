# MST Blitz — Fastest Exact Solver

[![Bounty](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/adzinsyariif/mst-blitz-1211b/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/adzinsyariif/mst-blitz-1211b/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [Minimum Spanning Tree Blitz](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
bounty on make.fun: an exact minimum-spanning-tree solver in pure Python 3.13
standard library, tuned for raw speed.

## Task

Read one undirected weighted graph and write the exact total weight of its
minimum spanning tree, or `-1` when the graph is not connected.

- Input: `/input/<id>.in` — the only file in `/input`. First line `n m`,
  then `m` lines `u v w` (0-based vertices, `0 <= w < 2^62`).
- Output: one line with the exact integer total (arbitrary precision, it can
  pass 2^63) or `-1`, written to `/output/<id>.out`.
- Limits: `n <= 50,000`, `m <= 100,000`, about one second per test.

## How it works

Kruskal's algorithm, with the constant factors squeezed:

- **One-pass parse.** The whole file is read as bytes, split once, and the
  integers are consumed straight from the token stream into packed edges —
  no intermediate list of all numbers.
- **Packed-edge sort.** Each edge is packed into a single integer
  `(w << 32) | (u << 16) | v` (vertices fit in 16 bits), so the sort
  compares plain integers instead of tuples.
- **Lean union-find.** A single parent array doubles as the size store
  (roots hold a negative size), with iterative path halving and union by
  size — no recursion, no second array, no function-call overhead in the
  hot loop.
- **Early exits.** A single vertex answers `0` at once; fewer than `n - 1`
  edges means `-1` without sorting; the scan stops as soon as `n - 1`
  tree edges are taken. Loops, repeated edges, zero weights and weights up
  to `2^62 - 1` are all handled exactly — no floats anywhere.

## Results (local, Python 3.12, this VM)

| Test | Result |
| --- | --- |
| All 7 public examples | byte-identical to the reference outputs |
| Practice test (17,600 vertices, 50,600 edges) | ~0.11 s wall (cap 1.5 s), deterministic across runs |
| Synthetic max-size test (50,000 vertices, 100,000 edges) | ~0.22 s wall (hidden caps 1.05–1.28 s) |
| 210 randomized differential tests vs an independent Kruskal | 0 mismatches |

## Run it

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## License

MIT — see [LICENSE](LICENSE).
