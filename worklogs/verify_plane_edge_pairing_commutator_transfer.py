"""Check the plane edge-pair sum and the registered flag transfer."""
from itertools import permutations, product
from math import comb, gcd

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


def check_simple_rank(a, c, h, unknown_graph=False):
    n = len(a)
    rot = cycles(a)
    vertex = {i: v for v, part in enumerate(rot) for i in part}
    bundles = {}
    loop_darts = set()
    simple_edges = set()
    for i in range(n):
        u, v = vertex[i], vertex[c[i]]
        if u == v:
            name = (u, v, i)
            loop_darts.add(i)
        else:
            name = (u, v)
            simple_edges.add(tuple(sorted((u, v))))
        bundles.setdefault(name, []).append(i)
    components = {frozenset(orbit(i, (a, c))) for i in range(n)}
    rank = len(simple_edges) + len(components) - len(rot)
    for u, part in enumerate(rot):
        for v in {vertex[c[i]] for i in part}:
            source = [i for i in part if vertex[c[i]] == v]
            target = [i for i in rot[v] if vertex[c[i]] == u]
            image = [c[i] for i in source]
            if not unknown_graph and u == v:
                continue  # Loops of the fixed planar map are separately recorded.
            expected = target if unknown_graph else target[::-1]
            assert any(image == expected[t:] + expected[:t] for t in range(len(expected)))
    local = {frozenset(orbit(i, (a, h))) for i in range(n)}
    half = {i: sites for sites in bundles.values() for i in sites}
    # Components of the half-bundle graph, expanded to their dart sets.
    ports = set()
    remaining = set(range(n))
    while remaining:
        todo = [min(remaining)]
        reached = set(todo)
        for i in todo:
            for j in (*half[i], h[i]):
                if j not in reached:
                    reached.add(j)
                    todo.append(j)
        ports.add(frozenset(reached))
        remaining -= reached
    exchanged = stationary = 0
    for port in ports:
        mate = frozenset(c[i] for i in port)
        assert mate in ports
        if port & loop_darts:
            assert any(port | mate <= comp for comp in local)
        elif mate == port:
            stationary += 1
        else:
            exchanged += 1
    pairs = exchanged // 2
    assert exchanged % 2 == 0
    assert len(local) - 1 <= pairs <= len(local) + rank - stationary
    return pairs - len(local) + 1, rank


def check_transfer(j, s, d, gamma, flagged=False, homology_sphere=False):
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
    if homology_sphere:
        assert small.abelianisation().isZn(2)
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
    assert check_transfer(j, s, d, ident[::-1], flagged=True,
                          homology_sphere=tri.homology().isTrivial()) == tri.isSphere()


def rooted_rotation(a, root):
    # Give the next unseen dart and its reverse the next two names.
    names = {root: 0, root ^ 1: 1}
    todo = [root, root ^ 1]
    row = []
    for i in todo:
        nxt = a[i]
        if nxt not in names:
            names[nxt] = len(todo)
            names[nxt ^ 1] = len(todo) + 1
            todo.extend((nxt, nxt ^ 1))
        row.append(names[nxt])
    return tuple(row)


def insert_an_edge(a):
    n = len(a)
    for i in range(n):
        # Insert a pendant edge in the indicated corner.
        b = list(a) + [a[i], n + 1]
        b[i] = n
        yield tuple(b)
        for j in range(i, n):
            b = list(a) + [a[i], a[j]]
            if i == j:
                b[i], b[n] = n, n + 1
            else:
                b[i], b[j] = n, n + 1
            yield tuple(b)


def small_plane_maps(limit):
    shapes = {(0, 1), (1, 0)}
    for edges in range(2, limit + 1):
        n = 2 * edges
        following = set()
        for rotation in shapes:
            for a in insert_an_edge(rotation):
                faces = cycles(tuple(a[i ^ 1] for i in range(n)))
                if len(cycles(a)) + len(faces) == edges + 2:
                    following.add(min(rooted_rotation(a, i) for i in range(n)))
        shapes = following
        roots = sum(len({rooted_rotation(a, i) for i in range(n)}) for a in shapes)
        assert roots == 2 * 3**edges * comb(2 * edges, edges) // ((edges + 1) * (edges + 2))
        if edges % 2 == 0:
            yield n, shapes


def census(n, shapes):
    ident = tuple(range(n))
    c = tuple(i ^ 1 for i in ident)
    hs = tuple(edge_pairings(c))
    hits_per_map = []
    for a in shapes:
        ai = inverse(a)
        b = compose(a, c)
        hits = 0
        for h in hs:
            x = compose(a, compose(h, compose(ai, h)))
            good = sphere((ident, a, b, x))
            group = half_group(a, c, h)
            if good:
                assert certified_c2(group)
                check_simple_rank(a, c, h)
                check_simple_rank(b, c, h)
                check_simple_rank(a, h, c, unknown_graph=True)
                check_simple_rank(b, h, c, unknown_graph=True)
            else:
                assert not group.abelianisation().isZn(2)
            if n <= 8:
                original = edge_group(a, c, h)
                if good:
                    assert original.countGenerators() == 0
                else:
                    assert not original.abelianisation().isTrivial()
            hits += good
        hits_per_map.append(hits)
    print("darts, maps, candidates per map, total passing, max passing",
          n, len(shapes), len(hs), sum(hits_per_map), max(hits_per_map), flush=True)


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
    for n, shapes in small_plane_maps(6):
        census(n, shapes)
    for sig in ("bkaagj", "dLQbcbchxcb", "dLQabccbcsw"):
        check_flag(regina.Triangulation3.fromIsoSig(sig))
    check_flag(regina.Example3.poincare())
    print("flag transfers and orbit bounds checked on four inputs, including the Poincaré sphere", flush=True)
