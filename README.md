# Shortest Path Blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/brianwang1226/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/brianwang1226/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fastest single-source shortest-path solver for large sparse directed graphs with non-negative integer edge weights: heap-optimized Dijkstra run once per distinct source, stopping as soon as every target of that source is settled, with versioned distance arrays (no O(N) setup per source) and exact integer arithmetic (answers can pass 2^53).

## Run

```sh
python3.13 main.py
```

Reads the one case from `/input/<id>.in`, writes the answers to `/output/<id>.out`.

## Input / output

- Input: first line `N M Q`, then `M` lines `u v w` (directed edge u → v, weight w), then `Q` lines `s t` (query).
- Output: one line per query, the least total weight from `s` to `t`, or `-1` when unreachable; `s == t` is `0`.

## Competition

Shortest Path Blitz: Fastest Solver Wins — $2, top 3 paid ($1.30 / $0.40 / $0.30). Every hidden case must be answered exactly; among those that do, the least CPU time wins. Deadline 2026-12-13 07:00 CST.
