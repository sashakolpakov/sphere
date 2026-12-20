"""Check the direct product test on the graph of a rooted matching."""

from itertools import product
from random import Random

from verify_all_commuting_registers import based, invariants
from verify_alternating_paired_products import back, read, table
from verify_neutral_letter_orders import matching
from verify_single_group_walks import single
from verify_two_block_orders import connect, cycles, nc, reduce


def classes(items):
    parent = {x: x for x in items}

    def root(x):
        while x != parent[x]:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def join(a, b):
        a, b = root(a), root(b)
        if a == b:
            return False
        parent[a] = b
        return True

    return root, join


def invol(pairs):
    t = {}
    for a, b in pairs:
        connect(t, a, b)
    return t


def coordinate(dart, lam, slots, j, genus):
    # L_* vertices from the components of T on corners.
    indices = range(len(lam))
    row = [(i, k) for i in indices for k in range(slots[i])]
    assert nc(row, j)
    root, join = classes((i, k) for i in indices for k in range(1 + slots[i]))
    for i in indices:
        join((i, slots[i]), ((i + 1) % len(lam), 0))
    for (i, k), (x, t) in j.items():
        join((i, k), (x, t + 1))
    corners = [(i, k) for i in indices for k in range(1 + slots[i])]
    assert len({root(c) for c in corners}) == 1 + len(row) // 2
    for i, k in corners:
        join((i, k), (lam[i], slots[i] - k))

    def flip(pos):
        i, k = pos
        return lam[i], slots[i] - 1 - k

    reps = {root(x) for x in corners}
    _, merge = classes(reps)
    rank = 0
    letters = {}
    words = []
    marks = {}

    for a in row:
        if a in letters:
            continue
        start, end = root(a), root((a[0], a[1] + 1))
        letter = 0
        if not merge(start, end):
            rank += 1
            letter = rank
        t = a
        word = []
        while t not in letters:
            assert root(t) == start and root((t[0], t[1] + 1)) == end
            i = t[0]
            marks[t] = marks[flip(t)] = (len(words), len(word))
            word.append(dart[i])
            letters[t] = letter
            letters[flip(t)] = -letter
            t = j[flip(t)]
        assert t == a
        words.append(word)

    assert rank == len(words) - len(reps) + 1 <= genus
    assert reduce([letters[t] for t in row if letters[t]]) == []
    paths = []
    for i in indices:
        paths.append([letters[i, k] for k in range(slots[i]) if letters[i, k]])
    for i, p in enumerate(paths):
        assert paths[lam[i]] == [-x for x in reversed(p)]
    return words, marks, rank, paths


def value(row, x):
    return read(x[i - 1] if i > 0 else back[x[-i - 1]] for i in row)


def images(paths, rank, lam):
    """All S3 projections evaluated on loops from paired prefixes."""
    out = set()
    for x in product(range(6), repeat=rank):
        p = [0]
        for row in paths:
            p.append(table[p[-1]][value(row, x)])
        assert p.pop() == 0
        out.add(
            tuple(
                table[p[i]][back[p[(lam[i] + 1) % len(lam)]]]
                for i in range(len(lam))
                if i < lam[i]
            )
        )
    assert len(out) == 6**rank
    return out


def compare(lam, data, actual=False, full=False):
    r = len(lam) // 2
    ids = range(2 * r)
    pos = [i for i in ids if i < lam[i]]
    dart = {i: k + 1 for k, i in enumerate(pos)}
    dart.update({lam[i]: -dart[i] for i in pos})
    p = {i: (lam[i] + 1) % (2 * r) for i in ids}
    faces = list(cycles(p))
    genus = (r + 1 - len(faces)) // 2
    assert 2 * genus == r + 1 - len(faces)
    words = []
    left = {}
    right = {}
    for face in faces:
        for k, i in enumerate(face):
            left[i] = right[lam[i]] = (len(words), k)
        words.append([dart[i] for i in face])
    cols = []
    for widths, j in data:
        rows, marks, rank, paths = coordinate(dart, lam, widths, j, genus)
        cols.append(
            (rank, paths, {k: (len(words) + i, t) for k, (i, t) in marks.items()})
        )
        words.extend(rows)
    orders = []
    for i in pos:
        local = [
            (a, k)
            for a, row in enumerate(words)
            for k, x in enumerate(row)
            if abs(x) == dart[i]
        ]
        rotation = (
            [left[i]]
            + [cols[0][2][i, k] for k in range(data[0][0][i])]
            + [right[i]]
            + [cols[1][2][i, k] for k in reversed(range(data[1][0][i]))]
        )
        orders.append([local.index(t) for t in rotation])
    moves = single(words, orders)
    assert len(moves[0]) == 4 * r + sum(sum(w) for w, j in data)
    if actual:
        returns = based(moves, [(1,), (2,), (3,), (1, 2), (1, 3), (-2, 3)])
        assert invariants(r, words) == invariants(3 * len(moves[0]), returns)

    if all(rank == genus for rank, _, _ in cols):
        if full:
            a, b = [images(paths, genus, lam) for rank, paths, _ in cols]
            assert {
                x
                for x in product(range(6), repeat=r)
                if all(value(row, x) == 0 for row in words)
            } == a & b
        return True
    assert invariants(r, words)[0] > 0
    return False


def random_input(r, rng):
    points = rng.sample(range(2 * r), 2 * r)
    lam = invol(zip(points[::2], points[1::2], strict=True))
    data = []
    for _ in range(2):
        widths = [0] * (2 * r)
        for i in points[::2]:
            widths[i] = widths[lam[i]] = rng.randrange(4)
        row = [(i, k) for i, a in enumerate(widths) for k in range(a)]
        data.append((widths, invol(matching(row, rng))))
    return lam, data


def triple(n, rng):
    sides = [[], []]
    roles = rng.sample(range(2 * n), 2 * n)
    active = {r: i + 2 * n for i, r in enumerate(roles[:n])}
    active.update({r: i + 2 * n for i, r in enumerate(roles[n:])})
    for i in range(2 * n):
        for k, row in enumerate(sides):
            row.append(i)
            if (i in roles[:n]) == bool(k):
                row.append(active[i])
    length = [rng.randrange(4) for i in range(2 * n)] + [3] * n
    length[0] += sum(length) % 2
    orig = []
    for row in sides:
        orig.append(
            invol(matching([(i, t) for i in row for t in range(length[i])], rng))
        )
    u = sides[0][:0:-1] + sides[1][1:]
    lam = {
        i: next(j for j, x in enumerate(u) if x == label and i != j)
        for i, label in enumerate(u)
    }
    p = {i: (j + 1) % len(u) for i, j in lam.items()}
    assert len(list(cycles(p))) == n

    v = [int(i < 2 * n) for i in u]
    jv = {(i, 0): (lam[i], 0) for i, w in enumerate(v) if w}
    w = [length[i] for i in u]
    jw = {}

    def locate(k, s):
        i, t = s
        return (
            (sides[k].index(i) + len(sides[0]) - 2)
            if k
            else (len(sides[0]) - 1 - sides[k].index(i)),
            t if k else length[i] - 1 - t,
        )

    for k, row in enumerate(orig):
        for a, b in row.items():
            if a[0] == 0:
                continue
            h = k
            while b[0] == 0:
                h = 1 - h
                b = orig[h][b]
            jw[locate(k, a)] = locate(h, b)
    for k, row in enumerate(orig):
        for s in row:
            if s[0] == 0:
                continue
            a = locate(k, s)
            b = locate(1 - k, s)
            assert (lam[a[0]], w[a[0]] - a[1] - 1) == b
    return lam, [(v, jv), (w, jw)]


def main():
    rng = Random(200812)
    tests = set()
    for r in range(1, 9):
        for s in range(16):
            lam, data = random_input(r, rng)
            tests.add(compare(lam, data, actual=s == 0, full=r <= 4))
    assert tests == {True, False}
    for n in (1, 2, 3, 4, 8, 19):
        for s in range(7):
            lam, data = triple(n, rng)
            compare(lam, data, actual=n <= 3 and not s, full=n == 1)
    print(
        "Corner ranks, product coordinates, six returns and neutral elimination verified."
    )


if __name__ == "__main__":
    main()
