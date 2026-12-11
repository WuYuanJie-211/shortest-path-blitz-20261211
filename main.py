import sys
import heapq
from array import array
from collections import defaultdict


def build_csr(nums, n, m, reverse=False, shift=0):
    deg = [0] * n
    idx = 3
    if reverse:
        for _ in range(m):
            deg[nums[idx + 1] - shift] += 1
            idx += 3
    else:
        for _ in range(m):
            deg[nums[idx] - shift] += 1
            idx += 3
    off = [0] * (n + 1)
    total = 0
    for i in range(n):
        off[i] = total
        total += deg[i]
    off[n] = total
    cur = off[:]
    dest = array("l", [0]) * m
    wt = array("l", [0]) * m
    idx = 3
    if reverse:
        for _ in range(m):
            u = nums[idx + 1] - shift
            p = cur[u]
            dest[p] = nums[idx] - shift
            wt[p] = nums[idx + 2]
            cur[u] = p + 1
            idx += 3
    else:
        for _ in range(m):
            u = nums[idx] - shift
            p = cur[u]
            dest[p] = nums[idx + 1] - shift
            wt[p] = nums[idx + 2]
            cur[u] = p + 1
            idx += 3
    return off, dest, wt


INF = 10 ** 30


def bidirectional(off, dest, wt, roff, rdest, rwt, n, source, target):
    if source == target:
        return 0
    push = heapq.heappush
    pop = heapq.heappop
    df = [INF] * n
    db = [INF] * n
    df[source] = 0
    db[target] = 0
    hf = [(0, source)]
    hb = [(0, target)]
    best = INF
    while hf and hb:
        if hf[0][0] + hb[0][0] >= best:
            break
        if hf[0][0] <= hb[0][0]:
            d, u = pop(hf)
            if d != df[u]:
                continue
            cand = d + db[u]
            if cand < best:
                best = cand
            for p in range(off[u], off[u + 1]):
                v = dest[p]
                nd = d + wt[p]
                if nd < df[v]:
                    df[v] = nd
                    push(hf, (nd, v))
                    cand = nd + db[v]
                    if cand < best:
                        best = cand
        else:
            d, u = pop(hb)
            if d != db[u]:
                continue
            cand = d + df[u]
            if cand < best:
                best = cand
            for p in range(roff[u], roff[u + 1]):
                v = rdest[p]
                nd = d + rwt[p]
                if nd < db[v]:
                    db[v] = nd
                    push(hb, (nd, v))
                    cand = nd + df[v]
                    if cand < best:
                        best = cand
    return -1 if best >= INF else best


def run(nums, n, m, q, shift):
    off, dest, wt = build_csr(nums, n, m, shift=shift)
    idx = 3 + 3 * m
    queries = []
    by_source = defaultdict(list)
    for i in range(q):
        s = nums[idx] - shift
        t = nums[idx + 1] - shift
        queries.append((s, t))
        by_source[s].append((t, i))
        idx += 2
    ans = [-1] * q
    # Few targets per source: bidirectional search per distinct query wins by
    # orders of magnitude on large sparse graphs, even after building the
    # reverse CSR. Many targets per source: one grouped Dijkstra per source.
    if q and q <= 4 * len(by_source):
        roff, rdest, rwt = build_csr(nums, n, m, reverse=True, shift=shift)
        cache = {}
        for (s, t), i in zip(queries, range(q)):
            key = (s, t)
            if key not in cache:
                cache[key] = bidirectional(
                    off, dest, wt, roff, rdest, rwt, n, s, t
                )
            ans[i] = cache[key]
        return ans
    push = heapq.heappush
    pop = heapq.heappop
    for source, targets in by_source.items():
        wanted = {t for t, _ in targets}
        dist = [INF] * n
        dist[source] = 0
        settled = bytearray(n)
        heap = [(0, source)]
        remaining = len(wanted)
        while heap and remaining:
            d, u = pop(heap)
            if d != dist[u] or settled[u]:
                continue
            settled[u] = 1
            if u in wanted:
                remaining -= 1
                if not remaining:
                    break
            for p in range(off[u], off[u + 1]):
                v = dest[p]
                nd = d + wt[p]
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd, v))
        for t, i in targets:
            if dist[t] < INF:
                ans[i] = dist[t]
    return ans


def solve() -> None:
    data = sys.stdin.buffer.read()
    if not data:
        return
    try:
        nums = array("l", map(int, data.split()))
    except (OverflowError, ValueError):
        nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]
    try:
        ans = run(nums, n, m, q, 0)
    except IndexError:
        # Node ids were 1-based (an id equal to N appeared); redo shifted.
        ans = run(nums, n, m, q, 1)
    sys.stdout.write("\n".join(map(str, ans)))
    if ans:
        sys.stdout.write("\n")


if __name__ == "__main__":
    solve()
