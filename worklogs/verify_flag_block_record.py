"""Check block records on actual flag actions, including the dynamic decoder.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_flag_block_record.py
"""

from collections import Counter, defaultdict
from functools import reduce
from math import factorial, prod
from operator import xor
from random import Random

from verify_disagreement_cycles import rank
from verify_flag_disagreement_incidence import closure
from verify_flag_origami_realization import flag_matchings
from verify_residual_flag_actions import forest, inverse, orbits, product, regina


def components(vertices, links):
    """Label a component by its least vertex."""
    adj = {i: set() for i in vertices}
    for i, j in links:
        adj[i].add(j)
        adj[j].add(i)
    ids = {}
    for i in sorted(adj):
        if i not in ids:
            todo = [i]
            ids[i] = i
            for j in todo:
                for k in adj[j]:
                    if k not in ids:
                        ids[k] = i
                        todo.append(k)
    return ids


def block_graph(b, pid, marks, known):
    """Vertices are marked directed b^-1 arrows, indexed by tail.

    A head and a tail at the same name are separate ports. Only local
    ports enter a p-cycle star. A through port needs a known u value.
    """
    bi = inverse(b)
    star, links, pending = {}, [], set()
    for i, (local_tail, local_head) in marks.items():
        for name, local, tail in ((i, local_tail, True), (bi[i], local_head, False)):
            if local:
                links.append((i, star.setdefault(pid[name], i)))
            elif name not in known:
                pending.add(i)
            else:
                j = b[known[name]] if tail else known[name]
                assert not marks[j][int(tail)]
                links.append((i, j))
    ids = components(marks, links)
    return ids, {z: ids[i] for z, i in star.items()}, {ids[i] for i in pending}


def run(
    b,
    t,
    marks,
    binary_arrows,
    representatives,
    seeds,
    stream,
    reference=None,
    rng=None,
    split=True,
):
    """Write using the reference, then replay with only public data.

    representatives maps each marked p-cycle to a single name on it.
    Each transmitted pair is indexed within the current closed component.
    """
    bi = inverse(b)
    p = product(bi, t)
    pi = inverse(p)
    pid, circles = orbits(p)
    known = {}
    out = []
    source = iter(stream)
    stats = Counter()
    marks = dict(marks)
    pending_reps = set(representatives)
    spent = 0
    if reference:
        u, owner, classes = reference
        unerased = set(classes.values())

    def install(i, j):
        assert pid[i] != pid[j]
        assert len(circles[pid[i]]) == len(circles[pid[j]])
        for _ in circles[pid[i]]:
            assert known.setdefault(i, j) == j
            assert known.setdefault(j, i) == i
            i, j = p[i], pi[j]

    def close():
        # Read b^-1,u,b^-1,u,b^-1 and close by the last u, from every name.
        while True:
            before = len(known)
            for i in range(len(b)):
                x = bi[i]
                if x in known:
                    y = bi[known[x]]
                    if y in known and i not in known:
                        install(i, bi[known[y]])
                        stats["forced"] += 1
            if len(known) == before:
                return

    def discover(first):
        """Traverse the marked binary tree from a paired representative.

        For each known local crossing, walk both ways to the other local
        crossing. A through turn can only be the supplied step of this row.
        """
        todo = [first]
        reached = {first}
        for z in todo:
            for x in circles[z]:
                assert x in known
                other = pid[known[x]]
                if other not in reached:
                    reached.add(other)
                    todo.append(other)
                if b[x] not in binary_arrows or not marks[b[x]][1]:
                    continue
                # x is a local head. Its paired tail is known[x].
                forward = known[x]
                backward = b[x]
                assert forward in binary_arrows and marks[forward][0]
                if not marks[forward][1]:
                    forward = known[bi[forward]]
                    stats["binary bypasses"] += 1
                if not marks[backward][0]:
                    backward = b[known[backward]]
                    stats["binary bypasses"] += 1
                assert forward in binary_arrows and backward in binary_arrows
                assert marks[forward][1] and marks[backward][0]
                y = bi[forward]
                assert known[y] == backward
                if pid[y] not in reached:
                    reached.add(pid[y])
                    todo.append(pid[y])
        return reached

    for i, j in seeds:
        install(i, j)
    close()
    while pending_reps:
        ids, stars, waiting = block_graph(b, pid, marks, known)
        closed = set(stars.values()) - waiting
        assert closed
        stats["waits"] += bool(waiting)
        c = min(closed)
        selected = sorted(z for z in pending_reps if stars[z] == c)
        assert selected and len(selected) % 2 == 0
        stats["components"] += 1
        stats["nontrivial components"] += len(selected) > 2
        if reference:
            # A closed component stays closed, even with all other through
            # turns installed, and includes both stars of every label in it.
            full, old_stars, waiting_all = block_graph(
                b, pid, marks, dict(enumerate(u))
            )
            assert not waiting_all
            assert {j for j in ids if ids[j] == c} == {j for j in full if full[j] == c}
            assert all(
                old_stars[q] == old_stars[pid[u[circles[q][0]]]] for q in old_stars
            )
            assert {classes[q] for q in old_stars} == unerased
            assert len({owner[classes[q]] for q in selected}) == 1
            available = list(range(len(selected)))
            pairs = []
            r = len(selected) // 2
            count = rng.randint(1, r) if split else r
            for _ in range(count):
                i = rng.choice(available)
                available.remove(i)
                q = pid[u[representatives[selected[i]]]]
                j = selected.index(q)
                available.remove(j)
                pairs.append((i, j))
            out.append(pairs)
        else:
            pairs = next(source)
        assert 0 < len(pairs) <= len(selected) // 2
        spent += len(pairs)
        stats["partial erasures"] += 2 * len(pairs) < len(selected)
        for i, j in pairs:
            z, q = selected[i], selected[j]
            install(representatives[z], representatives[q])
            pending_reps.remove(z)
            pending_reps.remove(q)
        close()
        erased = set()
        for i, j in pairs:
            x, y = selected[i], selected[j]
            part = discover(x)
            assert y in part and not part & erased
            assert all(stars[z] == c for z in part)
            erased.update(part)
            stats["nontrivial tree scans"] += len(part) > 2
            if reference:
                key = classes[x]
                assert part == {z for z in classes if classes[z] == key}
                unerased.remove(key)
        for j, (tail, head) in marks.items():
            marks[j] = tail and pid[j] not in erased, head and pid[bi[j]] not in erased
        if reference:
            _, new_stars, _ = block_graph(b, pid, marks, dict(enumerate(u)))
            assert new_stars.keys() == old_stars.keys() - erased
            fibres = defaultdict(set)
            for z in new_stars:
                fibres[new_stars[z]].add(old_stars[z])
                assert new_stars[z] == new_stars[pid[u[circles[z][0]]]]
            assert all(len(labels) == 1 for labels in fibres.values())
            stats["in-run splits"] += len([v for v in fibres.values() if c in v]) > 1
    assert next(source, None) is None
    assert not any(tail or head for tail, head in marks.values())
    assert len(known) == len(b) and 2 * spent == len(representatives)
    return [known[i] for i in range(len(b))], out, stats


def minor(rows, classes, bits):
    """Greedy independent row choice and a nonzero determinant term."""
    mask = sum(1 << x for x in classes)
    chosen, values = [], []
    for i in rows:
        v = bits[i] & mask
        if rank(values + [v]) > len(values):
            chosen.append(i)
            values.append(v)
    assert len(chosen) == len(classes)
    matching = {}

    def augment(i, used):
        for x in sorted(classes - used):
            if bits[i] >> x & 1:
                used.add(x)
                if x not in matching or augment(matching[x], used):
                    matching[x] = i
                    return True
        return False

    for i in chosen:
        assert augment(i, set())
    return matching


def ordered_blocks(matching, slots):
    """Topologically order SCCs using actual occurrences, even repeated ones."""
    reach = {x: {x} for x in matching}
    for x, i in matching.items():
        for y in slots[i]:
            if y in matching:
                reach[y].add(x)
    for k in matching:
        for x in matching:
            if k in reach[x]:
                reach[x].update(reach[k])
    # Strict reachability decreases the number of reachable vertices.
    return {
        x: (-len(reach[x]), min(y for y in reach[x] if x in reach[y])) for x in matching
    }


def verify(tri, rng):
    a, u, v = flag_matchings(tri)
    b, t = product(inverse(a), u), product(inverse(a), v)
    bi = inverse(b)
    pid, _ = orbits(product(bi, t))
    vertex, vertices = orbits(b, t)
    eid, edges = orbits(u, v)
    _, rows = orbits(a, t)
    graph_p = [(vertex[e[0]], vertex[u[e[0]]]) for e in edges]
    stats = Counter()

    def verify_trial(trial):
        indices = list(range(len(edges)))
        rng.shuffle(indices)
        initial = forest(len(vertices), graph_p, indices)[0]
        if trial > 1:
            initial.update(indices[: rng.randrange(1 + len(indices) // 3)])
        start = [rng.choice(row) for row in rows]
        arrows = [(i, a[i], a[a[i]]) for i in start]
        raw = [[eid[i] for i in group] for group in arrows]
        supplied = closure(raw, initial)
        active = [i for i, row in enumerate(raw) if supplied.isdisjoint(row)]
        binary = [
            i for i, row in enumerate(raw) if sum(x in supplied for x in row) == 1
        ]
        rng.shuffle(active)
        rng.shuffle(binary)
        ll = [[x for x in raw[i] if x not in supplied] for i in binary]
        tree, names = forest(len(edges), ll)
        binary_rows = [binary[i] for i in sorted(tree)]
        private = {e: names[e] for e in range(len(edges)) if e not in supplied}
        classes = set(private.values())
        slots = {
            i: [private[e] for e in raw[i] if e in private]
            for i in active + binary_rows
        }
        bits = {i: reduce(xor, (1 << x for x in slots[i]), 0) for i in active}
        all_rows = list(minor(active, classes, bits).values())
        raw_by_class = {x: [e for e in private if private[e] == x] for x in classes}
        rep = {x: rng.choice(raw_by_class[x]) for x in classes}
        stats["nonsingleton classes"] += sum(
            len(es) > 1 for es in raw_by_class.values()
        )

        def make_record(remaining, scc=False, retain=False):
            # Rechoose an independent minor inside the original one after erasures.
            matched = minor(all_rows, remaining, bits)
            owner = ordered_blocks(matched, slots) if scc else {x: 0 for x in remaining}
            chosen = {i: owner[x] for x, i in matched.items()}
            if retain:
                # Keep the entire old set of rows still meeting a surviving class.
                assert not scc
                chosen = {i: 0 for i in all_rows if not remaining.isdisjoint(slots[i])}
            for i in binary_rows:
                if slots[i][0] in remaining:
                    chosen[i] = owner[slots[i][0]]
            links, marked, class_at = [], {}, {}
            for i, block in chosen.items():
                local = [x for x in slots[i] if owner.get(x) == block]
                assert local and all(owner[x] <= block for x in slots[i] if x in owner)
                links.extend((local[0], x) for x in local[1:])
                for j in arrows[i]:
                    assert j not in marked
                    marked[j] = tuple(
                        owner.get(private.get(eid[z])) == block for z in (j, bi[j])
                    )
                    class_at[j] = local[0]
            # Independently compare the star components to the full class incidence.
            incidence = components(remaining, links)
            ids, stars, waiting = block_graph(b, pid, marked, dict(enumerate(u)))
            assert not waiting
            image = {}
            for j, x in class_at.items():
                assert image.setdefault(incidence[x], ids[j]) == ids[j]
            assert (
                len(set(image.values())) == len(image) == len(set(incidence.values()))
            )
            for e, x in private.items():
                if x in remaining:
                    assert {stars[pid[j]] for j in edges[e]} == {image[incidence[x]]}
            assert prod(factorial(s) for s in Counter(incidence.values()).values()) <= (
                prod(factorial(s) for s in Counter(owner.values()).values())
            )
            reps = {}
            for x in remaining:
                j = rng.choice(edges[rep[x]])
                reps[pid[j]], reps[pid[u[j]]] = j, u[j]
            assert len(reps) == 2 * len(remaining)
            seeds = [
                (edges[e][0], u[edges[e][0]])
                for e in initial | {rep[x] for x in classes - remaining}
            ]
            binary_arrows = {j for i in binary_rows if i in chosen for j in arrows[i]}
            star_classes = {
                pid[j]: x
                for e, x in private.items()
                if x in remaining
                for j in edges[e]
            }
            public = (b, t, marked, binary_arrows, reps, seeds)
            first, stream, info = run(
                *public, (), (u, owner, star_classes), rng, split=not scc
            )
            recovered, _, replay = run(*public, stream)
            assert first == recovered == list(u)
            assert info == replay + Counter({"in-run splits": info["in-run splits"]})
            assert sum(map(len, stream)) == len(remaining)
            stats.update(info)
            stats["records"] += 1
            stats["erasures"] += bool(classes - remaining)
            return incidence, marked

        def refinement(big, little):
            old, old_marks = big
            new, marks = little
            assert marks.keys() <= old_marks.keys()
            assert all(
                not flag or old_marks[j][i]
                for j, flags in marks.items()
                for i, flag in enumerate(flags)
            )
            fibres = defaultdict(set)
            for x in new:
                fibres[new[x]].add(old[x])
            assert all(len(v) == 1 for v in fibres.values())
            return len(fibres) > len({old[x] for x in new})

        full = make_record(classes)
        cases = {}
        size = len(classes)
        masks = (
            range(1 << size)
            if size <= 7
            else [0, (1 << size) - 1] + [rng.getrandbits(size) for _ in range(32)]
        )
        for mask in masks:
            remaining = {x for i, x in enumerate(sorted(classes)) if mask >> i & 1}
            # Besides erasures, test keeping all surviving rows, then taking an
            # independent subminor, then refining by actual-occurrence SCCs.
            retained = make_record(remaining, retain=True)
            reduced = make_record(remaining)
            blocks = make_record(remaining, scc=True)
            refinement(full, retained)
            refinement(retained, reduced)
            refinement(reduced, blocks)
            stats["strict splits"] += refinement(full, blocks)
            cases[mask] = retained, reduced
        for larger, big in cases.items():
            for smaller, little in cases.items():
                if smaller != larger and smaller & larger == smaller:
                    for old, new in zip(big, little):
                        # With a fixed greedy order, a row independent of the
                        # preceding rows after restriction was independent before.
                        stats["nested splits"] += refinement(old, new)
                        stats["nested tests"] += 1

    for trial in range(8):
        verify_trial(trial)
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
    assert all(
        total[k]
        for k in (
            "strict splits",
            "nested splits",
            "waits",
            "in-run splits",
            "binary bypasses",
            "nontrivial tree scans",
            "nontrivial components",
            "nonsingleton classes",
            "erasures",
            "forced",
        )
    )
    print(dict(total))
