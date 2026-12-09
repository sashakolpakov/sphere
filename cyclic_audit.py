"""Check cyclic unrooting via deck quotients independently of the link test."""

import sys
from collections import Counter
from fractions import Fraction

from face_pairing_census import (
    count_cycles,
    dual_pairing_reps,
    even,
    gluings,
    link_perms,
    triangulation_code,
)
from marked_cosets import orbit_list


def automorphisms(g):
    n = len(g) // 4
    darts = [(t, v, f) for t in range(n) for v in range(4) for f in range(4) if v != f]
    ind = {x: i for i, x in enumerate(darts)}
    for root in range(n):
        for initial in even:
            loc = {0: (root, initial)}
            agenda = [0]
            okay = True
            for t in agenda:
                u, s = loc[t]
                for i in range(4):
                    a, p = g[4 * t + i]
                    b, q = g[4 * u + s[i]]
                    y = tuple(q[s[p.index(j)]] for j in range(4))
                    if a in loc:
                        if loc[a] != (b, y):
                            okay = False
                            break
                    else:
                        loc[a] = (b, y)
                        agenda.append(a)
                if not okay:
                    break
            if okay and len({x for x, s in loc.values()}) == n:
                yield [ind[loc[t][0], loc[t][1][v], loc[t][1][f]] for t, v, f in darts]


def test_quotient(r, t, aut):
    blocks = orbit_list(aut)
    ell = len(blocks[0])
    assert all(len(o) == ell for o in blocks)
    idx = {x: i for i, o in enumerate(blocks) for x in o}
    rq = [idx[r[o[0]]] for o in blocks]
    tq = [idx[t[o[0]]] for o in blocks]
    p = [r[y] for y in t]
    pq = [rq[y] for y in tq]
    assert all(idx[r[x]] == rq[idx[x]] and idx[t[x]] == tq[idx[x]] for x in idx)
    P = orbit_list(rq, tq)
    cusps = orbit_list(pq)
    for comp in P:
        mark2 = [x for x in comp if tq[x] == x]
        mark3 = [x for x in comp if rq[x] == x]
        local = [c for c in cusps if c[0] in comp]
        g12 = 12 + len(comp) - 3 * len(mark2) - 4 * len(mark3) - 6 * len(local)
        assert g12 % 12 == 0 and g12 >= 0
        if g12:
            return ell, False
        branched = 0
        for f, marks in [(t, mark2), (r, mark3)]:
            branched += sum(f[blocks[i][0]] != blocks[i][0] for i in marks)
        for c in local:
            x = blocks[c[0]][0]
            y = x
            for _ in c:
                y = p[y]
            assert idx[x] == idx[y]
            branched += int(y != x)
        if branched not in (0, 2):
            return ell, False
    return ell, True


def run(n):
    seen = set()
    epi = Counter()
    tested = 0
    structure = Counter()
    for pairs in dual_pairing_reps(n):
        for g in gluings(n, pairs):
            code = triangulation_code(g, False)
            if code in seen:
                continue
            seen.add(code)
            r, t = link_perms(g)
            cusps = count_cycles([r[y] for y in t])
            v = len(orbit_list(r, t))
            good = cusps == 2 * (v + n)
            auts = list(automorphisms(g))
            orders = Counter()
            for h in auts:
                ell, branch_good = test_quotient(r, t, h)
                tested += 1
                assert branch_good == good
                if good:
                    orders[ell] += 1
                    epi[ell] += Fraction(12 * n, len(auts))
            if good:
                structure[v, tuple(sorted(orders.items()))] += 1
    assert all(x.denominator == 1 for x in epi.values())
    print(
        n,
        tested,
        len(seen),
        sorted((l, int(k)) for l, k in epi.items()),
        sum(epi.values()) / (12 * n),
        flush=True,
    )
    if n == 1:
        print("N1 auts: ", structure, flush=True)


if __name__ == "__main__":
    for n in map(int, sys.argv[1:] or [1, 2, 3]):
        run(n)
