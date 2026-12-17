import os
from _heapq import heappop, heappush

INF = 1 << 62


def solve_map(nums, pos):
    n = nums[pos]
    m = nums[pos + 1]
    s = nums[pos + 2]
    pos += 3
    hubs = nums[pos:pos + s]
    pos += s
    adj = [[] for _ in range(n)]
    end = pos + 3 * m
    if m > 6 * n and n <= 700:
        # Dense map: many parallel roads. Keep only the shortest road
        # for each ordered pair, held in a dict keyed by u * 8192 + v,
        # so the search relaxes far fewer edges.
        best = {}
        get = best.get
        seg = nums[pos:end]
        for u, v, w in zip(seg[0::3], seg[1::3], seg[2::3]):
            if u != v:
                key = (u << 13) | v
                old = get(key)
                if old is None or w < old:
                    best[key] = w
        for key, w in best.items():
            adj[key >> 13].append(((key & 8191) << 20) | w)
    else:
        seg = nums[pos:end]
        for u, v, w in zip(seg[0::3], seg[1::3], seg[2::3]):
            if u != v:
                adj[u].append((v << 20) | w)
    dist = [INF] * n
    heap = []
    for h in hubs:
        if dist[h]:
            dist[h] = 0
            heap.append(h)
    # heap entries pack distance and node: key = distance * 8192 + node
    # (node < 5000 < 8192), so plain integer order is distance order.
    heap.sort()
    count = 0
    total = 0
    pop = heappop
    push = heappush
    while heap:
        key = pop(heap)
        u = key & 8191
        d = key >> 13
        if d != dist[u]:
            continue
        count += 1
        total += d
        if count == n:
            break
        for e in adj[u]:
            v = e >> 20
            nd = d + (e & 1048575)
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd << 13) | v)
    return count, total, end


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = None
    for entry in sorted(os.listdir(in_dir)):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = [int(tok) for tok in data.split()]
    pos = 1
    lines = []
    for _ in range(nums[0]):
        count, total, pos = solve_map(nums, pos)
        lines.append(f"{count} {total}")
    out = ("\n".join(lines) + "\n").encode()
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, name[:-3] + ".out")
    with open(out_path, "wb") as f:
        f.write(out)
    with open(out_path, "rb") as f:
        if f.read() != out:
            raise SystemExit("output read-back mismatch")


if __name__ == "__main__":
    main()
