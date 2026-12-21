"""Check split permutations, double components and both dimension estimates."""

from itertools import permutations
from random import Random

from verify_signed_dual_pair import cycle_names, mul, pairing_family, plane


def components(p, q):
    ids = {}
    for start in range(len(p)):
        stack = [start]
        while stack:
            i = stack.pop()
            if i in ids:
                continue
            ids[i] = start
            stack.extend([p[i], q[i]])
    return tuple(ids[i] for i in range(len(p)))


def split(p, key):
    out = []
    for i, j in enumerate(p):
        while key[j] != key[i]:
            j = p[j]
        out.append(j)
    return tuple(out)


def h_counts(labels, n):
    adj = {label: [] for label in labels}
    for i, j in enumerate(n):
        adj[labels[i]].append(labels[j])
    colors = {}
    h = b = 0
    for start in adj:
        if start in colors:
            continue
        h += 1
        odd = False
        stack = [(start, 0)]
        while stack:
            i, c = stack.pop()
            if i in colors:
                odd |= colors[i] != c
                continue
            colors[i] = c
            stack.extend((j, c ^ 1) for j in adj[i])
        b += not odd
    return h, b


def nullity(p, q, n, prime):
    rows = {}
    for i, j in enumerate(n):
        if i > j:
            continue
        v = [0] * (2 * len(n))
        for k in (i, j):
            v[p[k]] += 1
            if q[k] != q[0]:
                v[len(n) + q[k]] += 1
        for k, x in enumerate(v):
            if x % prime:
                if k in rows:
                    v[:] = [(a - x * y) % prime for a, y in zip(v, rows[k])]
                else:
                    rows[k] = [a * pow(x, -1, prime) % prime for a in v]
                    break
    return len(set(p)) + len(set(q)) - 1 - len(rows)


def verify(f, d, n):
    assert plane(f, d)
    e = mul(n, d, n)
    p, q = cycle_names(f), cycle_names(d)
    labels = tuple(zip(p, q))
    beta = len(set(labels)) - len(set(p)) - len(set(q)) + 1
    h, b = h_counts(labels, n)
    assert b <= beta + nullity(p, q, n, 1009)
    assert h <= beta + nullity(p, q, n, 2)
    f0 = split(f, labels)
    d0 = split(d, labels)
    e0 = split(e, tuple(labels[i] for i in n))
    assert f0 == d0 and mul(n, f0, n) == e0
    c = components(f0, e0)
    images = {(c[i], c[j]) for i, j in enumerate(n)}
    assert len(images) == len(set(c)) == h + b
    assert sum(i != j for i, j in images) == 2 * b


if __name__ == "__main__":
    rng = Random(223)
    for m in (2, 4):
        n = tuple(i ^ 1 for i in range(m))
        for f in permutations(range(m)):
            for d in permutations(range(m)):
                if plane(f, d):
                    verify(f, d, n)
    for r in range(1, 26):
        f, d, n = pairing_family(r)
        verify(f, d, n)
        # A simple even circuit with parallel copies of each edge.
        f = tuple(i + 1 if i % 2 == 0 else i - 1 for i in range(2 * r))
        d = tuple((i + 1 if i % 2 else i - 1) % (2 * r) for i in range(2 * r))
        for i in range(2 * r):
            for _ in range(rng.randrange(3)):
                f = f[:i] + (len(f),) + f[i + 1 :] + (f[i],)
                d = d[:i] + (len(d),) + d[i + 1 :] + (d[i],)
        if len(f) % 2:
            f = (len(f),) + f[1:] + (f[0],)
            d = (len(d),) + d[1:] + (d[0],)
        names = list(range(len(f)))
        for _ in range(5):
            rng.shuffle(names)
            n = list(range(len(f)))
            for i, j in zip(names[::2], names[1::2]):
                n[i], n[j] = j, i
            # The split identities hold even if F,E fails the plane test.
            verify(f, d, tuple(n))
    print("Verified signed bundle splitting, orbits and ranks.")
