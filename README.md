# Shortest Path Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/WuYuanJie-211/shortest-path-blitz-20261211/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/WuYuanJie-211/shortest-path-blitz-20261211/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact shortest-path solver in Python 3, standard library only.

Input: `N M Q`, then M directed edges `u v w` (non-negative integer weights),
then Q queries `s t`. Output: one exact minimum distance per query, or `-1`
when unreachable.

Run: `python3 main.py < input.txt`

Design: fast buffered integer parsing into a compact array, CSR adjacency
(counting sort by source), then Dijkstra with a binary heap. Queries are
grouped by source with early stop once every target of that source is
settled; when there are few targets per source, each distinct query instead
runs bidirectional Dijkstra over forward + reverse CSR, which is far faster
on large sparse graphs. Duplicate queries are answered from cache. Both
0-based and 1-based node ids are accepted. Zero-weight edges, parallel
edges, self-loops and unreachable targets (`-1`) are handled exactly.
