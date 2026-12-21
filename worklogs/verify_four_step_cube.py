"""Exercise the four-step cube count before any presentation test."""

from itertools import permutations

from verify_residue_complements import clock, cycles, inv, length, mul, prefix
from verify_signed_dual_pair import count
from verify_simultaneous_forest import orbits


def check(g, p, u, w, z):
    n = len(g)
    assert prefix(u, w) and prefix(w, z) and prefix(z, g)
    assert mul(z, p, w, p, u, p, p) == g
    d = mul(w, inv(u))
    e = mul(z, inv(w))
    cube = mul(p, p, p)
    left = mul(w, p, u)
    t = count(mul(left, cube)) - count(left)
    l = mul(u, w)
    sq = mul(u, u)
    assert prefix(sq, l)
    even = sum(len(r) % 2 == 0 for r in cycles(u))
    assert count(l) == count(u) + even - length(d)
    names = orbits(l, p)
    parts = set(names)
    h2 = n + 2 * len(parts) - count(l) - count(p) - count(mul(l, p))
    assert h2 >= 0 and h2 % 2 == 0

    vertices = {("part", i): set() for i in parts}
    edges = 0
    rec = [None] * n
    for kind, perm in (("root", u), ("extra", e)):
        for row in cycles(perm):
            if kind == "root" and len(row) % 2:
                for i in row:
                    x = i
                    for _ in range((len(row) + 1) // 2):
                        x = sq[x]
                    rec[i] = x
                continue
            if kind == "extra" and len(row) == 1:
                continue
            if kind == "root":
                x, y = row[:2]
                for _ in range(len(row) // 2):
                    rec[x] = y
                    rec[y] = sq[x]
                    x, y = sq[x], sq[y]
                slots = row[:2]
            else:
                slots = row
            key = (kind, row[0])
            vertices[key] = set()
            for i in slots:
                target = ("part", names[i])
                vertices[target].add(key)
                vertices[key].add(target)
                edges += 1
    assert tuple(rec) == u
    queue = [next(iter(vertices))]
    seen = set()
    while queue:
        vertex = queue.pop()
        if vertex not in seen:
            seen.add(vertex)
            queue.extend(vertices[vertex] - seen)
    assert seen == set(vertices)
    b = edges - len(vertices) + 1
    assert b == 1 + even + length(e) - len(parts) >= 0
    assert h2 + count(p) - len(parts) + b == t <= length(cube)
    return {
        key
        for key, val in {
            "h": h2,
            "b": b,
            "excess": count(p) - len(parts),
            "even": even,
            "delta": length(d),
            "eps": length(e),
            "strict": length(cube) - t,
        }.items()
        if val
    }


def main():
    exercised = set()
    for n in range(1, 6):
        g = clock(n)
        prefs = [x for x in permutations(range(n)) if prefix(x, g)]
        for p in permutations(range(n)):
            for u in prefs:
                for w in prefs:
                    if not prefix(u, w):
                        continue
                    z = mul(g, inv(mul(p, w, p, u, p, p)))
                    if prefix(w, z) and prefix(z, g):
                        exercised.update(check(g, p, u, w, z))
    assert exercised == {"h", "b", "excess", "even", "delta", "eps", "strict"}, (
        exercised
    )
    print(
        "Verified four-step prefixes, all three terms, incidence rank and square roots."
    )


if __name__ == "__main__":
    main()
