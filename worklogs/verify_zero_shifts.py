"""Check the five-letter zero shift directly on its signed slot equations."""

from itertools import product

from verify_five_site_signed_wires import components, trace
from verify_residue_complements import cycles, from_cycles, inv, mul
from verify_reversing_the_poles import back, matching, rotation, times

ROWS = ((5, -2, 10), (8, -3, 11), (12, 13, -14), (6, -9, 15))
ORDER = ((1, 3, 2), (4, 5, 6), (7, 9, 8), (10, 11, 12), (13, 15, 14))


def check_rotation():
    y = matching(ROWS, 15)
    c = from_cycles([tuple(t + j - 1 for t in row) for j in (0, 15) for row in ORDER])
    p = mul(c, y)
    assert components(y, c) == 2
    assert trace(p, [0, 3, 6, 15, 18, 21]) == rotation(3, True)
    faces = [tuple(i + 1 for i in f) for f in cycles(p)]
    assert faces == [
        (1, 3, 12, 13, 25, 6, 29, 30, 4, 5, 26, 7, 9, 14, 10),
        (2, 11),
        (8, 27, 15),
        (16, 18, 22, 24, 19, 20),
        (17, 21, 23),
        (28,),
    ]
    base = set(range(30))
    for root in (0, 15):
        reached = {root}
        todo = [root]
        while todo:
            i = todo.pop()
            for j in (c[i], y[i]):
                if j not in reached:
                    reached.add(j)
                    todo.append(j)
        assert reached <= base
        base -= reached
    assert not base
    return inv(c)


def equations(prev):
    result = []
    for row in ROWS:
        for j in range(3):
            a, b, c = row[j:] + row[:j]
            k = prev[abs(a) - 1] + 1
            result.append((k if a > 0 else -k, b, c))
    return result


def eliminate(relations):
    free = {5, 10, 11}
    words = {t: (t,) for t in range(1, 16)}
    # Pivot on an occurrence with multiplicity one in the current relator.
    while relations:
        pivots = [
            (len(w), j, k)
            for j, w in enumerate(relations)
            for k, t in enumerate(w)
            if abs(t) not in free and w.count(t) + w.count(-t) == 1
        ]
        _, j, k = min(pivots)
        w = relations.pop(j)
        t = w[k]
        v = times(w[k + 1 :], w[:k])

        def replace(word, t=t, v=v):
            return times(*[back(v) if i == t else v if i == -t else (i,) for i in word])

        words = {a: replace(z) for a, z in words.items()}
        relations = [replace(z) for z in relations]
    assert {abs(t) for v in words.values() for t in v} == free
    return words


def evaluate(w, values):
    return times(*[values[t] if t > 0 else back(values[-t]) for t in w])


def verify():
    prev = check_rotation()
    relations = equations(prev)
    values = eliminate(list(relations))
    assert all(not evaluate(w, values) for w in relations)
    o = [values[t] for t in (1, 4, 7)]
    q = [values[prev[t - 1] + 1] for t in (1, 4, 7)]
    assert q == [(5,)] * 3
    h = [times(a, back(b)) for a, b in zip(o, q, strict=True)]
    assert h == [(11,), (-10,), (-11, 10)]
    j = [times(back(a), b) for a, b in zip(o, q, strict=True)]
    assert not times(*reversed(h)) and not times(*j)
    f = [(), h[1], back(h[0])]
    g = [(), back(j[0]), j[2]]
    assert all(times(back(f[k]), o[k], g[k]) == o[0] for k in range(3))
    for a, b in product(range(-4, 5), repeat=2):
        seeds = {5: 2, 11: a, 10: -b}

        def value(w, seeds=seeds):
            return sum(seeds[abs(t)] * (1 if t > 0 else -1) for t in w)

        u = [value(evaluate(row, values)) for row in ROWS]
        assert sum(t * t for t in u) == a * a + b * b + (a + b) ** 2
    print(
        "Two components, six faces, 12 free eliminations and the zero-shift norm verified"
    )


if __name__ == "__main__":
    verify()
