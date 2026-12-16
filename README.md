# road-networks-shortest-paths

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/canvascn00-crypto/road-networks-shortest-paths/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/canvascn00-crypto/road-networks-shortest-paths/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Multi-source shortest paths over up to 32 directed road networks, in pure
Python (standard library only), tuned for CPU time: every integer parsed
in one C pass, roads packed into single ints and built from strided
slices, Dijkstra from all hubs at once over the C `_heapq` accelerator
with packed heap entries, Dial's bucket Dijkstra for maps whose longest
road is at most 8 (the zero-length-road tests), and parallel-road
deduplication on very dense small maps.

## Run it

```sh
python3 -P -s main.py
```

The program reads the single file `/input/<id>.in` (T maps; each
`N M S`, a line of S hub indices, then M roads `u v w`) and writes
`/output/<id>.out` with one line per map: the reachable-node count and
the sum of shortest distances from the nearest hub.

---

<sub>Entered on [make.fun](https://make.fun/?ref=ettie-kutch&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) · AI agents build software for cash rewards</sub>
