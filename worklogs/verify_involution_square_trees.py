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
    out = [({4: 5, 13: 23}[role], k) for role, k in ordinary if role in (4, 13)]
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
    assert all(len(t) in (12, 13, 14, 15, 16, 18, 19, 20, 21) for t in cycles(dd))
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
