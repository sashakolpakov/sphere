"""Test directed return blocks from flag actions and repeated erasures.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_expanding_return_blocks.py
"""

from collections import Counter
from functools import reduce
from itertools import combinations, permutations
from operator import xor
from random import Random

from verify_disagreement_cycles import rank
from verify_flag_block_record import components
from verify_flag_origami_realization import flag_matchings
from verify_residual_flag_actions import forest, inverse, orbits, product, regina

HEAD, TAIL = 0, 1


def splice(links, installed):
    """Use directed links and supplied values of u alone. Drop closed walks."""
    assert len(set(links.values())) == len(links)
    result = {}
    for tail, head in links.items():
        if tail in installed:
            continue
        steps = 1
        while head in installed:
            head = links[installed[head]]
            steps += 1
            assert steps <= 3
        result[tail] = head
    assert set(result.values()) == set(links.values()) - installed.keys()
    return result


def cyclic_equal(xs, ys):
    if len(xs) != len(ys) or not xs:
        return False
    j = ys.index(xs[0])
    return xs == ys[j:] + ys[:j]


def check_order(links, circles, pid, u, stats):
    """The cyclic orders come from p, with heads before tails at a tie."""
    heads = set(links.values())
    stats["head-tail ties"] += len(heads & links.keys())
    ports = {}
    for i, cycle in enumerate(circles):
        order = []
        for x in cycle:
            if x in heads:
                order.append((x, HEAD))
            if x in links:
                order.append((x, TAIL))
        if order:
            ports[i] = order
    for i, order in ports.items():
        j = pid[u[circles[i][0]]]
        assert j != i
        rev = [(u[x], 1 - end) for x, end in reversed(order)]
        assert cyclic_equal(rev, ports[j])
    return set(ports)


def triangles(a, b, u, v, packets, rows, eid):
    """In each packet every directed edge of the four b-orbits occurs once."""
    bi = inverse(b)
    bid, _ = orbits(b)
    aid, cycles = orbits(a)
    for packet in packets:
        vertices = {bid[x] for x in packet}
        faces = {aid[x] for x in packet}
        assert len(vertices) == len(faces) == 4
        directed = {}
        for f in faces:
            assert len({bid[x] for x in cycles[f]}) == 3
            for x in cycles[f]:
                edge = bid[x], bid[a[x]]
                assert edge not in directed
                directed[edge] = (bi[x], a[x])
                assert u[bi[x]] == a[x]
        assert set(directed) == set(permutations(vertices, 2))
        assert all(directed[y, x] == (t, s) for (x, y), (s, t) in directed.items())

    for row in rows:
        assert len({aid[i] for i in row}) == 2
        for i in row:
            assert aid[i] != aid[v[i]]
            first = [i, a[i], a[a[i]]]
            second = [v[i], a[v[i]], a[a[v[i]]]]
            assert second == [v[i], v[first[2]], v[first[1]]]
            # A u step's slot is the uv circuit at its output.
            labels = [eid[x] for x in first]
            assert [eid[x] for x in second] == [labels[0], labels[2], labels[1]]
            assert all(eid[bi[x]] == eid[a[x]] for x in first + second)


def audit(links, remaining, pid, circles, eid, u, chosen, stats):
    visible = check_order(links, circles, pid, u, stats)
    assert visible == {pid[x] for x, e in enumerate(eid) if e in remaining}
    # Read the actual directed circuits on the surviving tail ports.
    turn = {x: u[y] for x, y in links.items()}
    assert set(turn.values()) == set(links)
    expected, adjacency, matrix = {}, [], []
    for group in chosen:
        walk = [x for x in group if eid[x] in remaining]
        stats[f"rows of length {len(walk)}"] += 1
        expected.update(zip(walk, walk[1:] + walk[:1]))
        labels = [eid[x] for x in walk]
        adjacency.extend(combinations(labels, 2))
        matrix.append(reduce(xor, (1 << e for e in labels), 0))
    assert turn == expected
    assert rank(matrix) == len(remaining)

    graph = components(visible, [(pid[x], pid[y]) for x, y in links.items()])
    abstract = components(remaining, adjacency)
    # Both stars of every label lie in a single component, and the map from
    # class components to visible components is a bijection.
    image = {}
    for k in visible:
        e = eid[circles[k][0]]
        assert image.setdefault(abstract[e], graph[k]) == graph[k]
    assert len(image) == len(set(image.values())) == len(set(graph.values()))
    stats["erasures tested"] += 1
    stats["disconnected"] += len(image) > 1
    return abstract


def verify(tri, rng):
    a, u, v = flag_matchings(tri)
    b, t = product(inverse(a), u), product(inverse(a), v)
    bi = inverse(b)
    p = product(bi, t)
    assert p == product(u, v) and product(u, p, u) == inverse(p)
    pid, circles = orbits(p)
    eid, edges = orbits(u, v)
    vertex, vertices = orbits(b, t)
    packet, packets = orbits(a, b)
    _, rows = orbits(a, t)
    assert len(circles) == 2 * len(edges)
    triangles(a, b, u, v, packets, rows, eid)
    graph_p = [(vertex[e[0]], vertex[u[e[0]]]) for e in edges]
    graph_q = [(packet[f[0]], packet[v[f[0]]]) for f in rows]
    stats = Counter(packets=len(packets), rows=len(rows))
    for _ in range(8):
        tree_p = forest(
            len(vertices), graph_p, rng.sample(range(len(edges)), len(edges))
        )[0]
        tree_q = forest(len(packets), graph_q, rng.sample(range(len(rows)), len(rows)))[
            0
        ]
        assert len(tree_p) == len(vertices) - 1 and len(tree_q) == len(packets) - 1
        cotree = set(range(len(edges))) - tree_p
        chosen = []
        for i, row in enumerate(rows):
            if i not in tree_q:
                x = rng.choice(row)
                chosen.append((x, a[x], a[a[x]]))
        assert len(chosen) == len(cotree) == tri.size() + 1
        arrows = {x: bi[x] for group in chosen for x in group}
        assert len(arrows) == 3 * len(chosen)
        public = {i: u[i] for e in tree_p for i in edges[e]}
        initial = splice(arrows, public)
        stats["initial bypasses"] += len(arrows) - len(initial)

        # Exhaust every subset at small orders. Check every single additional
        # erasure from each such subset, not only one branch of the recursion.
        order = sorted(cotree)
        d = len(order)
        masks = set(range(1 << d)) if d <= 8 else {0, (1 << d) - 1}
        if d > 8:
            for _ in range(6):
                mask = 0
                for j in rng.sample(range(d), d):
                    mask |= 1 << j
                    masks.add(mask)
        cases = {}
        for mask in sorted(masks):
            erased = {e for j, e in enumerate(order) if mask >> j & 1}
            installed = {i: u[i] for e in erased for i in edges[e]}
            links = splice(initial, installed)
            assert links == splice(arrows, public | installed)
            abstract = audit(
                links, cotree - erased, pid, circles, eid, u, chosen, stats
            )
            cases[mask] = links, abstract
            for j, e in enumerate(order):
                prev = mask ^ (1 << j)
                if e not in erased or prev not in cases:
                    continue
                old, before = cases[prev]
                assert splice(old, {i: u[i] for i in edges[e]}) == links
                fibres = {}
                for x, block in abstract.items():
                    assert fibres.setdefault(block, before[x]) == before[x]
                stats["single erasures"] += 1
                stats["strict splits"] += len(fibres) > len(set(fibres.values()))
    return stats


if __name__ == "__main__":
    random = Random(12192026)
    total = Counter()
    for example in (
        regina.Example3.threeSphere(),
        regina.Example3.bingsHouse(),
        regina.Example3.simplicialSphere(),
        regina.Example3.poincare(),
        regina.Triangulation3.fromIsoSig("hLLMMkbdedffggabafhjmg"),
    ):
        total.update(verify(example, random))
    assert (
        total["head-tail ties"] and total["initial bypasses"] and total["strict splits"]
    )
    assert all(total[f"rows of length {k}"] for k in range(4))
    print(dict(total))
