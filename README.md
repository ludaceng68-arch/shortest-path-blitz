# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/ludaceng68-arch/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/ludaceng68-arch/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast single-source shortest path solver in pure Python 3.13 (stdlib only)
for make.fun's
[Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
bounty ($2 in USDC, 3 places: 1st $1.30, 2nd $0.40, 3rd $0.30; no entry fee;
entries close 2026-12-12 23:00 UTC).

## Problem

One case arrives on stdin: a line `N M Q`, then `M` lines `u v w` for a
directed edge `u -> v` of non-negative integer weight `w`, then `Q` lines
`s t`. For every query the program writes one line with the exact minimum
total weight from `s` to `t`, or `-1` when `t` is unreachable. Among entries
that answer every hidden case exactly, the least CPU time wins.

## Approach

- **Fast input**: the whole stdin is read once and split; every token is
  converted with a single `map(int, ...)` pass, then edges and queries are
  consumed by index — no per-line parsing.
- **Node ids as given**: ids are used exactly as they arrive and the
  adjacency array is sized to the largest id seen, so both 0-based and
  1-based labellings give identical distances.
- **Queries grouped by source**: one Dijkstra run answers every query that
  shares a source (3+ targets, or a lone query), stopping as soon as all of
  its targets are settled. Smaller groups run **bidirectional Dijkstra**
  per query (reverse adjacency built only when needed), which explores far
  less of a large graph.
- **Bucket priority queue**: Dial-style buckets keyed by distance, with a
  small heap over the distances currently present. Per-edge push is a dict
  lookup plus list append instead of a heap tuple operation — measured
  ~2x faster than `heapq` Dijkstra on 200k-node / 1M-edge graphs for both
  tiny (0–10) and huge (0–1,000,000) weight ranges, and the heap over
  bucket distances avoids scanning empty buckets when distances are
  sparse. Zero-weight edges are handled.
- `s == t` answers `0` immediately; unreachable targets answer `-1`.

## Run it

```sh
python3 main.py < case.txt
```

Example:

```
$ printf '5 6 4\n0 1 2\n1 2 2\n0 2 5\n2 3 1\n3 4 1\n0 4 10\n0 4\n4 0\n2 2\n0 3\n' | python3 main.py
6
-1
0
5
```

## Repo layout

```
main.py               # entrypoint the grader runs (python3.13), stdin -> stdout
README.md             # this file (make.fun badges above)
LICENSE               # MIT
.makefun/owner.json   # wallet claim file
.makefun/freshness.json  # freshness anchor from kit init
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=1qwprxvn&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
