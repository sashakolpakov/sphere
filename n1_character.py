"""Rooted quotient actions for N=1 and ell=2, using F2 Schreier equations."""

from collections import Counter
from itertools import combinations, permutations, product

# Group words are read left to right on right cosets. a=(012), b=(123), and ab has order 2.
edges = list(combinations(range(4), 2))


def action(perm):
    return [edges.index(tuple(sorted(perm[x] for x in e))) for e in edges]


a = action((1, 2, 0, 3))
b = action((0, 2, 3, 1))
m = len(a)


def evaluate(perms, x, word):
    mask = 0
    for g in word:
        mask ^= 1 << (g * m + x)
        x = perms[g][x]
    return x, mask


def null_basis(rows, variables):
    pivots = {}
    for v in rows:
        while v:
            p = v.bit_length() - 1
            if p not in pivots:
                pivots[p] = v
                break
            v ^= pivots[p]
    ans = []
    for f in range(variables):
        if f in pivots:
            continue
        x = 1 << f
        for p, row in sorted(pivots.items()):
            if (x & row).bit_count() % 2:
                x |= 1 << p
        ans.append(x)
    return ans


def count(t):
    gs = (a, b, t)
    words = ((0,) * 3, (1,) * 3, (0, 1) * 2, (2,) * 2, (0, 2) * 2)
    rows = []
    for x in range(m):
        for word in words:
            y, row = evaluate(gs, x, word)
            if y != x:
                return None
            rows.append(row)
    # Kill a spanning tree of the Schreier graph to fix the section.
    done = {0}
    queue = [0]
    for x in queue:
        for i, g in enumerate(gs):
            if g[x] not in done:
                done.add(g[x])
                queue.append(g[x])
                rows.append(1 << (m * i + x))
    assert len(done) == m
    basis = null_basis(rows, 3 * m)
    # Obtain both involution representatives of the two finite factors.
    # All prime-three stabilizers are absent since a,b act freely on X.
    torsion = []
    for x in range(m):
        for word in ((0, 1), (2,)):
            y, p = evaluate(gs, x, word)
            if y == x:
                torsion.append(p)
    # Modular boundary components, elliptic and parabolic marks.
    compseen = set()
    boundaries = []
    for x in range(m):
        if x in compseen:
            continue
        compseen.add(x)
        comp = [x]
        for i in comp:
            for perm in (b, t):
                j = perm[i]
                if j not in compseen:
                    compseen.add(j)
                    comp.append(j)
        mark2 = [evaluate(gs, i, (2,))[1] for i in comp if t[i] == i]
        dseen = set()
        cusp = []
        for i in comp:
            if i in dseen:
                continue
            j = i
            v = 0
            while j not in dseen:
                dseen.add(j)
                j, add = evaluate(gs, j, (1, 1, 2))
                v ^= add
            cusp.append(v)
        genus12 = 12 + len(comp) - 3 * len(mark2) - 6 * len(cusp)
        assert genus12 >= 0 and genus12 % 12 == 0
        boundaries.append((genus12, mark2 + cusp))
    good = 0
    for choices in product((0, 1), repeat=len(basis)):
        x = 0
        for i, c in enumerate(choices):
            if c:
                x ^= basis[i]
        if not x or any((x & v).bit_count() % 2 == 0 for v in torsion):
            continue
        if all(
            g == 0 and sum((x & mark).bit_count() % 2 for mark in marks) in (0, 2)
            for g, marks in boundaries
        ):
            good += 1
    return good


if __name__ == "__main__":
    hist = Counter()
    for t in permutations(range(6)):
        k = count(t)
        if k is not None:
            hist[k] += 1
    print("intermediate action tables grouped by number of good characters:", hist)
    print("total actual K epimorphisms", 3 * sum(k * v for k, v in hist.items()))
