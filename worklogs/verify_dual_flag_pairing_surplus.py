"""Recover the old directed edges and vertex orbits from the dual edge-pairing chart."""

from itertools import combinations
from random import Random

from regina import engine as regina

from verify_growing_common_power_roots import compose, cycles, inverse, orbit_names
from verify_page_block_decoder import barycentric_rows
from verify_transversal_conjugate_neighbourhoods import direct_sum
from verify_zero_cost_page_joins import join_sites, swap_outputs


def buckets(names):
    groups = {}
    for i, name in enumerate(names):
        groups.setdefault(name, set()).add(i)
    return groups.values()


def orbit_parts(a, h):
    names = orbit_names(a, h)
    return set(map(frozenset, buckets(names[i] for i in range(len(a)))))


def cyclic_word(word):
    word = tuple(word)
    inv = tuple(-j for j in reversed(word))
    return min(z[t:] + z[:t] for z in (word, inv) for t in range(len(z)))


def audit(tri, seed):
    old, _ = barycentric_rows(tri, seed)
    _, j, s0, d0 = old
    n = len(j)
    rows = old
    rng = Random(seed)
    for page in rng.sample((2, 3), 2):
        while available := join_sites(rows, page):
            v = rng.choice(sorted(available))
            w = rows[page].index(rows[5-page][v])
            rows = tuple(swap_outputs(row, v, w) if index == page else row
                         for index, row in enumerate(rows))
    _, _, s, d = rows
    h = tuple((i+n) % (2*n) for i in range(2*n))
    t = rng.randrange(n)
    transposition = list(range(2*n))
    transposition[t], transposition[t+n] = t+n, t
    a = compose(direct_sum(inverse(s), inverse(d)), transposition)
    c = direct_sum(j, j)
    dual = compose(a, c)
    host = orbit_parts(dual, h)
    old_vertices = orbit_parts(compose(j, s0), compose(j, d0))
    assert len(host) == tri.countVertices()
    assert host == {frozenset(i+offset for i in block for offset in (0, n)) for block in old_vertices}

    vertex = {i: z[0] for z in cycles(dual) for i in z}
    bundle = [(vertex[i], vertex[c[i]]) for i in range(2*n)]
    assert all(s != t for s, t in bundle)
    bundles = set(bundle)
    at = {b: set() for b in bundles}
    for i, b in enumerate(bundle):
        at[b].add(bundle[h[i]])
    star = {}
    for i in range(2*n):
        b = bundle[i]
        if b in star:
            continue
        star[b] = b
        queue = [b]
        for old_b in queue:
            for other in at[old_b]:
                if other not in star:
                    star[other] = b
                    queue.append(other)
    labels = [star[b] for b in bundle]
    stars = set(map(frozenset, buckets(labels)))
    old_dirs = set(map(frozenset, cycles(compose(inverse(d0), j))))
    assert len(stars) == 2*tri.countEdges()
    assert stars == {frozenset(i+t for i in group for t in (0,n)) for group in old_dirs}
    index = {}
    count = 0
    for i, name in enumerate(labels):
        if name not in index:
            mate = labels[c[i]]
            assert name != mate
            count += 1
            index[name] = count
            index[mate] = -count
    assert count == tri.countEdges()
    assert count - len(host) + 1 == tri.size()+1

    # Project every simple triangle in the final graph to the signed edge stars.
    directed = {edge: index[star[edge]] for edge in bundles}
    old_triangles = {cyclic_word(index[labels[i]] for i in z) for z in cycles(inverse(s0))}
    final_triangles = set()
    neighbours = {}
    for u, v in bundles:
        neighbours.setdefault(u, set()).add(v)
    for u, targets in neighbours.items():
        for v,w in combinations(targets, 2):
            if u < min(v,w) and (v,w) in directed:
                final_triangles.add(cyclic_word((directed[u,v], directed[v,w], directed[w,u])))
    assert final_triangles == old_triangles
    group = regina.GroupPresentation(count)
    for triangle in final_triangles:
        word = regina.GroupExpression()
        for x in triangle:
            word.addTermLast(abs(x)-1, 1 if x>0 else -1)
        group.addRelation(word)
    actual = group.abelianisation()
    expected = tri.homology()
    assert actual.rank() == expected.rank() + tri.countVertices()-1
    assert actual.countInvariantFactors() == expected.countInvariantFactors()
    assert all(actual.invariantFactor(i) == expected.invariantFactor(i)
               for i in range(expected.countInvariantFactors()))


if __name__ == "__main__":
    examples = [regina.Triangulation3.fromIsoSig(sig) for sig in ("bkaagj", "dLQbcbchxcb", "dLQabccbcsw")]
    examples += [regina.Example3.simplicialSphere(), regina.Example3.lens(5, 2), regina.Example3.threeTorus()]
    for tri in examples:
        for seed in (0, 17, 52, 103, 419):
            audit(tri, seed)
        print(f"N={tri.size()} V={tri.countVertices()} E={tri.countEdges()} H1={tri.homology()} registrations={tri.size()+1}")
