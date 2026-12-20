"""Directed tree choices on two matching orders, including the inverse reading."""

from itertools import combinations
from random import Random

from verify_cross_cycle_label_exchanges import smith
from verify_residue_complements import cycles, inv, mul, prefix
from verify_sparse_transfer import cyc, find, forest, orbits, rotation_check


def clock(n):
    return tuple((i + 1) % n for i in range(n))


def presentation(gens, words):
    """Free abelian rank and nonunit Smith factors."""
    idx = {g: i for i, g in enumerate(sorted(gens))}
    rows = []
    for w in words:
        row = [0] * len(idx)
        for x in w:
            row[idx[abs(x)]] += 1 if x > 0 else -1
        rows.append(row)
    diag = smith(rows)
    return len(idx) - len(diag), tuple(v for v in diag if v > 1)


def coefficient(p, d):
    n = len(d)
    edges = {}
    for i in range(n):
        edges[i + 1] = (i, n + i)
        edges[n + i + 1] = (i, n + d[i])
        edges[2 * n + i + 1] = (n + i, p[i])
    # Rotation at both ends of a square exchanges its two sides.
    rho = {}
    for i in range(n):
        a, b, c = i + 1, n + i + 1, n + d[i] + 1
        rho.update({a: b, b: a, -a: -c, -c: -a})
    faces = orbits({a: rho[-a] for a in rho})
    assert len(faces) == n and all(len(f) == 4 for f in faces)
    return edges, faces


def make_words(p, d, rng, mode):
    n = len(d)
    edges, faces = coefficient(p, d)
    rows = []
    occ = {}
    face_slot = {}
    by_edge = {e: [] for e in edges}
    for f in faces:
        w = []
        for a in f:
            face_slot[a] = len(occ)
            w.append(len(occ))
            occ[len(occ)] = a
        rows.append(w)
    letter = {}
    for j, (a, b) in enumerate(cycles(d), 1):
        letter[a] = j
        letter[b] = -j
    # Stages from empty to full, then back with the other ordering.
    order = list(cycles(d))
    rng.shuffle(order)
    back = order.copy()
    rng.shuffle(back)
    s = list(range(n))
    relative = []
    ends = []
    for t, (a, b) in enumerate(order + back):
        for c in cycles(mul(p, s)):
            if t not in (0, n // 2) and rng.randrange(4) < mode:
                continue
            relative.append([letter[i] for i in c if s[i] != i])
            w = []
            for i in c:
                for e in (1 + i + n * (s[i] != i), 2 * n + 1 + s[i]):
                    by_edge[e].append(len(occ))
                    w.append(len(occ))
                    occ[len(occ)] = e
            rows.append(w)
            if t in (0, n // 2):
                ends.append(w)
        s[a], s[b] = s[b], s[a]
    assert s == list(range(n)) and len(ends) == 2
    orders = {}
    for e in edges:
        if e <= 2 * n:
            # The unswitched state uses the *cyclic* interval through time zero.
            uses = by_edge[e]
            if e <= n:
                switched = n + e
                first = by_edge[switched][0]
                uses = [u for u in uses if u > first] + [u for u in uses if u < first]
            orders[e] = [face_slot[e], *uses, face_slot[-e]]
        else:
            orders[e] = by_edge[e]
        orders[-e] = orders[e][::-1]
    assert rotation_check(rows, occ, orders, set(), edges, n) == len(occ)
    return (
        edges,
        faces,
        rows,
        occ,
        orders,
        ends,
        presentation(range(1, n // 2 + 1), relative),
    )


def trees(edges, n, rng):
    moving = list(range(2 * n + 1, 3 * n + 1))
    coeff = list(range(1, 2 * n + 1))
    if n == 4:
        for chosen in combinations(coeff, n - 1):
            parents = list(range(2 * n))
            for e in moving + list(chosen):
                a, b = (find(parents, v) for v in edges[e])
                if a == b:
                    break
                parents[a] = b
            else:
                yield set(moving).union(chosen)
    else:
        yield forest(edges, moving + coeff, n)
        yield forest(edges, moving + coeff[::-1], n)
        for _ in range(3):
            rng.shuffle(coeff)
            yield forest(edges, moving + coeff, n)


def end_permutation(row, mark, n):
    a = list(range(n))
    seq = [mark[e] for e in row]
    for i, v in enumerate(seq):
        a[v] = seq[(i + 1) % len(seq)]
    return tuple(a), set(seq)


def check(p, d, rng, mode, profile):
    n = len(p)
    edges, faces, rows, occ, orders, ends, expected = make_words(p, d, rng, mode)
    seen = set()
    for tree in trees(edges, n, rng):
        if frozenset(tree) in seen:
            continue
        seen.add(frozenset(tree))
        kept = set(edges) - tree
        assert len(kept) == n + 1 and max(kept) <= 2 * n
        active = [[occ[u] for u in w if abs(occ[u]) in kept] for w in rows]
        assert presentation(kept, active) == expected
        charge = sum(len(w) for w in active[len(faces) :])
        assert rotation_check(rows, occ, orders, tree, edges, n) == 2 * (n + 1) + charge

        # Reconstruct after arbitrary renaming, using just one oriented face
        # per surviving square, the two marked endpoints and inverse F.
        new = list(kept)
        rng.shuffle(new)
        rename = {x: i + 1 for i, x in enumerate(new)}
        chords = {}
        for face in faces:
            block = frozenset(rename[abs(x)] for x in face if abs(x) in kept)
            assert block
            chords[block] = {(abs(x) - 1) % n for x in face}
            profile["squares"].add(len(block))
        assert len(chords) == n // 2
        recovered = [None] * n
        mark = {}
        for block, pair in chords.items():
            # Finite information at this square: its missing sides,
            # choice of direction and origin. Keep the original names
            # here only to make the comparison independent of a relabelling.
            a, b = sorted(pair)
            recovered[a], recovered[b] = b, a
            for e in block:
                mark[e] = (new[e - 1] - 1) % n
        assert tuple(recovered) == d
        (u, left), (v, right) = [
            end_permutation([rename[occ[x]] for x in w if occ[x] in kept], mark, n)
            for w in ends
        ]
        assert left == {i for i in range(n) if i + 1 in kept}
        assert right == {i for i in range(n) if n + i + 1 in kept}
        assert len(left) + len(right) == n + 1
        profile["sites"].update((i in left) + (i in right) for i in range(n))
        f = mul(p, inv(u))
        g = mul(p, d, inv(v))
        assert all(len(left.intersection(c)) == 1 for c in cycles(f))
        assert all(len(right.intersection(c)) == 1 for c in cycles(g))
        k = mul(u, tuple(recovered), inv(v))
        assert mul(inv(f), g) == k and len(cycles(k)) == 1
        assert prefix(inv(f), k)
        # Root the long cycle, record the prefix by its partition.
        blocks = {frozenset(c) for c in cycles(inv(f))}
        row = cycles(k)[0]
        back = cyc([[i for i in row if i in block] for block in blocks])
        code = tuple(back[i] for i in range(n))
        assert mul(inv(code), u) == p
    return len(seen)


def main():
    rng = Random(253762)
    count = 0
    profile = {"squares": set(), "sites": set()}
    for n in (4, 8, 12, 16, 20, 24):
        p = clock(n)
        for _ in range(5):
            while True:
                s = rng.sample(range(n), n)
                pairs = [s[i : i + 2] for i in range(0, n, 2)]
                dct = cyc(pairs)
                d = tuple(dct[i] for i in range(n))
                if len(cycles(mul(p, d))) == 1:
                    break
            for mode in (0, 2, 4):
                count += check(p, d, rng, mode, profile)
    assert profile == {"squares": {1, 2, 3, 4}, "sites": {0, 1, 2}}
    print(
        f"Checked {count} directed trees including both orders, link rotations, Smith factors and inverse readings."
    )


if __name__ == "__main__":
    main()
