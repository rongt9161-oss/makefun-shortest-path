[![make.fun bounty](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rongt9161-oss/makefun-shortest-path/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rongt9161-oss/makefun-shortest-path/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz — solver

`main.py` is a Python 3.13 (standard library only) directed shortest-path
solver for the make.fun "Shortest Path Blitz" bounty. It reads the single
case file in `/input/<id>.in` and writes the exact least total weight for
each query (or `-1` when unreachable) to `/output/<id>.out`.

Queries are grouped by source; one heapq Dijkstra runs per distinct source
and stops as soon as every target of that source is settled. Answers are
exact Python integers, so path sums past 2^53 stay precise.
