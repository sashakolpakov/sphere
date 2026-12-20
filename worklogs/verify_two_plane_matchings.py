"""Verify prefix recovery, the slot projection and deletion of dual rows."""

from itertools import combinations, permutations, product
from random import Random

from verify_folded_orders import cycles, noncrossing


def compose(a, b):
    return tuple(a[i] for i in b)


def inverse(a):
    out = [None] * len(a)
    for i, j in enumerate(a):
        out[j] = i
    return tuple(out)


def rotate(rows, n):
    p = [None] * n
    for row in rows:
        if row:
            for i, j in zip(row, row[1:] + row[:1]):
                p[i] = j
    return tuple(p)


def parts(p):
    return list(cycles(dict(enumerate(p))))


def c(p):
    return len(parts(p))


def orbits(n, edges):
    lab = list(range(n))
    for i, j in edges:
        if lab[i] != lab[j]:
            lab = [lab[i] if k == lab[j] else k for k in lab]
    return lab


def together(p, q):
    return orbits(len(p), [*enumerate(p), *enumerate(q)])


def planar(p, q):
    return (
        len(set(together(p, q))) == 1
        and c(p) + c(q) + c(compose(inverse(p), q)) == len(p) + 2
    )


def distance(p, q):
    return len(p) - c(compose(inverse(p), q))


def extend(r, m):
    cur = list(r)
    while c(cur) > 1:
        base = c(cur)
        diff = distance(cur, m)
        for i, j in combinations(range(len(cur)), 2):
            cur[i], cur[j] = cur[j], cur[i]
            if c(cur) == base - 1 and distance(cur, m) == diff - 1:
                break
            cur[i], cur[j] = cur[j], cur[i]
        else:
            raise AssertionError
    assert distance(r, cur) == c(r) - 1 and distance(m, cur) == c(m) - 1
    return cur


def rotations(n, minimum=1):
    if not n:
        yield ()
    for i in range(minimum, n + 1):
        for rest in rotations(n - i, i):
            yield (*range(1, i), 0, *(j + i for j in rest))


def matchings(indices):
    if not indices:
        yield []
        return
    i, *rest = indices
    for j in rest:
        for more in matchings([x for x in rest if x != j]):
            yield [[i, j], *more]


def words(r, m, n):
    name = {i: k for k, row in enumerate(parts(r)) for i in row}
    unseen = set(name)
    out = []
    while unseen:
        x = min(unseen)
        word = []
        while x in unseen:
            unseen.remove(x)
            word.append(x)
            x = n[x] if len(word) % 2 else m[x]
        assert x == word[0] and len(word) % 2 == 0
        out.append((word, [name[i] for i in word]))
    return out


def canonical(w):
    w = tuple(w)
    return min(a[k:] + a[:k] for a in (w, w[::-1]) for k in range(0, len(w), 2))


def check(r, m, n):
    p, q = compose(r, m), compose(r, n)
    lab = together(p, q)
    o = len(set(lab))
    rows = words(r, m, n)
    a = c(r)
    s = len(rows)
    assert s == c(compose(m, n)) // 2 and o >= s - a + 2
    ends = []
    parity = []
    for row, labels in rows:
        i = row[0]
        ends.append((lab[i], lab[r[i]]))
        assert all(
            (lab[j], lab[r[j]]) == ends[-1][:: (-1) ** t] for t, j in enumerate(row)
        )
        val = 0
        for j in labels:
            if j:
                val ^= 1 << (j - 1)
        parity.append(val)
    basis = {0}
    for v in parity:
        basis |= {x ^ v for x in basis}
    assert len(basis) <= 2 ** (s - o + 1)
    if o != s - a + 2:
        return 0
    # Each endpoint sees the same ordered walk or its inverse.
    name = {i: k for k, row in enumerate(parts(r)) for i in row}
    readings = []
    for cycle in parts(compose(inverse(p), q)):
        readings.append(canonical([k for i in cycle for k in (name[i], name[q[i]])]))
    assert sorted(readings) == sorted([canonical(labels) for _, labels in rows] * 2)
    # Test every spanning-tree erasure over S_3, without abelianizing.
    tests = []
    elements = list(permutations(range(3)))
    unit = elements[0]
    for values in product(elements, repeat=a - 1):
        x = (unit, *values)
        failed = set()
        for idx, (_, letters) in enumerate(rows):
            z = unit
            for j, i in enumerate(letters):
                z = compose(z, inverse(x[i]) if j % 2 else x[i])
            if z != unit:
                failed.add(idx)
        tests.append(failed)
    count = 0
    names = sorted(set(lab))
    for omitted in combinations(range(s), o - 1):
        labs = orbits(
            o, [(names.index(ends[k][0]), names.index(ends[k][1])) for k in omitted]
        )
        if len(set(labs)) != 1:
            continue
        count += 1
        assert all(not bad or bad.difference(omitted) for bad in tests)
    assert count
    return count


def project(random):
    # Insert repeated visits at arbitrary gaps, preserving noncrossing.
    # Give the opposite partition independent order, shifts and lengths.
    n = random.randrange(1, 20)
    block = [0]
    for j in range(1, n):
        i = random.randrange(j)
        block.insert(i, block[i] if random.randrange(2) else j)
    registered = [
        [i for i, b in enumerate(block) if b == key] for key in sorted(set(block))
    ]
    random.shuffle(registered)
    slots = {}
    ell = 0
    for i in range(n):
        for bank in (0, 1):
            stop = ell + random.randrange(4)
            slots[i, bank] = list(range(ell, stop))
            ell = stop
    if ell % 2:
        slots[n - 1, 1].append(ell)
        ell += 1
    if not ell:
        return
    first = []
    second = []
    for row in registered:
        first.append([t for j in row for a in (0, 1) for t in slots[j, a]])
        shift = random.randrange(len(row))
        out = []
        for step in range(len(row)):
            j = row[shift - step]
            k = row[shift - step - 1]
            out += slots[j, 0][::-1] + slots[k, 1][::-1]
        second.append(out)
    r = rotate(first, ell)
    target = rotate(second, ell)
    assert r == inverse(target)
    for rotation, order in [
        (r, list(range(ell))),
        (target, [v for row in second for v in row]),
    ]:
        mat = noncrossing(order, random)
        m = tuple(mat[i] for i in range(ell))
        full = rotate([order], ell)
        assert distance(rotation, full) == c(rotation) - 1
        if len(set(together(rotation, m))) == 1:
            assert planar(rotation, m)
            assert distance(rotation, m) == distance(rotation, full) + distance(full, m)


def main():
    triples = trees = 0
    for n in (2, 4, 6):
        mats = [rotate(x, n) for x in matchings(list(range(n)))]
        circles = [rotate([(0, *rest)], n) for rest in permutations(range(1, n))]
        for r in rotations(n):
            valid = [m for m in mats if planar(r, m)]
            for m in valid:
                extend(r, m)
                for order in circles:
                    if (
                        distance(r, order) == c(r) - 1
                        and distance(m, order) == c(m) - 1
                    ):
                        assert distance(r, m) == distance(r, order) + distance(order, m)
            for m, t in product(valid, repeat=2):
                triples += 1
                trees += check(r, m, t)
    rng = Random(59)
    for _ in range(250):
        project(rng)
    print(
        f"{triples} plane triples, {trees} row erasures over S3, 250 projections passed"
    )


if __name__ == "__main__":
    main()
