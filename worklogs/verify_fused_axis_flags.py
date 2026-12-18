"""Read all three native flag returns through a registered mixed-edge flattening."""

from itertools import permutations
from random import Random

from verify_marked_return_submap import Components, induced, orbits
from verify_three_strand_comparison_hubs import cycles, inverse, multiply, filled_betti


def rename(order, a, b):
    return tuple(b if x == a else a if x == b else x for x in order)


def even(order):
    return sum(x > y for i, x in enumerate(order) for y in order[i + 1:]) % 2 == 0


def check(registration, two_seams, extra, spacing=3):
    count = len(registration)
    width = spacing * ((2 if two_seams else 1) * count + 1)
    height = spacing * (count + 1)
    seams = [(spacing * (i + 1), spacing * (j + 1))
             for i, j in enumerate(registration)]
    if two_seams:
        seams += [(spacing * (count + i + 1), spacing * (i + 1)) for i in range(count)]
    caps = {(i, j): (u, v) for u, v in seams for i in (u-1, u) for j in (v-1, v)}

    def cross(i, j, order):
        slot = order[-1]
        if slot < 2:
            return (i + (1 if slot == 0 else -1)) % width, j, rename(order, 0, 1)
        return i, (j + (1 if slot == 2 else -1)) % height, rename(order, 2, 3)

    even_orders = [t for t in permutations(range(4)) if even(t)]
    points = [(i, j, t) for i in range(width) for j in range(height)
              if (i, j) not in caps for t in even_orders]
    number = {v: n for n, v in enumerate(points)}
    raw = [[], [], []]
    marked = []
    equality = Components(width * height)
    cell = lambda i, j: (i % width) * height + (j % height)
    for u, v in seams:
        for i in range(u - 1, u + 2):
            for j in range(v - 1, v + 2):
                equality.join(cell(u, v), cell(i, j))
    for h in range(width):
        equality.join(0, cell(h, 0))
    for h in range(height):
        equality.join(0, cell(0, h))

    for n, (i, j, order) in enumerate(points):
        a, b, dest = cross(i, j, order)
        fused = (a, b) in caps
        if fused:
            u, v = caps[a, b]
            left, right = u - a, 2 + v - b
            assert dest[-1] in (left, right)
            a, b, dest = cross(a, b, rename(dest, left, right))
        for rank in range(3):
            nxt = list(dest)
            nxt[rank], nxt[rank + 1] = nxt[rank + 1], nxt[rank]
            raw[rank].append(number[a, b, tuple(nxt)])

        slot = order[-1]
        if slot >= 2:
            y = (j + 3 - slot) % height
            use = y == 0 or ('H', i, y) in extra
            if use and not fused:
                equality.join(cell(i, y), cell(i + 1, y))
        else:
            x = (i + 1 - slot) % width
            use = x == 0 or ('V', x, j) in extra
            if use and not fused:
                equality.join(cell(x, j), cell(x, j + 1))
        if use or fused:
            marked.append(n)
    rows = [induced(p, marked) for p in raw]
    p, q, t = rows
    x, y = multiply(inverse(p), q), multiply(inverse(p), t)
    chi = sum(len(cycles(f)) for f in (x, y, multiply(inverse(q), t))) - len(marked)
    defect = 2 * orbits(x, y).count() - chi
    stranded = {equality.find(cell(u, v)) for u, v in seams} - {equality.find(0)}
    assert defect >= 2 * len(stranded)
    joint = orbits(*rows)
    assert joint.count() == 1
    native_rank = filled_betti(rows)
    assert native_rank >= len(stranded)
    if not extra:
        assert native_rank == len(seams)
        assert defect == 2 * len(seams)
        assert len(marked) == 6 * (width + height + 4 * len(seams))


if __name__ == "__main__":
    rng = Random(102)
    for twice in (False, True):
        for ordering in ((1, 0), (1, 2, 0), (2, 0, 3, 1), (4, 2, 0, 1, 3)):
            n = len(ordering)
            w, h = 3 * ((2 if twice else 1) * n + 1), 3 * (n + 1)
            check(ordering, twice, set())
            for probability in (0.1, 0.35, 0.75):
                extra = {(kind, i, j) for kind in ('H', 'V') for i in range(w)
                         for j in range(h) if rng.random() < probability}
                check(ordering, twice, extra)
    print("Verified matched native returns, free rank on the basic schedules, and extra-facet cuts.")
