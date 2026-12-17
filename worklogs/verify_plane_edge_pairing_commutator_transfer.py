"""Check the plane edge-pair sum and the registered flag transfer."""
from itertools import permutations, product
from math import gcd

from regina import engine as regina

from verify_growing_common_power_roots import compose, cycles, inverse
from verify_page_block_decoder import barycentric_rows
from verify_planar_anchor_schreier_lifts import connected_planar, orbit, relative
from verify_tree_shore_positive_cycles import native_table
from verify_transversal_conjugate_neighbourhoods import direct_sum
from verify_zero_cost_page_joins import join_sites, swap_outputs


def sphere(rows):
    identity, a, b, x = rows
    assert identity == tuple(range(len(a)))
    return native_table(a, relative(x, b), x).isSphere()


def edge_pairings(c):
    edges = [tuple(z) for z in cycles(c)]
    h = list(range(len(c)))

    def rec(todo):
        if not todo:
            yield tuple(h)
            return
        p, q = todo[0]
        for k, other in enumerate(todo[1:], start=1):
            for r, s in (other, other[::-1]):
                h[p], h[q], h[r], h[s] = r, s, p, q
                yield from rec(todo[1:k] + todo[k + 1:])

    return rec(edges)


def edge_group(a, c, h):
    edges = {i: k for k, edge in enumerate(cycles(c)) for i in edge}
    ai = inverse(a)
    krow = compose(h, compose(a, compose(h, ai)))
    group = regina.GroupPresentation(len(c) // 2 - 1)
    for circuit in cycles(krow):
        word = regina.GroupExpression()
        for i in circuit:
            for dart, sign in ((i, -1), (ai[i], 1)):
                e = edges[dart]
                if e:
                    word.addTermLast(e - 1, sign)
        group.addRelation(word)
    group.simplify()
    return group


def half_group(a, c, h):
    labels = {}
    for i in range(len(c)):
        if i not in labels:
            name = 1 + len(labels) // 4
            labels[i] = labels[c[i]] = name
            labels[h[i]] = labels[c[h[i]]] = -name
    ai = inverse(a)
    krow = compose(h, compose(a, compose(h, ai)))
    group = regina.GroupPresentation(len(c) // 4)
    seen = set()
    occurrences = [0] * (len(c) // 4)
    for circuit in cycles(krow):
        if circuit[0] in seen:
            continue
        mate = tuple(h[i] for i in reversed(circuit))
        assert all(krow[i] == j for i, j in zip(mate, mate[1:] + mate[:1]))
        seen.update(mate)
        raw = tuple(x for i in circuit for x in (-labels[i], labels[ai[i]]))
        opposite = tuple(x for i in mate for x in (-labels[i], labels[ai[i]]))
        reverse = tuple(-x for x in reversed(raw))
        assert any(opposite == reverse[j:] + reverse[:j] for j in range(len(raw)))
        word = regina.GroupExpression()
        for x in raw:
            occurrences[abs(x)-1] += 1
            word.addTermLast(abs(x)-1, 1 if x > 0 else -1)
        group.addRelation(word)
    assert all(n == 4 for n in occurrences)
    group.simplify()
    return group


def certified_c2(group):
    if group.countGenerators() != 1:
        return False
    exponent_gcd = 0
    for i in range(group.countRelations()):
        word = group.relation(i)
        exponent_gcd = gcd(exponent_gcd, sum(t.exponent for t in word.terms()))
    return exponent_gcd == 2


def check_transfer(j, s, d, gamma, flagged=False):
    n = len(j)
    identity = tuple(range(n))
    b = compose(gamma, compose(d, inverse(gamma)))
    swap = list(range(2*n))
    partner = n + gamma[0]
    swap[0], swap[partner] = partner, 0
    a = compose(direct_sum(inverse(s), inverse(b)), tuple(swap))
    second_j = compose(gamma, compose(j, inverse(gamma)))
    c = direct_sum(j, second_j)
    h = tuple(n + i for i in gamma) + inverse(gamma)
    dst_id = tuple(range(2*n))
    x = compose(a, compose(h, compose(inverse(a), h)))
    w = relative(s, d)
    assert x == direct_sum(w, compose(gamma, compose(inverse(w), inverse(gamma))))
    assert compose(c, h) == compose(h, c) and compose(h, h) == dst_id
    assert all(h[i] not in (i, c[i]) for i in dst_id)
    rows = dst_id, a, compose(a, c), x
    assert connected_planar(rows[:3])
    wanted = sphere((identity, j, s, d))
    assert sphere(rows) == wanted
    group = edge_group(a, c, h)
    small = half_group(a, c, h)
    assert certified_c2(small) == wanted
    if wanted:
        assert group.countGenerators() == 0
    elif not flagged:
        assert not group.abelianisation().isTrivial()
    if flagged:
        assert compose(x, x) == dst_id
        assert max(len(orbit(i, (a, h))) for i in dst_id) <= 12
        assert max(map(len, cycles(a))) <= 12
    return wanted


def check_flag(tri):
    rows, _ = barycentric_rows(tri, 17)
    for page in (2, 3):
        while options := join_sites(rows, page):
            i = min(options)
            k = rows[page].index(rows[5 - page][i])
            rows = tuple(swap_outputs(row, i, k) if q == page else row for q, row in enumerate(rows))
    ident, j, s, d = rows
    assert check_transfer(j, s, d, ident[::-1], flagged=True) == tri.isSphere()


def census(n):
    ident = tuple(range(n))
    c = tuple(i ^ 1 for i in ident)
    seen, counts = set(), []
    hs = tuple(edge_pairings(c))
    generators = []
    for i in range(0, n, 2):
        g = list(ident)
        g[i], g[i+1] = g[i+1], g[i]
        generators.append(tuple(g))
        if i + 2 < n:
            g = list(ident)
            g[i:i+4] = (i+2, i+3, i, i+1)
            generators.append(tuple(g))
    for a in permutations(ident):
        if a in seen or not connected_planar((ident, c, a)):
            continue
        todo = [a]
        seen.add(a)
        for rot in todo:
            for g in generators:
                other = compose(g, compose(rot, g))
                if other not in seen:
                    seen.add(other)
                    todo.append(other)
        hits = 0
        for h in hs:
            x = compose(a, compose(h, compose(inverse(a), h)))
            good = sphere((ident, a, compose(a, c), x))
            group = edge_group(a, c, h)
            assert certified_c2(half_group(a, c, h)) == good
            if good:
                assert group.countGenerators() == 0
            else:
                assert not group.abelianisation().isTrivial()
            hits += good
        counts.append(hits)
    print("darts, plane maps, candidates per map, max passing", n, len(counts), len(hs), max(counts), flush=True)


if __name__ == "__main__":
    for n in (2, 4):
        ident = tuple(range(n))
        j = tuple(i ^ 1 for i in ident)
        maps = [p for p in permutations(ident) if connected_planar((ident, j, p))]
        total = positives = 0
        for s, d in product(maps, repeat=2):
            positives += check_transfer(j, s, d, ident[::-1])
            total += 1
        print("two-map transfers", n, total, positives, flush=True)
    for n in (4, 8):
        census(n)
    for sig in ("bkaagj", "dLQbcbchxcb", "dLQabccbcsw"):
        check_flag(regina.Triangulation3.fromIsoSig(sig))
    print("flag transfers and orbit bounds checked on three inputs", flush=True)
