import os
import sys


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return "-1"
    n = nums[0]
    if n <= 1:
        return "0"
    # nums[1] is the edge count; edges follow as (u, v, w) triples.
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    del nums
    if not ws:
        return "-1"
    # Pack each edge into one int (weight-offset, u, v) so sorting is a
    # fast single-int sort instead of tuple comparisons.
    bits = n.bit_length()
    shift = bits + bits
    mask = (1 << bits) - 1
    wmin = min(ws)
    edges = [((w - wmin) << shift) | (u << bits) | v
             for w, u, v in zip(ws, us, vs)]
    del us, vs, ws
    edges.sort()

    parent = list(range(n))
    rank = bytearray(n)
    total = 0
    taken = 0
    need = n - 1

    for e in edges:
        u = (e >> bits) & mask
        v = e & mask
        # find(u) / find(v) with path halving, inlined
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if rank[ru] < rank[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        if rank[ru] == rank[rv]:
            rank[ru] += 1
        total += (e >> shift) + wmin
        taken += 1
        if taken == need:
            return str(total)
    return "-1"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [f for f in os.listdir(in_dir) if f.endswith(".in")]
    except OSError:
        names = []
    if names:
        for name in names:
            with open(os.path.join(in_dir, name), "rb") as fh:
                ans = solve(fh.read())
            with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as fh:
                fh.write(ans)
    else:
        sys.stdout.write(solve(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
