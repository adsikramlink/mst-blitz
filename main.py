"""Minimum Spanning Tree Blitz solver.

Reads the single graph file in /input (<id>.in: "n m" then m lines "u v w")
and writes the total MST weight to /output/<id>.out, or -1 when the graph
is disconnected. n == 1 yields 0.

Strategy: Kruskal over edges sorted by weight. Parsing uses map(int, ...)
over the raw bytes and strided slices to build (w, u, v) tuples at C speed,
then one Timsort. Union-find is iterative with path halving and union by
size, with an early exit once the tree is complete. Python integers are
exact, so weights up to 2^62-1 and totals beyond 2^63 stay precise.
"""

import os


def solve(data):
    nums = list(map(int, data.split()))
    n, m = nums[0], nums[1]
    if n == 1:
        return "0"
    if m < n - 1:
        return "-1"

    # Strided slices (C-speed) -> (w, u, v) tuples, sorted by weight.
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    del nums
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    need = n - 1

    par = parent  # local alias: avoids repeated attribute/global lookups
    for w, u, v in edges:
        if u == v:
            continue  # self-loops can never join the tree
        # find(u) with path halving
        ru = u
        while par[ru] != ru:
            par[ru] = par[par[ru]]
            ru = par[ru]
        # find(v) with path halving
        rv = v
        while par[rv] != rv:
            par[rv] = par[par[rv]]
            rv = par[rv]

        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            need -= 1
            if not need:
                return str(total)

    return "-1"


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    ans = solve(data)
    if name.endswith(".in"):
        out = "/output/" + name[:-3] + ".out"
    else:
        out = "/output/" + name + ".out"
    with open(out, "w") as f:
        f.write(ans + "\n")


if __name__ == "__main__":
    main()
