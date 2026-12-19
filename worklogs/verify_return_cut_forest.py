"""Check binary cut forests on balanced return blocks, with a public replay.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_return_cut_forest.py
"""

from collections import Counter
from functools import reduce
from operator import xor
from random import Random

from verify_disagreement_cycles import rank
from verify_expanding_return_blocks import TAIL
from verify_flag_origami_realization import flag_matchings
from verify_residual_flag_actions import forest, inverse, orbits, product, regina
from verify_return_rotation_defect import check, cycles, erase, from_arrows
from verify_trivalent_return_blocks import marked_graph


def partition(order, kind, rng):
    """A binary partition tree, returned as a public list in postorder."""
    result = []

    def visit(items):
        if len(items) > 1:
            if kind == "comb":
                j = 1
            elif kind == "sibling pairs" and len(items) > 2:
                j = 2 * (len(items) // 4)
            elif kind == "irregular":
                j = rng.randrange(1, len(items))
            else:
                j = len(items) // 2
            left, right = items[:j], items[j:]
            visit(left)
            visit(right)
            result.append((set(left), set(right)))

    visit(order)
    return result


def matrix(rows):
    return [reduce(xor, (1 << c for c in row), 0) for row in rows]


def encode(state, pid, eid, original, tree, rng, stats):
    """Choose and audit a forest at each node. Only the returned data is sent."""
    rot, link, mate = state
    stars = {pid[x[0]] for x in rot}
    assert len(tree) == len(stars) - 1
    ends = {eid[x[0]]: {pid[x[0]], pid[mate[x][0]]} for x in rot}
    assert len(ends) * 2 == len(stars)
    tails = cycles({x: mate[y] for x, y in link.items() if x[1] == TAIL})
    rows = [[eid[x[0]] for x in row] for row in tails]
    assert rank(matrix(rows)) == len(rows) == len(ends)
    assert all(1 <= len(row) <= 3 for row in rows)
    stats.update(f"rows of length {len(row)}" for row in rows)

    owner = {}
    for i, (left, right) in enumerate(tree):
        for e, pair in ends.items():
            if pair & left and pair & right:
                assert e not in owner
                owner[e] = i
    assert owner.keys() == ends.keys()

    # Mark selected directed links on the ORIGINAL arrows, before tree
    # bypasses, so replay checks both kinds of external turns.
    raw_rot, raw_link, raw_mate = original
    raw_rows = cycles({x: raw_mate[y] for x, y in raw_link.items() if x[1] == TAIL})
    containing = {x: row for row in raw_rows for x in row}
    assert len(containing) * 2 == len(raw_rot)
    marks, roots, stream = {}, set(), []
    completed = set()
    for i, (left, right) in enumerate(tree):
        node = left | right
        ordered = sorted(node)
        letters = {e for e in ends if ends[e] <= node}
        w = {e for e in letters if owner[e] == i}
        inside = [j for j, row in enumerate(rows) if letters.issuperset(row)]
        assert letters - w <= completed
        assert rank(matrix([rows[j] for j in inside])) == len(inside)
        deficit = len(letters) - len(inside)
        boundary = {
            x
            for x, y in link.items()
            if x[1] == TAIL
            and (
                (pid[x[0]] in left and pid[y[0]] in right)
                or (pid[x[0]] in right and pid[y[0]] in left)
            )
        }
        d_rows, d_edges, odd = [], [], []
        for j in inside:
            cross = [c for c in rows[j] if c in w]
            assert len(cross) % 2 == len(boundary.intersection(tails[j])) % 2
            if len(cross) % 2:
                odd.append(j)
            if len(cross) == 2:
                d_rows.append(j)
                d_edges.append(cross)
        assert len(odd) <= len(boundary)
        order = rng.sample(range(len(d_edges)), len(d_edges))
        selected, group = forest(max(ends) + 1, d_edges, order)
        components = sorted({group[e] for e in w})
        assert len(components) == len(w) - len(selected)

        # The subspace constant on each D component and zero off W has
        # dimension c(D). The restricted matrix maps it into the odd rows.
        images = [[group[e] for e in rows[j] if e in w] for j in inside]
        image_rank = rank(matrix(images))
        restricted = [[x for x in rows[j] if x in w] for j in inside]
        kernel = len(w) - rank(matrix(restricted))
        assert len(components) - image_rank == kernel <= deficit
        assert len(components) <= len(boundary) + kernel
        stats["restricted kernel dimension"] += kernel
        stats["strict deficit improvements"] += kernel < deficit
        assert image_rank <= len(odd)
        assert len(components) <= len(boundary) + deficit
        stats["nodes"] += 1
        stats["nonempty owners"] += bool(w)
        stats["deficit needed"] += len(components) > len(boundary)
        stats["tight nonempty"] += (
            bool(w) and len(components) == len(boundary) + deficit
        )
        stats["loops"] += sum(x == y for x, y in d_edges)
        stats["discarded cycle edges"] += len(d_edges) - len(selected)

        for j in selected:
            row = tails[d_rows[j]]
            before = containing[row[0]]
            assert set(row) <= set(before)
            count = 0
            for x in before:
                y = raw_link[x]
                for z in (x, y):
                    assert z not in marks
                    e = eid[z[0]]
                    marks[z] = e in w
                    count += marks[z]
                    if not marks[z]:
                        assert e not in ends or owner[e] < i
            assert count == 4
            stats["forest rows"] += 1

        seeds = []
        for c in components:
            e = rng.choice(sorted(x for x in w if group[x] == c))
            x = rng.choice(sorted(z for z in rot if eid[z[0]] == e))
            y = mate[x]
            assert x not in roots and y not in roots
            roots.update((x, y))
            seeds.append((ordered.index(pid[x[0]]), ordered.index(pid[y[0]])))
        stream.append(seeds)
        stats["seeds"] += len(seeds)
        completed.update(w)
    assert completed == ends.keys()
    assert len(marks) <= len(raw_rot) and len(roots) <= len(rot)
    return marks, roots, stream


def replay(b, t, arrows, public, tree, record):
    """No access to hidden rows, letter names, W membership, or the true u."""
    marks, roots, stream = record
    bi = inverse(b)
    p = product(bi, t)
    pi = inverse(p)
    pid, circles = orbits(p)
    original = {i: bi[i] for i in arrows}
    rot, link = marked_graph(circles, original, original)
    by_star = {}
    for x in rot:
        by_star.setdefault(pid[x[0]], []).append(x)
    targets = {pid[x[0]]: x for x in roots}
    assert len(targets) == len(roots)
    known = {}
    stats = Counter()

    def install(i, j):
        assert pid[i] != pid[j]
        assert len(circles[pid[i]]) == len(circles[pid[j]])
        for _ in circles[pid[i]]:
            assert known.setdefault(i, j) == j
            assert known.setdefault(j, i) == i
            i, j = p[i], pi[j]

    def turn(x):
        return known[x[0]], 1 - x[1]

    for i, j in public:
        install(i, j)
    initial = set(known)

    def next_local(x):
        """Walk in either direction along the marked path to its next local end."""
        assert marks[x]
        y = link[x]
        while not marks[y]:
            assert y[0] in known
            stats["tree bypasses" if y[0] in initial else "earlier bypasses"] += 1
            z = turn(y)
            assert not marks[z]
            y = link[z]
        return y

    assert len(stream) == len(tree)
    visited = set()
    for (left, right), seeds in zip(tree, stream):
        node = sorted(left | right)
        queue = []
        for i, j in seeds:
            x, y = targets[node[i]], targets[node[j]]
            assert x[1] != y[1] and x[0] not in known and y[0] not in known
            install(x[0], y[0])
            queue.extend((node[i], node[j]))
        for star in queue:
            if star in visited:
                continue
            visited.add(star)
            for x in by_star[star]:
                if not marks.get(x, False):
                    continue
                # In a two-turn walk the link starting at the mate is the
                # reverse of the other link under the unknown identification.
                y, z = next_local(x), next_local(turn(x))
                assert y[1] != z[1]
                if y[0] not in known:
                    assert z[0] not in known
                    assert pid[y[0]] in node and pid[z[0]] in node
                    queue.extend((pid[y[0]], pid[z[0]]))
                    stats["propagated"] += 1
                install(y[0], z[0])
    assert len(known) == len(b)
    assert stats["propagated"] + sum(map(len, stream)) == len(visited) // 2
    return [known[x] for x in range(len(b))], stats


def verify(tri, rng):
    a, u, v = flag_matchings(tri)
    b, t = product(inverse(a), u), product(inverse(a), v)
    bi = inverse(b)
    pid, circles = orbits(product(bi, t))
    eid, edges = orbits(u, v)
    vertex, vertices = orbits(b, t)
    packet, packets = orbits(a, b)
    _, rows = orbits(a, t)
    graph_p = [(vertex[e[0]], vertex[u[e[0]]]) for e in edges]
    graph_q = [(packet[f[0]], packet[v[f[0]]]) for f in rows]
    stats = Counter()
    for _ in range(12):
        tree_p = forest(
            len(vertices), graph_p, rng.sample(range(len(edges)), len(edges))
        )[0]
        tree_q = forest(len(packets), graph_q, rng.sample(range(len(rows)), len(rows)))[
            0
        ]
        starts = [rng.choice(row) for i, row in enumerate(rows) if i not in tree_q]
        arrows = {x: bi[x] for i in starts for x in (i, a[i], a[a[i]])}
        original = from_arrows(circles, arrows, u)
        public = [(edges[e][0], u[edges[e][0]]) for e in tree_p]
        base = erase(original, {x for x in original[0] if eid[x[0]] in tree_p})
        assert check(base) == 0
        star_pairs = [
            sorted({pid[x] for x in edges[e]})
            for e in range(len(edges))
            if e not in tree_p
        ]
        rng.shuffle(star_pairs)
        for kind in ("balanced", "irregular", "comb", "all crossing", "sibling pairs"):
            if kind == "all crossing":
                order = [x for pair in zip(*star_pairs) for x in pair]
            elif kind == "sibling pairs":
                order = [x for pair in star_pairs for x in pair]
            else:
                order = rng.sample(
                    [x for pair in star_pairs for x in pair], 2 * len(star_pairs)
                )
            tree = partition(order, kind, rng)
            record = encode(base, pid, eid, original, tree, rng, stats)
            recovered, info = replay(b, t, set(arrows), public, tree, record)
            assert recovered == list(u)
            stats.update(info)
            stats["replays"] += 1
    return stats


if __name__ == "__main__":
    random = Random(20261223)
    total = Counter()
    for example in (
        regina.Example3.threeSphere(),
        regina.Example3.bingsHouse(),
        regina.Example3.simplicialSphere(),
        regina.Example3.poincare(),
        regina.Triangulation3.fromIsoSig("hLLMMkbdedffggabafhjmg"),
    ):
        total.update(verify(example, random))
    assert total["forest rows"] == total["propagated"] > 0
    assert total["earlier bypasses"] and total["tree bypasses"]
    print(dict(total))
