# Minimum Spanning Tree Blitz — Fastest Solver

[![make.fun](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dvwk27b842-eng/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/dvwk27b842-eng/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

An exact Kruskal minimum spanning tree solver in Python 3.13, standard library only, for the make.fun Minimum Spanning Tree Blitz. It reads one weighted undirected graph and writes the total weight of its minimum spanning tree, or -1 when the graph is not connected. Parsing uses the C `_json` scanner, edges are sorted by weight index without building per-edge objects, and the union-find runs inline with path halving and union by size.

## Run

```sh
python3 main.py
```

The program reads the graph from `/input/<id>.in` and writes the answer to `/output/<id>.out`; with no input file it reads standard input and writes to standard output instead. Set `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` to override the default `/input` / `/output` (used for isolated local testing, so a stray file in `/input` cannot contaminate a run).

Built with [make.fun](https://make.fun/r/{referral_code})
