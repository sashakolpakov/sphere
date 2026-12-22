"""Construct both trees with involutive B and C of local degrees two and three."""

from verify_pure_square_trees import (
    Forest,
    address,
    assignment,
    chart,
    cycles,
    expand,
    flag_matchings,
    inverse,
    product,
    regina,
    residues,
    transports,
    word_group,
)


def construct(rows):
    m = len(rows[0])
    b, c = transports(rows)
    names = residues(rows)
    d, _, u, g, o = chart(b, c)
    ordinary = assignment(names)
    # Move each black witness across a and exchange the tree edge at its face.
    ac = {names["AC"][k] for role, k in ordinary if role == 7}
    out = [(5, k) for role, k in ordinary if role == 4]
    # Place the AB requests at distinct ad circuits, which also carry 26.
    circuit = {v: j for j, row in enumerate(cycles(d)) for v in row}
    slots = {}
    for k in range(m):
        slots.setdefault(names["AB"][k], []).append((circuit[address(23, k, m)], k))
    assert all(len(choices) == 3 for choices in slots.values())
    selected = {}

    def place(label, visited):
        for j, k in slots[label]:
            if j in visited:
                continue
            visited.add(j)
            if j not in selected or place(selected[j][0], visited):
                selected[j] = label, k
                return True
        return False

    for label in slots:
        assert place(label, set())
    out.extend((23, k) for _, k in selected.values())
    for role, k in ordinary:
        if role == 24:
            t = m + rows[0][k]
            assert names["C"][k] == names["C"][t] and names["BD"][k] == names["BD"][t]
            assert names["AC"][k] not in ac
            ac.remove(names["AC"][t])
            ac.add(names["AC"][k])
            out.append((26, t))
        elif role == 26:
            out.append((26, k))
    assigned = {}

    def choose(label, visited):
        if label in visited:
            return False
        visited.add(label)
        for j, x in enumerate(names[label[0]][:m]):
            if x == label and (j not in assigned or choose(assigned[j], visited)):
                assigned[j] = label
                return True
        return False

    for label in sorted(set(names["CD"]) | ac):
        assert choose(label, set())
    out.extend((11 if s[0] == "CD" else 8, k) for k, s in assigned.items())
    witnesses = [k for role, k in out if role == 26]
    assert len({names["C"][k] for k in witnesses}) == len(witnesses)
    assert len({circuit[address(26, k, m)] for k in witnesses}) == len(witnesses)
    by_ad = {}
    for k in range(m):
        by_ad.setdefault(circuit[address(26, k, m)], []).append(names["C"][m + k])
    assert all(len(pair) == 2 and pair[0] == pair[1] for pair in by_ad.values())
    assert selected.keys() <= by_ad.keys()
    assert len(out) == len(set(out)) == o - 1
    a0, a1 = Forest(), Forest()
    pins = []
    for role, k in out:
        i = address(role, k, m)
        assert a0.add(u[i], u[d[i]])
        assert a1.add(g[i], g[d[i]])
        pins.append((i, False))
    bb, cc = expand(b, c, pins, d)
    dd, zz, _, _, q = chart(bb, cc)
    yy = product(dd, inverse(cc))
    assert q == 1 and product(bb, bb) == tuple(range(len(bb)))
    assert all(len(t) in (2, 3) for t in cycles(zz))
    assert all(len(t) in (12, 13, 14, 15, 16, 18, 19, 20) for t in cycles(dd))
    assert dd == product(bb, zz)
    assert product(product(bb, yy), bb) == product(product(zz, bb), inverse(zz))
    group = word_group(len(dd), dd, zz)
    assert group.countGenerators() == 0
    pairs = [(i, j) for i, j in enumerate(bb) if i < j]
    a = {
        t: (k, sign) for k, (i, j) in enumerate(pairs) for t, sign in ((i, 1), (j, -1))
    }
    small = regina.GroupPresentation(len(pairs))
    for i, j in pairs:
        row = regina.GroupExpression()
        for t, sign in ((i, 1), (zz[j], 1), (zz[i], -1)):
            if t in a:
                v, e = a[t]
                row.addTermLast(v, e * sign)
        small.addRelation(row)
    small.simplify()
    assert small.countGenerators() == 0
    return bb, yy, zz, sum(role == 24 for role, _ in ordinary), len(pairs)


def solve(rows):
    bb, _, _, moved, count = construct(rows)
    return len(bb), moved, count


if __name__ == "__main__":
    for sph in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        r = flag_matchings(sph)
        rows = (tuple(range(len(r[0]))), *r)
        for order in [(3, 0, 2, 1)]:
            t = tuple(rows[i] for i in order)
            print(sph.size(), order, solve(t), flush=True)
