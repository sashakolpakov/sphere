"""Select a simultaneous pair of trees and check the pure order-three action."""

from collections import defaultdict

from verify_neutral_component_formula_at_fixed_sites import rank
from verify_three_block_twisted_square import word_group
from verify_visible_component_pins import (
    cycles,
    flag_matchings,
    inverse,
    orbit_labels,
    product,
    regina,
    transports,
)


def chart(b, c):
    d = product(c, b)
    z = product(inverse(b), d)
    y = product(d, inverse(c))
    w = product(inverse(y), z)
    u, o = orbit_labels(y, z)
    g, q = orbit_labels(c, w)
    assert len(cycles(y)) + len(cycles(z)) + len(cycles(w)) == len(d) + 2 * o
    assert q == o
    return d, z, u, g, o


class Forest:
    def __init__(self):
        self.parent = {}

    def root(self, i):
        while self.parent.setdefault(i, i) != i:
            i = self.parent[i]
        return i

    def add(self, i, j):
        a = self.root(i)
        b = self.root(j)
        self.parent[a] = b
        return a != b


def residues(rows):
    m = len(rows[0])
    match = [tuple(j + m for j in r) + inverse(r) for r in rows]
    assert orbit_labels(*match)[1] == 1
    return {
        name: [
            (name, k)
            for k in orbit_labels(*[r for a, r in zip("ABCD", match) if a not in name])[
                0
            ]
        ]
        for name in ("A", "B", "C", "D", "AB", "CD", "AC", "BD")
    }


def split_tree(names, s):
    found = {}
    tree = Forest()
    for k, i in enumerate(names[s]):
        if i not in found:
            found[i] = tree.add(names[s[0]][k], names[s[1]][k])
    return {i for i in found if found[i]}, {i for i in found if not found[i]}


def assignment(names):
    ac, free_ac = split_tree(names, "AC")
    bd, free_bd = split_tree(names, "BD")
    assert len(free_ac) == len(free_bd)
    spare = sorted(free_ac)
    lookup = defaultdict(list)
    for k, link in enumerate(zip(names["AC"], names["BD"])):
        lookup[link].append(k)
    matrix = {j: [a for a in spare if len(lookup[a, j]) % 2] for j in sorted(free_bd)}
    assert rank([sum(1 << spare.index(a) for a in r) for r in matrix.values()]) == len(
        matrix
    )
    mate = {}

    def augment(j, seen):
        for a in matrix[j]:
            if a not in seen:
                seen.add(a)
                if a not in mate or augment(mate[a], seen):
                    mate[a] = j
                    return True
        return False

    for j in matrix:
        assert augment(j, set())
    m = len(names["A"]) // 2
    # Each role is indexed by a black origin except 26 at a white chamber.
    picks = []
    for proj, role, t in [("AB", 13, set(names["AB"])), ("BD", 4, bd)]:
        for label in sorted(t):
            k = names[proj].index(label)
            assert k < m
            picks.append((role, k))
    assigned = {}

    def choose(label, visited):
        if label in visited:
            return False
        visited.add(label)
        for k, x in enumerate(names[label[0]][:m]):
            if x == label and (k not in assigned or choose(assigned[k], visited)):
                assigned[k] = label
                return True
        return False

    for label in sorted(set(names["CD"]) | ac):
        assert choose(label, set())
    picks.extend(
        (1 if label[0] == "CD" else 7, k) for k, label in sorted(assigned.items())
    )
    for a, j in mate.items():
        k = lookup[a, j][0]
        picks.append((24 if k < m else 26, k))
    return picks


def address(role, k, m):
    if role < 24:
        return role // 6 * 6 * m + 6 * k + role % 6
    return 24 * m + 6 * (k % m) + role - 24


def expand(b, c, pins, d):
    h = list(b)
    t = list(c)
    for i, left in pins:
        new = len(h)
        h.append(new)
        t.append(new)
        if left:
            h[new], h[i] = h[i], new
        else:
            j = b[i]
            t[new], t[j] = t[j], new
        assert t[h[i]] == new and t[h[new]] == d[i]
    return tuple(h), tuple(t)


def verify(rows, bounded):
    m = len(rows[0])
    b, c = transports(rows)
    names = residues(rows)
    d, _z, u, g, o = chart(b, c)
    di = inverse(d)
    props = {
        1: ("C", "CD", "CD", "D"),
        13: ("A", "AB", "AB", "B"),
        4: ("C", "BD", "B", "D"),
        7: ("C", "A", "AC", "D"),
        24: ("A", "BD", "AC", "D"),
        26: ("BD", "A", "D", "AC"),
    }
    decode = [{}, {}]
    for role, targets in props.items():
        for offset in range(m):
            k = offset + (m if role == 26 else 0)
            i = address(role, k, m)
            r = di[i] if role == 24 else i
            for j, (s, val) in enumerate(zip(targets, [u[i], u[d[i]], g[r], g[d[r]]])):
                a = names[s][k]
                assert decode[j // 2].setdefault(a, val) == val
    assert all(len(z) == len(set(z.values())) == o for z in decode)
    paths = [
        ("C BD CD C", "D CD B D"),
        ("C CD A C", "D AC CD D"),
        ("A BD AB A", "B AB D B"),
        ("A AB C A", "B AC AB B"),
        ("C A", "D B"),
        ("C BD A", "D AC B"),
    ]
    for idx, (uu, gg) in enumerate(paths):
        for offset in range(m):
            k = offset + (m if idx == 5 else 0)
            start = address(min(6 * idx, 26), k, m)
            for step in range(len(uu.split()) - 1):
                for back in range(2):
                    dart = start + step * 2 + back
                    assert decode[0][names[uu.split()[step + 1 - back]][k]] == u[dart]
                    assert decode[1][names[gg.split()[step + back]][k]] == g[dart]
    a0, a1 = Forest(), Forest()
    pins = []
    picks = assignment(names)
    assert len(picks) == o - 1
    for role, k in picks:
        i = address(role, k, m)
        left = role == 24
        r = di[i] if left else i
        assert a0.add(u[i], u[d[i]])
        assert a1.add(g[r], g[d[r]])
        pins.append((i, left))
    bb, cc = expand(b, c, pins, d)
    dd, zz, _, _, q = chart(bb, cc)
    assert q == 1
    assert {len(t) for t in cycles(bb)} <= {1, 2, 3}
    assert {len(t) for t in cycles(cc)} <= {1, 2, 3, 4}
    if bounded:
        assert {len(t) for t in cycles(dd)} <= {12, 13, 14, 18, 19, 20, 21, 22}
    group = word_group(len(dd), dd, zz)
    assert group.countGenerators() == 0
    return len(dd), sum(left for _, left in pins)


if __name__ == "__main__":
    for sph in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        r = flag_matchings(sph)
        rows = (tuple(range(len(r[0]))), *r)
        for order in [
            (2, 1, 3, 0),
            (0, 1, 2, 3),
            (3, 0, 2, 1),
            (2, 0, 3, 1),
            (1, 2, 0, 3),
        ]:
            t = tuple(rows[i] for i in order)
            print(sph.size(), order, verify(t, order == (2, 1, 3, 0)), flush=True)
