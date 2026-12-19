"""Run uv run --offline --with regina python -B worklogs/verify_quadrangulate_matching.py."""

from collections import Counter
from random import Random

from verify_five_directed_returns import orbits, parts, plane
from verify_minimum_crossing_rank import balance, check_input
from verify_modular_interval_words import free
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive
from verify_universal_order_three_pin import connect, flag_matchings, regina, successor


def vertices(rot):
    # Use one-based opposite signs for inverse letters. Even and odd names
    # distinguish the two shores independently of the current size.
    return tuple(
        [2 * orbit[i] + 1 + j for i in range(len(p))]
        for j, p in enumerate(rot)
        for orbit in [orbits(p)]
    )


def circuits(rot):
    n = len(rot[0])
    walk = tuple(n + i for i in rot[0]) + rot[1]
    faces = [[(i // n, i % n) for i in row] for row in parts(walk)]
    lookup = {dart: k for k, row in enumerate(faces) for dart in row}
    assert len(faces) == cycles(mul(*rot)) == n // 2
    assert sum(len(row) for row in faces) == 2 * n
    return faces, lookup


def equation(labels, i, j):
    a, b = labels
    return [-a[i], a[j], -b[j], b[i]]


def split(rot, x, shore, a, b, z, stats):
    """Corners follow incoming darts a,b at the split end and z opposite."""
    n = len(x)
    s, t = shore, 1 - shore
    old = vertices(rot)
    faces, where = circuits(rot)
    assert old[s][a] == old[s][b]
    long = where[s, a]
    other = where[s, b]
    assert long != other and where[t, z] == long
    f = faces[long]
    d = (f.index((t, z)) - f.index((s, a))) % len(f)
    assert d % 2 == 1
    stats["adjacent"] += d == 1 or d == len(f) - 1
    stats["consecutive"] += rot[s][a] == b or rot[s][b] == a
    stats["repeated"] += sum(u == s and old[s][i] == old[s][a] for u, i in f) > 1

    u, v = n, n + 1
    p, q = rot[s], rot[t]
    left = list(p) + [p[b], p[a]]
    left[a], left[b] = u, v
    right = list(q) + [q[z], u]
    right[z] = v
    out = [None, None]
    out[s], out[t] = tuple(left), tuple(right)
    out = tuple(out)
    y = x + (v, u)
    assert plane(out[0], inv(out[1])) and transitive(*out)
    assert all(plane(r, y) and transitive(r, y) for r in out)
    assert cycles(out[s]) == cycles(p) + 1 and cycles(out[t]) == cycles(q)

    # The fresh word identifies exactly the two parts of the old vertex.
    new = vertices(out)
    assert new[t][u] == new[t][v] and new[s][u] != new[s][v]
    fresh = free(equation(new, u, v))
    assert len(fresh) == 2 and fresh[0] * fresh[1] < 0
    assert set(map(abs, fresh)) == {new[s][u], new[s][v]}
    rename = {new[k][i]: old[k][i] for k in (0, 1) for i in range(n)}
    assert len(rename) == sum(map(cycles, out))
    assert rename[new[s][u]] == rename[new[s][v]] == old[s][a]
    for i, j in parts(x):
        restored = [rename[abs(w)] * (1 if w > 0 else -1) for w in equation(new, i, j)]
        assert restored == equation(old, i, j)

    after, index = circuits(out)
    assert index[s, b] == index[t, v] == index[s, u]
    assert index[s, a] == index[t, u]
    assert index[t, z] == index[s, v]
    expected = Counter(map(len, faces))
    expected.subtract((len(f), len(faces[other])))
    expected.update((d + 1, len(f) - d + 1, len(faces[other]) + 2))
    assert Counter(map(len, after)) == +expected
    assert len(after[index[s, b]]) == len(faces[other]) + 2
    assert len(after[index[s, a]]) == len(f) - d + 1
    assert len(after[index[t, z]]) == d + 1
    return out, y


def readback(rot, x, marks):
    """Skip loop insertions, cross the marked split edges on their own shore."""
    old = [i for i in range(len(x)) if i not in marks]
    idx = {i: j for j, i in enumerate(old)}
    restored = []
    for s, p in enumerate(rot):
        row = []
        for i in old:
            j = p[i]
            steps = 0
            while j in marks:
                assert marks[j] == marks[x[j]]
                j = p[x[j] if marks[j] == s else j]
                steps += 1
                assert steps <= len(x)
            row.append(idx[j])
        restored.append(tuple(row))
    return restored[0], inv(restored[1]), tuple(idx[x[i]] for i in old)


def incident(rot, root, faces):
    hub = set(next(row for row in parts(rot[0]) if root in row))
    corners = [[i for side, i in f if side == 0 and i in hub] for f in faces]
    return hub, corners


def merge(rot, x, marks, original, rng, stats, side):
    t = 1 - side
    start = len(x) // 2
    y = mul(inv(rot[side]), inv(rot[t]))
    z = mul(inv(rot[t]), inv(rot[side]))
    count = len(parts(x, y))
    untouched = len(parts(x, z))
    assert all(len(row) == 2 for row in parts(y))
    while count > 1:
        n = len(x)
        old = parts(x, y)
        other = parts(x, z)
        owners = {i: min(row) for row in old for i in row}
        choices = [
            (a, b)
            for row in parts(rot[side])
            for a in row
            for b in row
            if owners[a] != owners[b]
        ]
        assert choices
        a, b = rng.choice(choices)
        u, v, r, s = range(n, n + 4)
        A = rot[side]
        z0 = A[y[a]]
        marks[u] = marks[v] = side
        mid, mid_x = split(rot, x, side, a, b, z0, stats)
        faces, ids = circuits(mid)
        f = faces[ids[t, v]]
        assert len(f) == 6 and len(faces[ids[t, u]]) == 2
        assert f[(f.index((t, v)) + 3) % 6] == (side, y[b])
        assert readback(mid, mid_x, marks) == original
        marks[r] = marks[s] = t
        rot, x = split(mid, mid_x, t, v, u, y[b], stats)
        assert x[u] == v and x[r] == s
        fresh = mul(inv(rot[side]), inv(rot[t]))
        dual = mul(inv(rot[t]), inv(rot[side]))
        keep = [row for row in parts(y) if a not in row and b not in row]
        assert fresh == perm(n + 4, *keep, (a, s), (r, b), (u, y[b]), (v, y[a]))
        keep = [row for row in parts(z) if A[a] not in row and A[b] not in row]
        assert dual == perm(
            n + 4, *keep, (u, r), (v, A[y[b]]), (A[b], s), (A[a], A[y[a]])
        )
        old_sets = {frozenset(row) for row in old}
        joined = set(range(n, n + 4))
        for row in old:
            if a in row or b in row:
                old_sets.remove(frozenset(row))
                joined.update(row)
        assert {frozenset(row) for row in parts(x, fresh)} == old_sets | {
            frozenset(joined)
        }
        untouched_sets = {
            frozenset(row + ([u, v, r, s] if A[b] in row else [])) for row in other
        }
        assert {frozenset(row) for row in parts(x, dual)} == untouched_sets
        y, z = fresh, dual
        count -= 1
        assert len(parts(x, y)) == count and len(parts(x, z)) == untouched
        assert readback(rot, x, marks) == original
        stats["dual" if side else "merges"] += 1
    assert len(x) // 2 <= 3 * start - 2
    assert transitive(x, y) and all(len(row) == 2 for row in parts(y))
    return rot, x


def convert(a, d, x, rng, stats):
    original = (a, d, x)
    start = len(x) // 2
    assert cycles(a) + cycles(d) == start + 2
    rot = (a, inv(d))
    root = rng.randrange(len(x))
    marks = {}
    while True:
        faces, where = circuits(rot)
        _, corners = incident(rot, root, faces)
        missing = sum(not z for z in corners)
        if not missing:
            break
        # Across an edge i, the two incoming corners on the second shore
        # are i and the predecessor of i in its vertex rotation.
        prev = inv(rot[1])
        choices = []
        for i in range(len(x)):
            j = prev[i]
            left, right = where[1, i], where[1, j]
            assert right == where[0, i]
            if bool(corners[left]) != bool(corners[right]):
                choices.append((i, j) if corners[left] else (j, i))
        assert choices
        i, j = rng.choice(choices)
        z = rng.choice(corners[where[1, i]])
        marks[len(x)] = marks[len(x) + 1] = 1
        rot, x = split(rot, x, 1, i, j, z, stats)
        stats["reach"] += 1
        new, _ = circuits(rot)
        _, corners = incident(rot, root, new)
        assert sum(not w for w in corners) == missing - 1
        assert readback(rot, x, marks) == original
    middle = len(x) // 2
    assert middle <= 2 * start - 1
    while True:
        faces, where = circuits(rot)
        hub, corners = incident(rot, root, faces)
        assert all(len(f) == 4 or corners[k] for k, f in enumerate(faces))
        lengths = [len(f) for f in faces]
        if all(k == 4 for k in lengths):
            break
        row = next(row for row in parts(rot[0]) if root in row)
        visible = [i for i in row if lengths[where[0, i]] != 4]
        choices = [
            (i, j)
            for i, j in zip(visible, visible[1:] + visible[:1])
            if lengths[where[0, i]] > 4 and lengths[where[0, j]] == 2
        ]
        assert choices
        i, j = rng.choice(choices)
        f = faces[where[0, i]]
        side, z = f[(f.index((0, i)) + 3) % len(f)]
        assert side == 1
        assert i in hub and j in hub
        if rot[0][i] != j:
            stats["skipped"] += 1
        marks[len(x)] = marks[len(x) + 1] = 0
        rot, x = split(rot, x, 0, i, j, z, stats)
        root = i
        stats["shrink"] += 1
        new, _ = circuits(rot)
        assert sum(len(r) == 2 for r in new) == lengths.count(2) - 1
        assert readback(rot, x, marks) == original
    assert len(x) // 2 <= 2 * middle - 1
    quad = len(x) // 2
    y, z = (mul(inv(rot[i]), inv(rot[1 - i])) for i in (0, 1))
    joins = len(parts(x, y)) + len(parts(x, z)) - 2
    # The two opposite identifications make every quadrangle even. A
    # function constant also on X therefore comes from vertex potentials.
    for i in range(len(x)):
        a = rot[0]
        assert z[a[i]] == a[y[i]]
        assert {(s, j) for s, j in faces[where[0, i]]} == {
            (0, i),
            (1, a[i]),
            (0, y[i]),
            (1, a[y[i]]),
        }
    assert transitive(x, y, z)
    assert joins <= quad - 1
    for side in (0, 1):
        rot, x = merge(rot, x, marks, original, rng, stats, side)
    assert len(x) // 2 == quad + 2 * joins <= 3 * quad - 2 <= 12 * start - 11
    assert all(transitive(x, mul(inv(rot[i]), inv(rot[1 - i]))) for i in (0, 1))
    check_input(rot[0], inv(rot[1]), x)
    assert cycles(rot[0]) + cycles(rot[1]) == len(x) // 2 + 2
    assert all(len(row) == 2 for row in parts(mul(rot[0], rot[1])))
    assert readback(rot, x, marks) == original
    # Forget all age and insertion order information, then recover the
    # old action up to the induced renaming on its unmarked sites.
    lab = tuple(rng.sample(range(len(x)), len(x)))
    renamed = tuple(mul(lab, w, inv(lab)) for w in (*rot, x))
    labels = {lab[i]: side for i, side in marks.items()}
    restored = readback(renamed[:2], renamed[2], labels)
    names = tuple(sorted(range(2 * start), key=lab.__getitem__))
    assert restored == tuple(mul(inv(names), w, names) for w in original)
    stats["examples"] += 1


def main():
    rng = Random(490)
    counts = Counter()
    for m in (1, 2, 3, 4, 7, 10):
        p = tuple(range(2 * m))
        x = perm(2 * m, *zip(p[::2], p[1::2]))
        for s in sorted({0, m // 2, m}):
            a = perm(2 * m, p[2 * s :] + p[: 2 * s : 2])
            d = successor(list(p))
            data = balance(a, d, x, rng)
            for _ in range(2):
                convert(*data, rng, counts)
                convert(data[1], data[0], data[2], rng, counts)
    for tri in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        data = balance(*connect(*flag_matchings(tri)), rng)
        convert(*data, rng, counts)
        convert(data[1], data[0], data[2], rng, counts)
    assert all(
        counts[key]
        for key in (
            "adjacent",
            "consecutive",
            "repeated",
            "skipped",
            "shrink",
            "reach",
            "merges",
            "dual",
        )
    )
    print("Reversible quadrangulation by paired splits", dict(counts))


if __name__ == "__main__":
    main()
