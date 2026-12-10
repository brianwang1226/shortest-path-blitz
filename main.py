"""Shortest Path Blitz: fastest single-source shortest-path solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
Grouped Dijkstra (heapq) once per distinct source, early stop when every
target of that source is settled, versioned distance arrays (no O(N) init
per source), exact Python ints (answers can pass 2**53).
"""

import os
from heapq import heappop, heappush


def main():
    # The harness mounts the case at /input and the answers at /output in
    # its sandbox; on every driver it also names them in the environment
    # (MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR), which is the only form
    # the process driver provides. Env first, literal path as fallback.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
    in_name = names[0]
    in_path = os.path.join(in_dir, in_name)
    out_path = os.path.join(out_dir, in_name[:-3] + ".out")

    with open(in_path, "rb") as f:
        data = f.read().split()
    a = list(map(int, data))
    n = a[0]
    m = a[1]
    q = a[2]

    answers = [0] * q
    if m == 0:
        # No edges: only s == t is reachable (distance 0).
        idx = 3
        for qi in range(q):
            s = a[idx]
            t = a[idx + 1]
            idx += 2
            if s != t:
                answers[qi] = -1
    else:
        adj = [[] for _ in range(n)]
        idx = 3
        for _ in range(m):
            u = a[idx]
            v = a[idx + 1]
            w = a[idx + 2]
            idx += 3
            adj[u].append((v, w))

        # Group query indices by source; keep input order via indices.
        groups = {}
        for qi in range(q):
            s = a[idx]
            t = a[idx + 1]
            idx += 2
            g = groups.get(s)
            if g is None:
                groups[s] = [(t, qi)]
            else:
                g.append((t, qi))

        dist = [0] * n
        seen = [0] * n
        done = [0] * n
        mark = 0
        for s, qlist in groups.items():
            if not adj[s]:
                # Source with no outgoing edge: only itself is reachable.
                for t, qi in qlist:
                    answers[qi] = 0 if t == s else -1
                continue
            targets = set(t for t, _ in qlist)
            mark += 1
            dist[s] = 0
            seen[s] = mark
            heap = [(0, s)]
            remaining = len(targets)
            push = heappush
            pop = heappop
            while heap:
                d, u = pop(heap)
                if d != dist[u] or done[u] == mark:
                    continue
                done[u] = mark
                if u in targets:
                    remaining -= 1
                    if remaining == 0:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if seen[v] != mark or nd < dist[v]:
                        seen[v] = mark
                        dist[v] = nd
                        push(heap, (nd, v))
            for t, qi in qlist:
                answers[qi] = dist[t] if seen[t] == mark else -1

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w") as f:
        f.write("\n".join(map(str, answers)))
        f.write("\n")


if __name__ == "__main__":
    main()
