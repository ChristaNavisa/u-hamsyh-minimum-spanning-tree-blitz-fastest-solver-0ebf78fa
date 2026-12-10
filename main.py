import os

def main():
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
        # Pack each edge into one exact int: w in the high bits, u/v in
        # 16 bits each (n <= 50000 < 2**16). Sorting ints in C is faster
        # than sorting (w, u, v) tuples and orders by weight first.
        keys = [(w << 32) | (u << 16) | v
                for w, u, v in zip(nums[4::3], nums[2::3], nums[3::3])]
        keys.sort()
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for k in keys:
            u = (k >> 16) & 65535
            v = k & 65535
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
                total += k >> 32
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write(str(ans) + "\n")

main()
