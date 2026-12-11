import os

def main():
    f = os.listdir('/input')[0]
    data = list(map(int, open('/input/' + f, 'rb').read().split()))
    if not data:
        return
    n = data[0]
    if n <= 1:
        open('/output/' + f[:-2] + 'out', 'w').write("0")
        return
    vals = data[2:]
    w = vals[2::3]
    u = vals[0::3]
    v = vals[1::3]
    edges = sorted(zip(w, u, v))
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for wt, a, b in edges:
        # inline find with path halving
        x = a
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        ra = x
        x = b
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        rb = x
        if ra != rb:
            if size[ra] < size[rb]:
                ra, rb = rb, ra
            parent[rb] = ra
            size[ra] += size[rb]
            total += wt
            taken += 1
            if taken == need:
                break
    open('/output/' + f[:-2] + 'out', 'w').write(str(total) if taken == need else "-1")

main()
