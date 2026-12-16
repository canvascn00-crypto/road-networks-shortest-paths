"""32 Road Networks: multi-source shortest paths, tuned for CPU time.

Reads the single file /input/<id>.in (T maps; each 'N M S', S hubs, then
M directed roads 'u v w') and writes /output/<id>.out with one line per
map: reachable-node count and sum of shortest distances from the hubs.

Method (Python standard library only, deterministic):
  * every integer is parsed in one C pass: list(map(int, data.split()));
  * roads are packed into single ints (v << 20 | w) in per-node lists,
    built from strided slices zipped together (also C-level slicing);
    self-loops are dropped (they can never shorten a distance);
  * Dijkstra from all hubs at once over _heapq (the C accelerator behind
    heapq, imported directly so heapq.py is never compiled) with heap
    entries packed as one int (distance << 13 | node, nodes < 8192);
  * maps whose longest road is at most 8 (the zero-length-road tests,
    most roads 0 and the rest 1..5) run Dial's bucket Dijkstra instead:
    a circular array of maxw+1 buckets, no heap log factor at all;
  * very dense small maps (M > 8*N^2) first keep only the shortest of
    the parallel roads between each pair, which bounds relaxations by
    N^2 instead of M;
  * settling stops as soon as every node is settled, so stale heap
    entries left behind are never popped.
"""
from os import chmod, environ, listdir
from _heapq import heappush, heappop

INF = 10 ** 30


def main():
    in_dir = environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = listdir(in_dir)
    assert len(names) == 1  # exactly one /input/<id>.in per the brief
    name = names[0]
    assert name.endswith(".in")
    with open(in_dir + "/" + name, "rb") as f:
        nums = list(map(int, f.read().split()))

    out = []
    i = 1
    for _ in range(nums[0]):
        n, m, s = nums[i], nums[i + 1], nums[i + 2]
        i += 3
        hubs = nums[i:i + s]
        i += s
        end = i + 3 * m
        ws = nums[i + 2:end:3]
        maxw = max(ws) if ws else 0
        adj = [[] for _ in range(n)]
        if m > 8 * n * n:
            best = {}
            for u, v, w in zip(nums[i:end:3], nums[i + 1:end:3], ws):
                if u != v:
                    k = (u << 13) | v
                    if w < best.get(k, INF):
                        best[k] = w
            for k, w in best.items():
                adj[k >> 13].append(((k & 8191) << 20) | w)
        else:
            for u, v, w in zip(nums[i:end:3], nums[i + 1:end:3], ws):
                if u != v:
                    adj[u].append((v << 20) | w)
        i = end

        dist = [INF] * n
        for h in hubs:
            dist[h] = 0
        cnt = 0
        tot = 0
        if m and maxw <= 8:
            width = maxw + 1
            buckets = [[] for _ in range(width)]
            for h in hubs:
                buckets[0].append(h)
            settled = [False] * n
            remaining = len(hubs)
            cur = 0
            while remaining:
                b = buckets[cur % width]
                if b:
                    while b:
                        u = b.pop()
                        remaining -= 1
                        if settled[u] or dist[u] != cur:
                            continue
                        settled[u] = True
                        cnt += 1
                        tot += cur
                        for e in adj[u]:
                            nd = cur + (e & 1048575)
                            v = e >> 20
                            if nd < dist[v]:
                                dist[v] = nd
                                buckets[nd % width].append(v)
                                remaining += 1
                cur += 1
        else:
            heap = list(hubs)
            while heap:
                e = heappop(heap)
                d = e >> 13
                u = e & 8191
                if d != dist[u]:
                    continue
                cnt += 1
                tot += d
                if cnt == n:
                    break
                for e in adj[u]:
                    nd = d + (e & 1048575)
                    v = e >> 20
                    if nd < dist[v]:
                        dist[v] = nd
                        heappush(heap, (nd << 13) | v)
        out.append("%d %d" % (cnt, tot))

    out_path = out_dir + "/" + name[:-3] + ".out"
    with open(out_path, "w") as f:
        f.write("\n".join(out) + "\n")
    chmod(out_path, 0o644)


main()
