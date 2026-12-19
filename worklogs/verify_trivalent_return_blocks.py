"""Check binary link grouping, cyclic reversal and the trivalent return reduction.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_trivalent_return_blocks.py
"""

from collections import Counter, defaultdict
from functools import reduce
from itertools import chain, combinations
from operator import xor
from random import Random

from verify_disagreement_cycles import rank
from verify_expanding_return_blocks import HEAD, TAIL, splice
from verify_flag_block_record import components
from verify_flag_origami_realization import flag_matchings
from verify_residual_flag_actions import forest, inverse, orbits, product, regina


def walks(links, crossing):
    """Follow one directed link and one head-to-tail crossing at each step."""
    turns = {x: crossing[y] for x, y in links.items()}
    assert set(turns) == set(turns.values())
    unseen = set(turns)
    while unseen:
        x = min(unseen)
        row = []
        while x in unseen:
            unseen.remove(x)
            row.append(x)
            x = turns[x]
        assert x == row[0] and 1 <= len(row) <= 3
        yield row


def marked_graph(circles, links, marked):
    """Use the stars and the binary link bitmap only, with head-before-tail ties."""
    heads = set(links.values())
    rot = {}
    for circle in circles:
        order = []
        for x in circle:
            if x in heads:
                order.append((x, HEAD))
            if x in links:
                order.append((x, TAIL))
        rot.update(zip(order, order[1:] + order[:1]))
    binary = {}
    for x in marked:
        s, h = (x, TAIL), (links[x], HEAD)
        binary[s], binary[h] = h, s
    return rot, binary


def traversal(root, rot, binary):
    """An ordered list of all ends of this binary component, from a single root.

    Use positive cyclic successor from a tail root, negative from a head
    root. Matching roots therefore visit matched ends at identical indices.
    """
    step = rot if root[1] == TAIL else {y: x for x, y in rot.items()}
    order = [root]
    seen = {root}
    for x in order:
        for y in (step[x], binary.get(x)):
            if y is not None and y not in seen:
                seen.add(y)
                order.append(y)
    return order


def decode(p, rot, binary, roots):
    """Recover every raw turn and full p offset from one paired end per class."""
    pi = inverse(p)
    paired, installed = {}, {}
    for x, y in roots:
        assert x[1] != y[1]
        left, right = traversal(x, rot, binary), traversal(y, rot, binary)
        assert len(left) == len(right)
        for a, b in zip(left, right):
            assert a[1] != b[1]
            assert (a in binary) == (b in binary)
            assert paired.setdefault(a, b) == b
            assert paired.setdefault(b, a) == a
            i, j = a[0], b[0]
            if i not in installed:
                while i not in installed:
                    assert i != j and j not in installed
                    installed[i], installed[j] = j, i
                    i, j = p[i], pi[j]
            assert installed[i] == j
    assert paired.keys() == rot.keys()
    return paired, installed


def check_state(p, circles, pid, eid, u, current, remaining, rng, stats):
    rows = list(walks(current, u))
    matrix = [reduce(xor, (1 << eid[x] for x in row)) for row in rows]
    assert rank(matrix) == len(remaining)
    binary_rows = [row for row in rows if len(row) == 2]
    marked = set(chain.from_iterable(binary_rows))
    rot, binary = marked_graph(circles, current, marked)
    mate = {(x, side): (u[x], 1 - side) for x, side in rot}
    assert set(mate.values()) == set(rot)
    assert all(rot[mate[y]] == mate[x] for x, y in rot.items())
    for a, b in binary.items():
        assert binary[mate[a]] == mate[b]
        assert mate[a] != b
    for x, y in binary_rows:
        assert u[current[x]] == y and u[current[y]] == x
        assert mate[x, TAIL] == (current[y], HEAD)
        assert mate[current[x], HEAD] == (y, TAIL)

    stars = {pid[x] for x, _ in rot}
    d_edges = [(pid[x], pid[current[x]]) for x in marked]
    d = components(stars, d_edges)
    classes = components(remaining, [(eid[x], eid[y]) for x, y in binary_rows])
    parts, by_class, opposite = defaultdict(list), defaultdict(set), {}
    for key, matched in mate.items():
        x, y = key[0], matched[0]
        label, part, second = classes[eid[x]], d[pid[x]], d[pid[y]]
        assert opposite.setdefault(part, second) == second
        by_class[label].add(part)
        parts[part].append(key)
    assert by_class.keys() == set(classes.values())
    assert sum(map(len, by_class.values())) == len(parts)
    for pair in by_class.values():
        part = min(pair)
        assert pair == {part, opposite[part]}
        assert opposite[opposite[part]] == part
    for part, ends in parts.items():
        assert set(traversal(ends[0], rot, binary)) == set(ends)
        assert {mate[x] for x in ends} == set(parts[opposite[part]])

    stats["states"] += 1
    stats["binary star loops"] += sum(i == j for i, j in d_edges)
    stats["binary label loops"] += sum(eid[x] == eid[y] for x, y in binary_rows)
    stats["isolated stars"] += len(stars - set(chain.from_iterable(d_edges)))
    stats["self components"] += sum(x == y for x, y in opposite.items())
    stats["singletons"] += sum(len(row) == 1 for row in rows)

    # Test also self components and singleton-bearing classes before pruning.
    roots = []
    for pair in by_class.values():
        start = rng.choice(parts[min(pair)])
        roots.append((start, mate[start]))
    paired, installed = decode(p, rot, binary, roots)
    assert paired == mate
    assert installed == {x: u[x] for x, e in enumerate(eid) if e in remaining}

    # Repeated erasure uses the same public splice as in the return block test.
    kill = {eid[row[0]] for row in rows if len(row) == 1}
    kill.update(e for e in remaining if len(by_class[classes[e]]) == 1)
    if kill or not remaining:
        return kill

    stats["trivalent reductions"] += 1
    assert all(len(pair) == 2 for pair in by_class.values())
    triples = [row for row in rows if len(row) == 3]
    tri_labels = [[classes[eid[x]] for x in row] for row in triples]
    assert rank([reduce(xor, (1 << c for c in row)) for row in tri_labels]) == len(
        by_class
    )
    last, lists, roots = {}, {}, []
    for pair in by_class.values():
        left, right = sorted(pair)
        free = [x for x in parts[left] if x not in binary]
        assert free and all(x in mate for x in free)
        a = rng.choice(free)
        b = mate[a]
        assert b in parts[right] and b not in binary
        roots.append((a, b))
        for part, root in ((left, a), (right, b)):
            # A component's rooted order uses only marked data plus its own root.
            order = [x for x in traversal(root, rot, binary) if x not in binary]
            lists[part] = order if root[1] == TAIL else order[::-1]
            assert set(order) == set(parts[part]) - binary.keys()
            for x in order:
                assert x not in last
                last[x] = part
        assert [mate[x] for x in lists[left]] == lists[right][::-1]
        stats["nonsingleton merges"] += len(parts[left]) > len(free)

    # Forget all binary links. Use the paired component orders alone to
    # reconstruct the trivalent pairing and its oriented words.
    lift = {
        x: y
        for i, order in lists.items()
        for x, y in zip(order, reversed(lists[opposite[i]]))
    }
    assert lift == {x: mate[x] for x in last}
    assert len(lift) == 6 * len(triples)
    plain = {(x, TAIL): (y, HEAD) for x, y in current.items() if x not in marked}
    reduced = list(walks(plain, lift))
    assert [[x[0] for x in row] for row in reduced] == triples
    assert all(len(row) == 3 for row in reduced)
    assert decode(p, rot, binary, roots) == (mate, installed)

    # Check the visible-component identity again after grouping.
    graph = components(parts, [(last[x], last[y]) for x, y in plain.items()])
    actual = components(
        by_class, list(chain.from_iterable(combinations(row, 2) for row in tri_labels))
    )
    image = {}
    for c, pair in by_class.items():
        for part in pair:
            assert image.setdefault(actual[c], graph[part]) == graph[part]
    assert len(image) == len(set(graph.values()))
    return kill


def verify(tri, rng):
    a, u, v = flag_matchings(tri)
    b, t = product(inverse(a), u), product(inverse(a), v)
    bi = inverse(b)
    p = product(bi, t)
    pid, circles = orbits(p)
    eid, edges = orbits(u, v)
    vertex, vertices = orbits(b, t)
    packet, packets = orbits(a, b)
    _, rows = orbits(a, t)
    graph_p = [(vertex[e[0]], vertex[u[e[0]]]) for e in edges]
    graph_q = [(packet[f[0]], packet[v[f[0]]]) for f in rows]
    stats = Counter()
    for _ in range(6):
        tree_p = forest(
            len(vertices), graph_p, rng.sample(range(len(edges)), len(edges))
        )[0]
        tree_q = forest(len(packets), graph_q, rng.sample(range(len(rows)), len(rows)))[
            0
        ]
        cotree = set(range(len(edges))) - tree_p
        chosen = [rng.choice(row) for i, row in enumerate(rows) if i not in tree_q]
        arrows = {x: bi[x] for i in chosen for x in (i, a[i], a[a[i]])}
        initial = splice(arrows, {i: u[i] for e in tree_p for i in edges[e]})
        order = sorted(cotree)
        size = len(order)
        masks = (
            range(1 << size)
            if size <= 8
            else [0] + [rng.getrandbits(size) for _ in range(120)]
        )
        for mask in masks:
            erased = {e for j, e in enumerate(order) if mask >> j & 1}
            remaining = cotree - erased
            current = splice(initial, {i: u[i] for e in erased for i in edges[e]})
            while True:
                kill = check_state(
                    p, circles, pid, eid, u, current, remaining, rng, stats
                )
                if not kill:
                    break
                remaining -= kill
                current = splice(current, {i: u[i] for e in kill for i in edges[e]})
                stats["pruning rounds"] += 1
    return stats


if __name__ == "__main__":
    random = Random(20261220)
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
        total[x]
        for x in (
            "binary star loops",
            "binary label loops",
            "isolated stars",
            "self components",
            "singletons",
            "trivalent reductions",
            "nonsingleton merges",
        )
    )
    print(dict(total))
