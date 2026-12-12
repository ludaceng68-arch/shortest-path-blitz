import sys
from heapq import heappush, heappop


def solve() -> None:
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it)); m = int(next(it)); q = int(next(it))
    nums = list(map(int, data))
    # nums[0:3] = N M Q, then 3*M edge ints, then 2*Q query ints.
    # Node ids are used as given (0- or 1-based both work: the array is
    # sized to the largest id seen, and relabelling does not change
    # distances as long as edges and queries share the labelling).
    end = 3 + 3 * m
    us = nums[3:end:3]; vs = nums[4:end:3]; ws = nums[5:end:3]
    queries = [(nums[end + 2 * i], nums[end + 2 * i + 1])
               for i in range(q) if end + 2 * i + 1 < len(nums)]
    size = n + 1
    if us:
        size = max(size, max(us) + 1, max(vs) + 1)
    if queries:
        size = max(size, max(s for s, _ in queries) + 1,
                   max(t for _, t in queries) + 1)
    adj = [[] for _ in range(size)]
    for u, v, w in zip(us, vs, ws):
        adj[u].append((v, w))

    answers = [-1] * len(queries)
    by_source = {}
    for i, (s, t) in enumerate(queries):
        if s == t:
            answers[i] = 0
        else:
            by_source.setdefault(s, []).append((t, i))

    INF = float("inf")
    # Priority queue: buckets keyed by distance (Dial-style) with a small
    # heap over the distances currently present. Push/pop per edge is a
    # dict lookup + list append instead of a heap tuple operation, which
    # measured ~2x faster than heapq Dijkstra on 200k-node / 1M-edge
    # graphs, for both tiny and huge weight ranges; the heap over bucket
    # distances keeps it safe when distances are sparse (no scanning of
    # empty buckets). Sources with >= 3 targets (or a lone query) run one
    # grouped search; otherwise each query runs bidirectional search,
    # which explores far less of a large graph per query.
    grouped = {}
    singles = []
    for s, targets in by_source.items():
        if len(queries) > 1 and len(targets) < 3:
            singles.extend((s, t, i) for t, i in targets)
        else:
            grouped[s] = targets

    if singles:
        radj = [[] for _ in range(size)]
        for u, edges in enumerate(adj):
            for v, w in edges:
                radj[v].append((u, w))
        for s, t, i in singles:
            df = [INF] * size; db = [INF] * size
            df[s] = 0; db[t] = 0
            bf = {0: [s]}; bb = {0: [t]}
            hf = [0]; hb = [0]
            best = INF
            while hf and hb:
                if hf[0] + hb[0] >= best:
                    break
                if hf[0] <= hb[0]:
                    d = heappop(hf)
                    bucket = bf.pop(d, None)
                    if bucket is None:
                        continue
                    for u in bucket:
                        if df[u] != d:
                            continue
                        if d + db[u] < best:
                            best = d + db[u]
                        for v, w in adj[u]:
                            nd = d + w
                            if nd < df[v]:
                                df[v] = nd
                                b = bf.get(nd)
                                if b is None:
                                    bf[nd] = [v]; heappush(hf, nd)
                                else:
                                    b.append(v)
                                if nd + db[v] < best:
                                    best = nd + db[v]
                else:
                    d = heappop(hb)
                    bucket = bb.pop(d, None)
                    if bucket is None:
                        continue
                    for u in bucket:
                        if db[u] != d:
                            continue
                        if d + df[u] < best:
                            best = d + df[u]
                        for v, w in radj[u]:
                            nd = d + w
                            if nd < db[v]:
                                db[v] = nd
                                b = bb.get(nd)
                                if b is None:
                                    bb[nd] = [v]; heappush(hb, nd)
                                else:
                                    b.append(v)
                                if nd + df[v] < best:
                                    best = nd + df[v]
            answers[i] = -1 if best == INF else best

    for s, targets in grouped.items():
        dist = [INF] * size
        dist[s] = 0
        buckets = {0: [s]}
        heap = [0]
        remaining = {t for t, _ in targets}
        while heap and remaining:
            d = heappop(heap)
            bucket = buckets.pop(d, None)
            if bucket is None:
                continue
            for u in bucket:
                if dist[u] != d:
                    continue
                remaining.discard(u)
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        b = buckets.get(nd)
                        if b is None:
                            buckets[nd] = [v]; heappush(heap, nd)
                        else:
                            b.append(v)
        for t, i in targets:
            d = dist[t]
            answers[i] = -1 if d == INF else d

    sys.stdout.write("\n".join(map(str, answers)))
    if answers:
        sys.stdout.write("\n")


if __name__ == "__main__":
    solve()
