import os

name = os.listdir("/input")[0]
with open("/input/" + name, "rb") as f:
    data = f.read()
nums = list(map(int, data.split()))
n = nums[0]
m = nums[1]

if n == 1:
    ans = 0
elif m < n - 1:
    ans = -1
else:
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        if u == v:
            continue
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
            taken += 1
            if taken == need:
                break
    ans = total if taken == need else -1

with open("/output/" + name[:-3] + ".out", "w") as f:
    f.write(str(ans) + "\n")
