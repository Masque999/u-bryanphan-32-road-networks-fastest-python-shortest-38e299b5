[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Masque999/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/Masque999/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

# 32 Road Networks: Fastest Python Shortest Paths

A fast multi-source Dijkstra in pure Python 3.13 (standard library only).

For each map it reads the directed roads and dispatch hubs from the single
`.in` file in `MAKEFUN_INPUT_DIR` (default `/input`), computes every node's
shortest distance from the nearest hub, and writes one line per map —
reachable-node count and distance sum — to the matching `.out` file in
`MAKEFUN_OUTPUT_DIR` (default `/output`), then reads the file back to verify
it byte for byte.

Speed choices:

- The whole input is split and converted to integers in one list
  comprehension.
- Roads are stored as packed integers (`target << 20 | length`) in
  per-node adjacency lists, built with strided `zip` slices.
- Dense maps (many parallel roads between few nodes) keep only the
  shortest road per ordered pair, so the search relaxes far fewer edges.
- Heap entries pack distance and node into one integer
  (`distance << 13 | node`) and use the C `_heapq` functions directly,
  avoiding the `heapq` module's compile cost; stale entries are skipped
  by comparing against the settled distance array.
- Self-loops are dropped (they can never shorten a path), and the search
  stops as soon as every node is settled.

## Run it

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```
