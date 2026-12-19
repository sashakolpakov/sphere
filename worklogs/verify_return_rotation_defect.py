"""Euler-defect checks for splicing and paired binary-tree contractions.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_return_rotation_defect.py
"""

from collections import Counter, defaultdict
from random import Random

from verify_expanding_return_blocks import TAIL, splice
from verify_flag_origami_realization import flag_matchings
from verify_residual_flag_actions import forest, inverse, orbits, product, regina
from verify_trivalent_return_blocks import marked_graph


def cycles(perm):
    remaining = set(perm)
    result = []
    while remaining:
        start = min(remaining)
        row = []
        x = start
        while x in remaining:
            remaining.remove(x)
            row.append(x)
            x = perm[x]
        assert x == start
        result.append(row)
    return result


def defect(rot, link):
    """Use both darts per link. Isolated empty rotations can be suppressed."""
    assert rot.keys() == link.keys()
    assert all(x != y and link[y] == x for x, y in link.items())
    remaining = set(rot)
    count = 0
    while remaining:
        count += 1
        todo = [remaining.pop()]
        for x in todo:
            for y in (rot[x], link[x]):
                if y in remaining:
                    remaining.remove(y)
                    todo.append(y)
    faces = cycles({x: rot[y] for x, y in link.items()})
    twice = 2 * count - len(cycles(rot)) + len(link) // 2 - len(faces)
    assert twice >= 0 and twice % 2 == 0
    return twice // 2


def check(state):
    rot, link, mate = state
    assert mate.keys() == rot.keys()
    assert all(mate[mate[x]] == x and mate[x][1] != x[1] for x in rot)
    assert all(rot[mate[y]] == mate[x] for x, y in rot.items())
    for star in cycles(rot):
        assert set(star).isdisjoint(mate[x] for x in star)
    return defect(rot, link)


def from_arrows(circles, arrows, u):
    # Every arrow is put in the link involution, not only the binary ones.
    rot, link = marked_graph(circles, arrows, arrows)
    mate = {(x, side): (u[x], 1 - side) for x, side in rot}
    return rot, link, mate


def restrict(perm, gone):
    result = {}
    for x, y in perm.items():
        if x not in gone:
            while y in gone:
                y = perm[y]
            result[x] = y
    return result


def erase(state, gone):
    """At each erased port bypass a matched turn between successive links."""
    rot, link, mate = state
    assert {rot[x] for x in gone} == {mate[x] for x in gone} == gone
    result = {}
    for x, y in link.items():
        if x not in gone:
            while y in gone:
                y = link[mate[y]]
            result[x] = y
    return restrict(rot, gone), result, restrict(mate, gone)


def contract(rot, link, x):
    """A non-loop contraction concatenates two cyclic orders minus their ends."""
    y = link[x]
    assert not any(x in star and y in star for star in cycles(rot))
    swapped = dict(rot)
    swapped[x], swapped[y] = rot[y], rot[x]
    return restrict(swapped, {x, y}), restrict(link, {x, y})


def contract_pair(state, x, stats):
    rot, link, mate = state
    y, x1, y1 = link[x], mate[x], mate[link[x]]
    gone = {x, y, x1, y1}
    assert len(gone) == 4 and link[x1] == y1
    g = check(state)
    rot, link = contract(rot, link, x)
    assert defect(rot, link) == g
    rot, link = contract(rot, link, x1)
    result = rot, link, restrict(mate, gone)
    assert check(result) == g
    stats["paired contractions"] += 1
    return result


def drop_pair(state, x, stats):
    _rot, link, mate = state
    gone = {x, link[x], mate[x], mate[link[x]]}
    assert len(gone) == 4 and link[mate[x]] == mate[link[x]]
    result = tuple(restrict(perm, gone) for perm in state)
    assert check(result) <= check(state)
    stats["paired deletions"] += 1
    return result


def single_pair(state, star, stats):
    _, link, mate = state
    g = defect(state[0], link)
    single = any(link[x] == mate[x] for x in star)
    cross = any(
        mate[link[x]] in star and mate[link[x]] != x and link[mate[link[x]]] == mate[x]
        for x in star
    )
    result = erase(state, star | {mate[x] for x in star})
    change = check(result) - g
    assert change <= 1
    if single or cross:
        assert change <= 0
    stats["singleton splices"] += single
    stats["crossed double splices"] += cross
    stats["double without singleton"] += cross and not single
    stats["increases"] += change == 1
    stats["decreases"] += change < 0
    return result


def binary_edges(state):
    """Take a single dart per two-turn circuit, retaining all loops."""
    _, link, mate = state
    for x in sorted(link):
        if x[1] == TAIL:
            y = mate[link[x]]
            if x < y and link[y] == mate[x]:
                yield x


def test_binary(state, eid, rng, stats):
    rot, link, mate = state
    pairs = list(binary_edges(state))
    if not pairs:
        return
    rng.shuffle(pairs)
    # The first forest groups raw labels. A distinct second forest detects
    # self-pairing using both binary links on the actual star rotations.
    stars = {x: i for i, star in enumerate(cycles(rot)) for x in star}
    index = {x: eid[x[0]] for x in rot}
    tree, label = forest(
        max(index.values()) + 1, [(index[x], index[link[x]]) for x in pairs]
    )
    d_edges = [(stars[y], stars[link[y]]) for x in pairs for y in (x, mate[x])]
    _, part = forest(max(stars.values()) + 1, d_edges)
    self_paired = {
        label[index[x]] for x in rot if part[stars[x]] == part[stars[mate[x]]]
    }

    merged = state
    for i in sorted(tree):
        merged = contract_pair(merged, pairs[i], stats)
    new_rot, new_link, new_mate = merged
    by_class = defaultdict(list)
    for star in cycles(new_rot):
        group = {label[index[x]] for x in star}
        assert len(group) == 1
        by_class[group.pop()].append(set(star))
    assert by_class.keys() == {label[z] for z in index.values()}
    remaining = list(binary_edges(merged))
    assert len(remaining) == len(pairs) - len(tree)
    for group, (left, right) in by_class.items():
        assert {new_mate[x] for x in left} == right
        cross = {
            x
            for x in left
            if new_link[x] in right
            and new_link[new_mate[new_link[x]]] == new_mate[x]
            and new_link[x] != new_mate[x]
        }
        assert bool(cross) == (group in self_paired)
        if cross:
            assert len(cross) >= 2
            stats["merged self splices"] += 1
            erased = single_pair(merged, left, stats)
            # Erase the original group first, then perform all other contractions.
            raw = {x for x in rot if label[index[x]] == group}
            expected = erase(state, raw)
            for i in sorted(tree):
                if pairs[i] not in raw:
                    expected = contract_pair(expected, pairs[i], stats)
            assert erased == expected

    for x in remaining:
        merged = drop_pair(merged, x, stats)
    assert not list(binary_edges(merged))
    assert check(merged) <= check(state)


def verify(tri, rng):
    a, u, v = flag_matchings(tri)
    b, t = product(inverse(a), u), product(inverse(a), v)
    bi = inverse(b)
    _, circles = orbits(product(bi, t))
    eid, edges = orbits(u, v)
    vertex, vertices = orbits(b, t)
    packet, packets = orbits(a, b)
    _, rows = orbits(a, t)
    graph_p = [(vertex[e[0]], vertex[u[e[0]]]) for e in edges]
    graph_q = [(packet[f[0]], packet[v[f[0]]]) for f in rows]
    stats = Counter()
    for _ in range(4):
        order_p = rng.sample(range(len(edges)), len(edges))
        order_q = rng.sample(range(len(rows)), len(rows))
        tree_p = forest(len(vertices), graph_p, order_p)[0]
        tree_q = forest(len(packets), graph_q, order_q)[0]
        start = [rng.choice(row) for i, row in enumerate(rows) if i not in tree_q]
        arrows = {x: bi[x] for i in start for x in (i, a[i], a[a[i]])}
        base = from_arrows(circles, arrows, u)
        assert check(base) == 0
        stats["plane starts"] += 1
        for e in order_p:
            if e in tree_p:
                base = erase(base, {x for x in base[0] if eid[x[0]] == e})
                assert check(base) == 0
                stats["plane tree steps"] += 1
        public = {i: u[i] for e in tree_p for i in edges[e]}
        initial = splice(arrows, public)
        assert base == from_arrows(circles, initial, u)

        order = sorted(set(order_p) - tree_p)
        assert len(order) == len(packets) + 1
        states = {}
        for mask in range(1 << len(order)):
            erased = {e for j, e in enumerate(order) if mask >> j & 1}
            direct = splice(initial, {i: u[i] for e in erased for i in edges[e]})
            current = from_arrows(circles, direct, u)
            assert current == erase(base, {x for x in base[0] if eid[x[0]] in erased})
            check(current)
            test_binary(current, eid, rng, stats)
            stats["states"] += 1
            for j, e in enumerate(order):
                if e in erased:
                    old = states[mask ^ (1 << j)]
                    raw = [s for s in cycles(old[0]) if eid[s[0][0]] == e]
                    assert len(raw) == 2
                    assert single_pair(old, set(raw[0]), stats) == current
                    stats["raw splices"] += 1
            states[mask] = current
    return stats


if __name__ == "__main__":
    random = Random(20261221)
    total = Counter()
    for example in (
        regina.Example3.threeSphere(),
        regina.Example3.bingsHouse(),
        regina.Example3.simplicialSphere(),
        regina.Example3.poincare(),
        regina.Triangulation3.fromIsoSig("hLLMMkbdedffggabafhjmg"),
    ):
        total.update(verify(example, random))
    assert all(
        total[k]
        for k in (
            "plane tree steps",
            "merged self splices",
            "double without singleton",
            "singleton splices",
            "increases",
            "decreases",
            "paired deletions",
            "paired contractions",
        )
    )
    print(dict(total))
