import os
from heapq import heappush, heappop

INF = 1 << 62


def solve() -> None:
    # The grader mounts the case at /input and answers go to /output; under
    # the local process driver the same mounts arrive as these variables.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    a = list(map(int, data.split()))
    n = a[0]
    m = a[1]
    q = a[2]

    ans = [0] * q

    if m == 0:
        # No edges: only s == t is reachable, with cost 0.
        base = 3
        for i in range(q):
            s = a[base + 2 * i]
            t = a[base + 2 * i + 1]
            ans[i] = 0 if s == t else -1
    else:
        adj = [[] for _ in range(n)]
        idx = 3
        for _ in range(m):
            u = a[idx]
            v = a[idx + 1]
            w = a[idx + 2]
            idx += 3
            adj[u].append((v, w))

        # Group queries by source, then by target, so repeated pairs are
        # answered once and each source pays for a single search.
        by_source = {}
        for i in range(q):
            s = a[idx]
            t = a[idx + 1]
            idx += 2
            if s == t:
                ans[i] = 0
            else:
                src = by_source.get(s)
                if src is None:
                    by_source[s] = src = {}
                lst = src.get(t)
                if lst is None:
                    src[t] = [i]
                else:
                    lst.append(i)

        push = heappush
        pop = heappop
        for s, targets in by_source.items():
            dist = [INF] * n
            dist[s] = 0
            is_tgt = bytearray(n)
            for t in targets:
                is_tgt[t] = 1
            heap = [(0, s)]
            remaining = len(targets)
            while heap:
                d, u = pop(heap)
                if d != dist[u]:
                    continue
                if is_tgt[u]:
                    for qi in targets[u]:
                        ans[qi] = d
                    remaining -= 1
                    if remaining == 0:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd, v))
            # Any target never settled stays unreachable.
            for t, lst in targets.items():
                if dist[t] == INF:
                    for qi in lst:
                        ans[qi] = -1

    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    solve()
