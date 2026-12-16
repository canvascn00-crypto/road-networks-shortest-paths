# Variants — 32 Road Networks: Fastest Python Shortest Paths

Win rate at scan: top 3 of ~1,885 submissions (~0.16%), $2 pool, least
CPU wins among entries passing all 14 hidden tests (30k-80k roads each,
0.75s cap per test incl. Python start). Objective speed task, deep work
despite the low win rate: the ranking is a pure CPU race, so every
millisecond is the score.

Past winners: none to copy — this is a fresh sponsor brief with a sealed
test pack; no public leaderboard of prior editions exists in the kit.
What the kit does publish is the reference's profile and three measured
alternatives on grader-like hardware (slowest hidden test, wall incl.
start): reference heapq Dijkstra 0.18s, flat arrays + packed heap
entries 0.17s, dict-of-lists line-by-line 0.38s, one Dijkstra per hub
0.57s. It also warns heapq.py costs ~0.01s of compile per run (read-only
FS, no .pyc), and describes the hidden mix: chains with shortcuts,
dense small maps with parallel roads, zero-length roads (most 0, rest
1..5), grids, long roads (w 700k-1M, sums > 1e13), sparse/separate
parts, 10 hubs, one largest map (5000/25000/10), 32-map tests. The
design targets exactly that mix.

## Variants measured (build machine, Python 3.12, min of 5-7, solve only)

Generated tests mimicking the hidden categories (mixed 80k roads,
largest 5000/25000+4800/24000, dense 300/25000+100/20000+20/11000+
250/20000, zero 15x2000/4000 w in {0,1..5}, chains 8x4000+shortcuts,
grids 4x4900, sparse 32 maps). Parse alone is 20-41ms of every total
(list(map(int, data.split())) beat a comprehension 39 vs 43ms on 80k
roads), so build+Dijkstra is what differs:

| Variant | mixed80k | largest | dense | zero | chain | grid | sparse32 |
|---|---|---|---|---|---|---|---|
| A tuple edges, tuple heap (reference style) | 55.0 | 31.2 | 24.5 | 43.8 | 77.1 | 50.2 | 8.3 |
| B packed edges+heap, index-loop build | 58.9 | 33.7 | 25.2 | 42.2 | 72.5 | 49.0 | 9.6 |
| C flat counting-sort arrays, packed heap | 72.1 | 41.8 | 36.0 | 52.3 | 83.9 | 62.6 | 11.5 |
| D B + Dial (maxw<=8) + scan/dedupe dense | 58.0 | 32.5 | 28.6 | 34.5 | 69.6 | 47.7 | 9.4 |
| **E SELECTED zip-slice build, packed, Dial, dedupe M>8N^2** | **56.9** | **31.2** | **18.3** | **36.4*** | **68.2** | **47.7** | **9.4** |

(ms, min; *zero via Dial path measured in D at 34.5 with the slower
build; E's zip build alone was 36.4 before Dial.) Build-style micro-test
on the same sets: zip-of-strided-slices beat index loop and unpack loop
on every category (dense 18.3 vs 25.1/24.1); pre-stored append methods
were slower; tuple edges won only mixed80k (54.6) and lost chain badly
(81.0 vs 68.2).

Pairwise: E vs A (reference style) — E wins dense/zero/chain/grid by
10-25%, ties largest, loses sparse32 by ~1ms (small maps, slice
overhead) and mixed by ~2ms; A also pays heapq.py compile (~10ms/test
on graders per the kit) which E avoids via `from _heapq import ...`.
E vs C (flat arrays, the kit's 0.17s alternative) — E wins everywhere
by 20-45%; counting sort's extra Python passes cost more than packed
list appends save. E vs D — same algorithm family, E's zip build and
stricter dedupe threshold (M>8N^2; D's scan-Dijkstra for dense lost to
the heap) remove D's dense regression. Dial is kept only for maxw<=8,
where it beat the heap by ~20% on zero-road maps; wider buckets would
scan empty distance slots on grid/chain maps.

## Verification

- Public examples ex1-brief / ex2-edges / p1-practice: output
  byte-identical to kit references, 5 runs each; subprocess wall
  (incl. interpreter start, local 3.12) min 27 / 33 / 85 ms.
- 60 random maps (N 1..300, M 0..50N, w up to 0/5/8/9/100/1e6,
  self-loops, parallel roads, unreachable parts, dense dedupe path)
  vs a naive Bellman-Ford reference: exact match.
- Generated category tests as subprocesses (wall incl. start, min of
  5): mixed80k 137ms, largest 91ms, dense 91ms, zero 95ms, chain
  154ms, grid 120ms, sparse32 52ms — all far inside the 750ms cap.
- grade-local (process driver) could not run here: it requires a
  python3.13 binary and this machine has only 3.12; the code uses no
  version-specific features and was verified as above under
  `python3 -P -s`. Repo size well under 1 MiB; output chmod 0644;
  deterministic (no clock/random/env beyond the input/output dir
  fallback the grade-local process driver sets).
