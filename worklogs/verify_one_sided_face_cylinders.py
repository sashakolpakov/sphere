"""Check the exterior component presentations of a two-port cubic example.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_one_sided_face_cylinders.py
"""
from itertools import combinations

from verify_two_planar_modular_actions import get_rows, inverse, multiply, orbit_labels, orbits, regina, square_presentation


def exterior_groups(plus, minus, u, faces):
    d = len(u)
    a = orbit_labels(orbits(range(d), u, plus), d)
    b = orbit_labels(orbits(range(d), u, minus), d)
    f = orbit_labels(orbits(range(d), u), d)
    parent = {}

    def root(v):
        parent.setdefault(v, v)
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    chords = []
    for i in set(f) - faces:
        x, y = root(a[i]), root(d + b[i])
        if x == y:
            chords.append(i)
        else:
            parent[x] = y
    components = {root(v) for v in parent}
    groups = {}
    for vertex in components:
        names = {j: n for n, j in enumerate(i for i in chords if root(a[i]) == vertex)}
        gp = regina.GroupPresentation(len(names))
        for orbit in orbits(range(d), plus, minus):
            i = orbit[0]
            if root(a[i]) != vertex or any(j in faces for j in orbit):
                continue
            rel = regina.GroupExpression()
            for n, j in enumerate((i, plus[i], minus[plus[i]], minus[i])):
                if f[j] in names:
                    rel.addTermLast(names[f[j]], (-1) ** n)
            gp.addRelation(rel)
        gp.simplify()
        assert gp.countGenerators() == 0
        groups[vertex] = (len(names), sum(root(a[i]) == vertex for i in range(d)))
    return groups, [root(j) for j in a]


def example():
    tri = regina.Triangulation3.fromIsoSig("ivLAPQcdefgehghhovaabaovb")
    x, plus, h = get_rows(tri)
    minus = multiply(h, plus)
    u = multiply(inverse(x), plus)
    v = multiply(h, multiply(u, h))
    d = len(u)
    patches = orbits(range(d), u, h)
    for first, second in combinations(patches, 2):
        marked = set(first) | set(second)
        if any(plus[j] in marked for j in marked):
            continue
        u_inverse = inverse(u)
        r = tuple(u_inverse[v[i]] for i in range(d))
        edge = orbit_labels(orbits(range(d), u), d)
        for i in marked:
            k = u[plus[u[i]]]
            assert h[k] == u[plus[u[r[i]]]]
            assert len({k, plus[k], h[k], minus[k]}) == 4
            assert {k, plus[k], h[k], minus[k]}.isdisjoint(marked)
            assert [edge[j] for j in (k, plus[k], h[k], minus[k])] == [
                edge[plus[j]] for j in (u[i], i, u[r[i]], r[i])
            ]
        groups, comp = exterior_groups(plus, minus, u, marked)
        ports = orbits(sorted(marked), u, v)
        node = [comp[p[0]] for p in ports]
        assert all({comp[i] for i in p} == {n} for p, n in zip(ports, node))
        print(d, [len(p) for p in ports], sorted((node.count(n), groups[n]) for n in groups))
        return u, v, h, plus, minus, marked, ports, comp
    raise AssertionError("No pair of separate interfaces")


def swap_isomorphism(source, target, u, v):
    """Identify a port with a dual one by propagating a single dart image."""
    for start in target:
        queue = [source[0]]
        match = {source[0]: start}
        valid = True
        for i in queue:
            for row, other in ((u, v), (v, u)):
                j, k = row[i], other[match[i]]
                if j in match:
                    if match[j] != k:
                        valid = False
                        break
                else:
                    match[j] = k
                    queue.append(j)
            if not valid:
                break
        if valid and len(match) == len(set(match.values())) == len(source) == len(target):
            return match
    raise AssertionError("Incompatible ends")


def assemble(data, length):
    u, v, h, plus, minus, marked, ports, comp = data
    counts = {j: sum(comp[p[0]] == j for p in ports) for j in set(comp)}
    cap = next(j for j, n in counts.items() if n == 1)
    middle = next(j for j, n in counts.items() if n == 2)
    blocks = [(cap, False)] + [(middle, bool(i % 2)) for i in range(length)]
    blocks.append((cap, bool((length-1) % 2)))

    bank_data = []
    labels = {}
    registered = {}
    for b, (node, reverse) in enumerate(blocks):
        pos, neg = (minus, plus) if reverse else (plus, minus)
        def plus_component(i):
            return comp[h[i]] if reverse and i in marked else comp[i]
        local = [i for i in range(len(u)) if plus_component(i) == node]
        for i in local:
            labels[b, i] = len(labels)
            if i not in marked:
                registered[b, i] = b, i
        ends = [p for p in ports if plus_component(p[0]) == node]
        bank_data.append((pos, neg, local, ends))
    for i in range(len(blocks)-1):
        left = bank_data[i][3][-1]
        right = bank_data[i+1][3][0]
        for a, b in swap_isomorphism(left, right, u, v).items():
            registered[i, a] = i+1, h[b]
            registered[i+1, b] = i, h[a]

    inv_reg = {v: k for k, v in registered.items()}
    assert len(labels) == len(registered) == len(inv_reg)
    p, m, shared = [], [], []
    for (b, i) in labels:
        c, j = registered[b, i]
        p.append(labels[b, bank_data[b][0][i]])
        m.append(labels[inv_reg[c, bank_data[c][1][j]]])
        assert registered[b, u[i]] == (c, u[j])
        shared.append(labels[b, u[i]])
    d = len(p)
    hs = multiply(p, m)
    assert multiply(m, p) == hs
    assert all(len(o) == 4 for o in orbits(range(d), p, m))
    assert len(orbits(range(d), p, m, shared)) == 1
    fs = orbit_labels(orbits(range(d), shared), d)
    nodes = []
    for reversal in (p, m):
        cubic = multiply(reversal, inverse(shared))
        assert {len(o) for o in orbits(range(d), cubic)} == {3}
        banks = orbits(range(d), shared, reversal)
        assert all(len({fs[i] for i in node}) == len(node) // 6 + 2 for node in banks)
        nodes.append(orbit_labels(banks, d))
    gp = square_presentation(p, m, *nodes, fs)
    gp.simplify()
    assert gp.countGenerators() == 0
    assert d == 144 * length + 240
    return d


if __name__ == "__main__":
    data = example()
    for size in range(1, 7):
        print("Two-port pieces, degree:", size, assemble(data, size))
