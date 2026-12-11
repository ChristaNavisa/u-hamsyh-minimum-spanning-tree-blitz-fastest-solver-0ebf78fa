import os


def solve():
    names = os.listdir('/input')
    fname = names[0]
    with open('/input/' + fname, 'rb') as f:
        raw = f.read()
    head = raw.split(None, 2)
    n = int(head[0])
    m = int(head[1])
    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        nums = list(map(int, head[2].split()))
        keys = [0] * m
        j = 0
        for i in range(m):
            u = nums[j]
            v = nums[j + 1]
            w = nums[j + 2]
            keys[i] = (w << 32) | (u << 16) | v
            j += 3
        keys.sort()
        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for key in keys:
            u = (key >> 16) & 65535
            v = key & 65535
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
                total += key >> 32
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1
    outname = fname[:-3] + '.out'
    with open('/output/' + outname, 'w') as f:
        f.write(str(ans))
        f.write('\n')


solve()
