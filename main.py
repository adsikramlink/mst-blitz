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
    for w, u, v in edges:
        # find u with path halving
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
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
    out = "/output/" + name[:-3] + ".out" if name.endswith(".in") else "/output/" + name + ".out"
    with open(out, "w") as f:
        f.write(ans + "\n")

if __name__ == "__main__":
    main()
