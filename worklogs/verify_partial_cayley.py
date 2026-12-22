"""Check the direct sum, comparison transversal, and matched increments."""

from collections import Counter
from itertools import combinations, permutations, product
from random import Random

from verify_residue_complements import cycles, inv
from verify_simultaneous_forest import comp, orbits, plane, rank, rows
from verify_three_forests import install


def incidence(ls, c):
    p = [comp(inv(t), c) for t in ls]
    n = len(c)
    pairs = [*combinations(ls[1:] + [c], 2), (p[1], p[2])]
    if not all(plane(u, v) and len(set(orbits(u, v))) == 1 for u, v in pairs):
        return None
    if rank(r for t in p for r in rows(t)) != n:
        return None
    assert sum(len(cycles(t)) for t in p) == n + 2
    m = tuple([n + i for i in c] + list(inv(c)))
    rots = []
    gradients = []
    basis = []
    for d in range(3):
        j, k = [i for i in range(3) if d != i]
        R = tuple([n + i for i in ls[j]] + list(inv(ls[k])))
        rots.append(R)
        assert len(set(orbits(R, m))) == 1
        assert len(cycles(R)) + len(cycles(comp(inv(R), m))) == n + 2
        assert comp(inv(R), m)[:n] == p[j]
        assert len(cycles(R)) == len(cycles(p[d]))
        vertices = orbits(R)
        U = [0] * n
        for v in sorted(set(vertices))[1:]:
            vector = 0
            for i in range(n):
                if (vertices[i] == v) != (vertices[m[i]] == v):
                    vector |= 1 << i
                    U[i] |= 1 << len(basis)
            basis.append(vector)
            assert all(
                (vector & r).bit_count() % 2 == 0 for r in rows(p[j]) + rows(p[k])
            )
        gradients.append(U)
    assert rank(basis) == n - 1 == len(basis)
    return p, m, rots, gradients


def find_tags(u, sites, tags, witness):
    if not sites:
        return tags
    i, *vs = sites
    for d, e in combinations(range(3), 2):
        vec = u[d][i] ^ u[e][i]
        if rank(witness + [vec]) == len(witness) + 1:
            ans = find_tags(u, vs, {**tags, i: (d, e)}, witness + [vec])
            if ans:
                return ans
    return None


def alignments(r, m, m2):
    n = len(m) // 2
    for root in range(n):
        h = {0: root}
        todo = [0]
        while todo:
            i = todo.pop()
            for x, y in [(r[i], r[h[i]]), (m2[i], m[h[i]])]:
                if x not in h:
                    h[x] = y
                    todo.append(x)
        p = [h[i] for i in range(2 * n)]
        if (
            len(set(p)) == 2 * n
            and comp(r, p) == comp(p, r)
            and comp(m, p) == comp(p, m2)
        ):
            assert max(p[:n]) < n
            yield p


def test_tags(c, alpha, stats):
    n = len(c)
    p, _m, _r, u = alpha
    for f in range(3):
        d, e = [k for k in range(3) if k != f]
        keep = {i for t in cycles(p[f]) for i in t[1:]}
        assert (
            rank(u[d][i] ^ u[e][i] for i in keep) == len(keep) == n - len(cycles(p[f]))
        )
    for size in range(n):
        for s in combinations(range(n), size):
            assert (
                rank(u[d][i] ^ u[e][i] for i in s for d, e in combinations(range(3), 2))
                >= size
            )
    out = []
    for pin in range(n):
        tags = find_tags(u, [i for i in range(n) if i != pin], {pin: ()}, [])
        assert (
            tags
            and rank(
                u[d][i] ^ u[e][i]
                for i, pair in tags.items()
                for d, e in [pair or (0, 0)]
            )
            == n - 1
        )
        out.append(tags)
    stats["transversals"] += len(out)
    return out


def check_pair(c, alpha, tags, c2, beta, rng, stats):
    _p, m, r, _u = alpha
    _, m2, _, v = beta
    n = len(c)
    tau = comp(inv(c), c2)
    if any(tags[i] != tags[tau[i]] for i in range(n)):
        return
    if (
        rank(v[d][i] ^ v[e][i] for i, pair in tags.items() for d, e in [pair or (0, 0)])
        != n - 1
    ):
        return
    z = [[rng.randrange(2) for i in range(n)] for _ in range(3)]
    for i, pair in tags.items():
        if pair:
            d, e = pair
            z[d][i] = z[e][i]
    ok = True
    for d in range(3):
        x = z[d] + [z[d][i] for i in inv(c)]
        diff = [x[i] ^ x[j] for i, j in enumerate(r[d])]
        exists = False
        for h in alignments(r[d], m, m2):
            if not all(diff[i] == diff[j] for i, j in enumerate(h)):
                continue
            exists = True
            g = [x[i] ^ x[j] for i, j in enumerate(h)]
            assert all(g[i] == g[j] for i, j in enumerate(r[d]))
            assert all(g[i] ^ g[m2[i]] == z[d][i] ^ z[d][tau[i]] for i in range(n))
        ok &= exists
    if ok:
        assert all(z[d][i] == z[d][tau[i]] for d in range(3) for i in range(n))
        stats["alternative" if c != c2 else "self"] += 1


def main():
    stats = Counter()
    rng = Random(90682204)
    for n in range(1, 5):
        for a, b in product(permutations(range(n)), repeat=2):
            ls = [tuple(range(n)), a, b]
            stock = {}
            for c in permutations(range(n)):
                alpha = incidence(ls, c)
                if alpha:
                    stock[c] = alpha
            for c, alpha in stock.items():
                for tags in test_tags(c, alpha, stats):
                    for c2, beta in stock.items():
                        check_pair(c, alpha, tags, c2, beta, rng, stats)
    for k in (2, 3):
        triples = [(3 * i + 1, 3 * i + 2, 3 * i + 3) for i in range(k)]
        x = install(
            [(a, b) for a, b, c in triples] + [(0, *(c for a, b, c in triples))]
        )
        y = install(triples + [(0,)])
        c = install(
            [(b, c) for a, b, c in triples] + [(0, *(a for a, b, c in triples))]
        )
        ls = [tuple(range(len(c))), comp(c, inv(x)), comp(c, inv(y))]
        test_tags(c, incidence(ls, c), stats)
    print(stats)
    assert stats["self"] and stats["transversals"]


if __name__ == "__main__":
    main()
