"""Check commutator readouts and iterated changes of permutation coordinates."""

from collections import Counter, defaultdict
from itertools import permutations, product

from verify_mixed_products import inv, mul, phi, support
from verify_simultaneous_forest import cycles


def comm(x, y):
    return mul(inv(x), inv(y), x, y)


def parts_of(g, parts):
    index = {x: i for i, p in enumerate(parts) for x in p}
    assert support(g) <= index.keys()
    a = tuple(index[g[p[0]]] for p in parts)
    for i, p in enumerate(parts):
        assert tuple(g[x] for x in p) == parts[a[i]]
    return a


def split(xs, parts, b, d, stats):
    h = mul(d, inv(b))
    r = parts_of(h, parts)
    supp = support(r)
    orbits = [o for o in cycles(r) if len(o) > 1]
    if not orbits or any(len(o) < 3 for o in orbits):
        return []
    pos = {a: k for o in orbits for k, a in enumerate(o)}
    groups = defaultdict(list)
    for y in xs:
        cand = parts_of(mul(y, inv(b)), parts)
        if support(cand) != supp or any(len(o) == 2 for o in cycles(cand)):
            continue
        t = mul(inv(y), h, y)
        assert t == mul(d, comm(d, y), inv(mul(b, comm(b, y))))
        groups[t].append(y)
    blocks = [tuple(x for i in o for x in parts[i]) for o in orbits]
    ret = []
    for group in groups.values():
        rot = defaultdict(list)
        for y in group:
            g = mul(y, inv(group[0]))
            assert mul(g, h) == mul(h, g)
            a = parts_of(g, parts)
            phases = tuple(pos[a[o[0]]] for o in orbits)
            rot[phases].append(y)
        for f in rot.values():
            for y, z in product(f, repeat=2):
                parts_of(mul(y, inv(z)), blocks)
            stats["retained"] += len(f)
            ret.append((f, blocks))
    stats["steps"] += 1
    return ret


def tower(stats):
    # Two ternary coordinates, where a nontrivial second restriction is possible.
    xs = [
        tuple(3 * ((i // 3 + a) % 3) + (i % 3 + b) % 3 for i in range(9))
        for a, b in product(range(3), repeat=2)
    ]
    first = split(xs, [(i,) for i in range(9)], xs[0], xs[1], stats)
    f, parts = max(first, key=lambda s: len(s[0]))
    assert len(parts) == 3 and len(f) == 3
    assert split(f, parts, f[0], f[1], stats)


def test(n, stats):
    allp = list(permutations(range(n)))
    parts = [(i,) for i in range(n)]
    for d in allp:
        split(allp, parts, allp[0], d, stats)
    invol = [x for x in allp if inv(x) == x]
    for z in allp:
        if any(6 % len(o) for o in cycles(z)):
            continue
        roots = defaultdict(list)
        for b in invol:
            roots[mul(b, z, b, inv(z), b)].append(b)
        for y, row in roots.items():
            for b, c in product(row, repeat=2):
                r = mul(c, b)
                ell = mul(b, y, c)
                u = comm(mul(y, b), mul(y, c))
                assert u == mul(ell, ell) == phi(r, z)
                lengths = [len(o) for o in cycles(r)]
                filt = all(k % 3 and k % 7 for k in lengths)
                r63 = mul(*([r] * 63))
                assert len(support(r63)) <= 63 * len(support(u))
                if filt:
                    assert support(r63) == support(r)
                stats["surviving changes" if filt else "discarded changes"] += int(
                    b != c
                )


if __name__ == "__main__":
    stats = Counter()
    tower(stats)
    for n in range(1, 6):
        test(n, stats)
    print(dict(stats))
