"""Check bounded alternating paths in the matching version of the mother."""

from collections import defaultdict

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
from verify_visible_component_pins import orbit_labels


def stretch(rows):
    _b, c = transports(rows)
    m = len(rows[0])
    c = list(c)
    ci = inverse(c)
    candidates = {}
    for k in range(m):
        last = address(11, k, m)
        start = len(c)
        c.extend([0] * 12)
        c[ci[last]], c[start + 11] = start + 11, c[last]
        for j in range(6):
            p = start + 2 * j
            q = last if j == 0 else p - 1
            c[p], c[q] = q, p
        candidates[last] = k
        candidates[start + 5] = k
    return tuple(i ^ 1 for i in range(len(c))), tuple(c), candidates


def choose_cuts(b, z, candidates, names):
    v = product(z, product(b, inverse(z)))
    comps, n = orbit_labels(b, v)
    edges = defaultdict(list)
    for i, k in candidates.items():
        x = z[i]
        edges[comps[x]].append((x, i, names["CD"][k]))
    windows = []
    for h in range(n):
        part = edges[h]
        x = part[0][0]
        pos = {}
        while x not in pos:
            pos[x] = len(pos)
            x = v[x]
            pos[x] = len(pos)
            x = b[x]
        assert all(e[0] in pos for e in part)
        part.sort(key=lambda e: pos[e[0]])
        assert len(pos) in (20 * len(part), 22 * len(part))
        assert len(part) % 4 == 0
        windows.extend(part[j : j + 4] for j in range(0, len(part), 4))
    assert len(windows) == len(set(names["CD"]))
    seen = {}

    def assign(k, used):
        for _, i, s in windows[k]:
            if s in used:
                continue
            used.add(s)
            if s not in seen or assign(seen[s][0], used):
                seen[s] = (k, i)
                return True
        return False

    for j in range(len(windows)):
        assert assign(j, set())
    return [i for j, i in seen.values()]


def solve(rows):
    m = len(rows[0])
    b, c, sites = stretch(rows)
    names = residues(rows)
    d, z, u, g, o = chart(b, c)
    ordinary = assignment(names)
    ac = {names["AC"][k] for role, k in ordinary if role == 7}
    out = [
        address({4: 5, 13: 23}[role], k, m) for role, k in ordinary if role in (4, 13)
    ]
    for role, k in ordinary:
        if role == 24:
            t = m + rows[0][k]
            ac.remove(names["AC"][t])
            ac.add(names["AC"][k])
            out.append(address(26, t, m))
        elif role == 26:
            out.append(address(26, k, m))
    out.extend(30 * m + 12 * names["AC"].index(v) + 8 for v in sorted(ac))
    out.extend(choose_cuts(b, z, sites, names))
    assert len(out) == len(set(out)) == o - 1
    first, second = Forest(), Forest()
    for i in out:
        assert first.add(u[i], u[d[i]])
        assert second.add(g[i], g[d[i]])
    bb, cc = expand(b, c, [(i, False) for i in out], d)
    dd, zz, _, _, q = chart(bb, cc)
    yy = product(dd, inverse(cc))
    assert q == 1 and all(len(row) in (2, 3) for row in cycles(zz))
    assert product(product(bb, yy), bb) == product(product(zz, bb), inverse(zz))
    assert max(map(len, cycles(dd))) <= 32
    sizes = [len(t) for t in cycles(product(yy, bb))]
    assert len(sizes) == o - 1 and max(sizes) <= 155
    group = word_group(len(dd), dd, zz)
    assert group.countGenerators() == 0
    return len(dd), len(sizes), max(sizes)


if __name__ == "__main__":
    sphere = regina.Triangulation3()
    a = sphere.newTetrahedron()
    b = sphere.newTetrahedron()
    for i in range(4):
        a.join(i, b, regina.Perm4())
    r = flag_matchings(sphere)
    print(solve((r[2], tuple(range(len(r[0]))), r[1], r[0])))
