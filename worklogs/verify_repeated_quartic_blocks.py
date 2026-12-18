"""Check the two coset words and the based normal generator in free words."""

from itertools import permutations, product

from verify_quartic_rail_equation import inv


def orbit(p):
    out, i = [], 0
    while i not in out:
        out.append(i)
        i = p[i]
    return out


def full(p):
    return len(orbit(p)) == len(p)


def check(perm, a, p):
    d = len(p)
    k = len(perm[0])
    ia = inv(a)
    r = [(i + 1) % d for i in range(d)]
    q = [r[p[p[i]]] for i in range(d)]
    if not full(q):
        return None
    mid = [ia[p[p[i]]] for i in range(d)]
    last = [r[p[j]] for j in mid]
    s = last.index(0)
    b = [p[j] for j in last]
    words = [(i, p[i], mid[i], last[i]) for i in range(d)]
    y = (0,) + words[s][:3]

    def walk(j, w):
        path = []
        for i in w:
            path.append(1 + j * d + i)
            j = perm[i][j]
        return j, tuple(path)

    def mult(*ws):
        acc = []
        for w in ws:
            for i in w:
                if acc and acc[-1] == -i:
                    acc.pop()
                else:
                    acc.append(i)
        return tuple(acc)

    def rev(w):
        return tuple(-i for i in reversed(w))

    sites = range(d * k)
    f = [d * perm[i][j] + p[i] for j in range(k) for i in range(d)]
    m = [d * j + ia[i] for j in range(k) for i in range(d)]
    target = [d * j + b[i] for j in range(k) for i in range(d)]
    fine = [(i, f[i], m[f[f[i]]], (f[m[f[f[i]]]] + 1) % (d * k)) for i in sites]
    equal = all(f[row[-1]] == target[i] for i, row in enumerate(fine))
    copies = range(k)
    base = all(
        walk(j, w)[0] == j for i, w in enumerate(words) if i != s for j in copies
    )
    repeated = [walk(j, y)[0] for j in copies] == [(j - 1) % k for j in copies]
    assert equal == (base and repeated)
    if not equal:
        return None
    z = [i for j in orbit(q) for i in (j, p[j])]
    fq = [(f[f[i]] + 1) % (d * k) for i in sites]
    assert full(fq) == full([(walk(j, z)[0] + 1) % k for j in copies])
    assert k % 2 == 1
    t = (-perm[0][0]) % k or k
    for i, row in enumerate(fine):
        j, h = divmod(i, d)
        if h != s:
            assert walk(j, words[h])[1] == tuple(v + 1 for v in row)
            continue
        start = row[-1] // d
        core = tuple(v + 1 for v in row[:3])
        assert walk(start, y)[1] == (row[-1] + 1,) + core
        if start:
            continue
        # From the image of x0 to Hy, then by tree shortcuts to Hy^t.
        end, tail = walk((-1) % k, y * (t - 1))
        assert end == j
        x = walk(0, (0,))[1]
        assert mult(x, core, tail, rev(x)) == mult(walk(0, y * t)[1], rev(x))
    return (
        t,
        full(fq),
        any(u[(j + 1) % k] != (u[j] + 1) % k for u in perm for j in copies),
    )


if __name__ == "__main__":
    n = 0
    exact = set()
    # The word tests work independently of the outer pair conditions.
    for d, k in [(1, 3), (2, 2), (2, 3), (3, 3), (3, 5), (4, 2)]:
        if k == 5:
            # Free group seed with x0=x2^-1 x1^-1 x2^-1.
            p, a = [2, 1, 0], [1, 0, 2]
            for u, v in product(permutations(range(k)), repeat=2):
                x = inv([v[u[v[i]]] for i in range(k)])
                exact.add(check([x, u, v], a, p))
                n += 1
            continue
        for p, a in product(permutations(range(d)), repeat=2):
            for perm in product(permutations(range(k)), repeat=d):
                exact.add(check(perm, a, p))
                n += 1
    exact.discard(None)
    assert any(z[2] for z in exact)
    print(n, "transport systems checked", sorted(exact))
