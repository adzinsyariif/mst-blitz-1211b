import os


def solve():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    it = iter(map(int, data.split()))
    n = next(it)
    m = next(it)
    if n == 1:
        answer = 0
    elif m < n - 1:
        answer = -1
    else:
        edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it)]
        edges.sort()
        p = [-1] * n
        total = 0
        taken = 0
        need = n - 1
        for k in edges:
            u = (k >> 16) & 0xFFFF
            v = k & 0xFFFF
            while p[u] >= 0:
                g = p[p[u]]
                if g < 0:
                    u = p[u]
                    break
                p[u] = g
                u = g
            ru = u
            while p[v] >= 0:
                g = p[p[v]]
                if g < 0:
                    v = p[v]
                    break
                p[v] = g
                v = g
            if ru != v:
                if p[ru] > p[v]:
                    ru, v = v, ru
                p[ru] += p[v]
                p[v] = ru
                total += k >> 32
                taken += 1
                if taken == need:
                    break
        answer = total if taken == need else -1
    out = name[:-3] + ".out"
    with open("/output/" + out, "w") as f:
        f.write(str(answer) + "\n")


solve()
