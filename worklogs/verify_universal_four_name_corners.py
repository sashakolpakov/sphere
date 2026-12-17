"""Compare the original flag-corner formula and disjoint joining trees at every reference."""

from collections import Counter
from itertools import combinations

from regina import engine as regina

from verify_growing_common_power_roots import compose, cycles, inverse, orbit_names
from verify_page_block_decoder import barycentric_rows


def forest(candidates, endpoints):
    parent = {}

    def root(x):
        parent.setdefault(x, x)
        while x != parent[x]:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    chosen = []
    for i in candidates:
        a, b = map(root, endpoints[i])
        if a != b:
            parent[a] = b
            chosen.append(i)
    return chosen


def check(tri, ref):
    raw, _ = barycentric_rows(tri, 41)
    row = dict(zip((0, 2, 1, 3), raw))
    mate = (2, 3, 0, 1)[ref]
    anchor = inverse(row[ref])
    j = compose(anchor, row[mate])
    s, d = (compose(anchor, row[p]) for p in range(4) if p not in (ref, mate))
    tau = compose(inverse(s), d)
    pairs = [z for z in cycles(tau) if len(z) == 2]
    n, v, e = tri.size(), tri.countVertices(), tri.countEdges()
    assert len(pairs) == 6*n
    m = sum(tet.adjacentTetrahedron(face).index() == tet.index()
            for tet in tri.tetrahedra() for face in range(4)) // 2
    m1 = sum(edge.degree() == 1 for edge in tri.edges())
    host = orbit_names(s, d)
    blocks = [host[i] for i, _ in pairs]
    assert len(set(blocks)) == (v, e, 2*n, n)[mate]
    site = lambda i: min(i, j[i])
    good = [len({site(i), site(k), site(s[i]), site(s[k])}) == 4 for i, k in pairs]
    standard = ref in (0, 2)
    assert sum(good) == 6*n-m-(m1 if standard else 0)
    first, second = orbit_names(j, s), orbit_names(j, d)
    edges1 = [(first[i], first[k]) for i, k in pairs]
    edges2 = [(second[i], second[k]) for i, k in pairs]
    all_sites = list(range(6*n))
    chosen1 = set(forest(all_sites, edges1))
    if standard:
        # The geometric triangle hosts are always the rank-zero reference ones.
        triangle = orbit_names(raw[2], raw[3])
        excluded_faces = {triangle[pairs[i][0]] for i in chosen1}
        available = [i for i in all_sites if triangle[pairs[i][0]] not in excluded_faces]
    else:
        available = [i for i in all_sites if i not in chosen1]
    chosen2 = set(forest(sorted(available, key=lambda i: not good[i]), edges2))
    assert len(chosen1) == len(set(first.values())) - 1
    assert len(chosen2) == len(set(second.values())) - 1
    removed = chosen1 | chosen2
    assert len(removed) == n+e-2
    left = Counter(blocks[i] for i in all_sites if good[i] and i not in removed)
    q, surplus = sum(left.values()), sum(k-1 for k in left.values())
    assert q >= 4*n-v+2-m
    if standard:
        assert q == 4*n-v+2-m
    if m == 0:
        assert q == 4*n-v+2
        if ref == 0:
            assert surplus == 2*n-v+2
    if v == 1 and n > 1:
        assert surplus >= n+1
    assert surplus >= n-m-4
    if n == 1:
        # Direct joint forest optimization for both sides of the matroid formula.
        quotas = Counter(blocks[i] for i in all_sites if good[i])
        quotas = {z: max(0, t-1) for z, t in quotas.items()}
        maximum = optimum = 0
        for k in range(len(all_sites)+1):
            for pick in combinations(all_sites, k):
                legal = False
                for r in range(k+1):
                    for p in combinations(pick, r):
                        rest = set(pick)-set(p)
                        if len(forest(p, edges1)) == r and len(forest(rest, edges2)) == k-r:
                            legal = True
                            break
                    if legal:
                        break
                if legal:
                    used = Counter(blocks[i] for i in pick if good[i])
                    credit = sum(min(z, quotas[b]) for b, z in used.items())
                    if credit == len(pick):
                        maximum = max(maximum, k)
                    if k == len(removed):
                        optimum = max(optimum, credit)
        assert maximum == optimum
    return q, surplus


if __name__ == '__main__':
    examples = [regina.Triangulation3.fromIsoSig(s) for s in ('bkaagj', 'dLQbcbchxcb', 'dLQabccbcsw')]
    examples += [regina.Example3.simplicialSphere(), regina.Example3.lens(5, 2), regina.Example3.threeTorus()]
    for tri in examples:
        print(f'N={tri.size()} V={tri.countVertices()} (q,s) by reference={[check(tri, r) for r in range(4)]}')
