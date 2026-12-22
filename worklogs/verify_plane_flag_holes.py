"""Comparison of the hierarchy residual with its two plane contributions."""

from collections import Counter, defaultdict
from random import Random

from verify_flag_hierarchy import (
    action,
    bits,
    blocks,
    count,
    mul,
    orbit,
    pairs,
    random_tree,
    rank,
)


def components(vertices, edges):
    names = {v: i for i, v in enumerate(vertices)}
    return count(
        orbit(
            len(names),
            ((names[a], names[b]) for a, b in edges if a in names and b in names),
        )
    )


def check(action_data, rng, stats):
    p, q, c, tree, free, rows, edges = action_data
    assert not tree
    n = len(p) // 12
    pole = blocks(q)
    vertices = set(pole)
    letters = blocks(mul(q, c), c)
    turns = [(pole[i], pole[j]) for i, j in pairs(p)]
    faces = blocks(mul(q, p))
    corners = defaultdict(list)
    for i, f in enumerate(faces):
        corners[f].append(i)
    local = defaultdict(list)
    for f, sites in corners.items():
        assert all(x // 12 == f // 12 for x in sites)
        local[f // 12].append(sites)
    flags = [-1] * (4 * n)
    # Face pairing order determines the row labels up to permutation of parallel rows.
    by_key = defaultdict(list)
    for j, (r, packet_edge) in enumerate(zip(rows, edges)):
        by_key[tuple(sorted(r)), tuple(sorted(packet_edge))].append(j)
    for x, y in pairs(c):
        if flags[x // 3] >= 0:
            continue
        k = (
            tuple(sorted(letters[x // 3 * 3 + i] for i in range(3))),
            tuple(sorted((x // 12, y // 12))),
        )
        flags[x // 3] = flags[y // 3] = by_key[k].pop()
    tree0 = random_tree([frozenset([a]) for a in vertices], rng)
    total = perimeter = 0

    def z(selected):
        return count(orbit(n, (e for j, e in enumerate(edges) if j not in selected)))

    def inside(u):
        es = {a for a in free if pole[a] in u and pole[c[a]] in u}
        rs = {j for j, r in enumerate(rows) if set(r) <= es}
        return es, rs

    for u, (s, t) in tree0.items():
        es, rs = inside(s)
        et, rt = inside(t)
        eu, ru = inside(u)
        m = eu - es - et
        weight = len(u) ** 2
        perimeter += weight * sum(
            (a in s and b in t) or (a in t and b in s) for a, b in turns
        )
        labels = [int(a in s) - int(a in t) for a in pole]
        exempt = {flags[i // 3] for i, j in pairs(p) if labels[i] != labels[j]}
        row = {j: [a for a in rows[j] if a in m] for j in ru - rs - rt}
        stop = {j for j, r in row.items() if len(r) not in (1, 2)}
        hrows = set(row) - stop
        admissible = {j for j in hrows - exempt if len(row[j]) == 2}
        Hedges = [(row[j][0], row[j][-1] if len(row[j]) == 2 else -1) for j in hrows]
        mu = len(Hedges) - len(m) - 1 + components(m | {-1}, Hedges)
        alpha = z(ru - stop) - z(rs) - z(rt) + 1
        psum = qsum = 0
        merged = []
        for child in (s, t):
            names = {
                pole[i]: letters[i]
                for i in range(len(p))
                if letters[i] in m and pole[i] in child
            }
            assert len(names) == len(m)
            psum += components(names, turns)
            qsum += components(vertices - set(names), turns)
            merged.extend(
                (names[a], names[b]) for a, b in turns if a in names and b in names
            )
        np = components(m, merged)
        bad = 0
        squares = []
        old = defaultdict(list)
        links = defaultdict(list)
        rstar = ru - admissible
        for j in admissible:
            (e,) = set(rows[j]) - m
            old[e].append(j)
        for k, indices in local.items():
            if not any(letters[x] in m for face in indices for x in face):
                continue
            if any(len({labels[x] for x in face}) > 1 for face in indices):
                bad += 1
                continue
            shape = sorted(labels[face[0]] for face in indices)
            if 0 in shape:
                continue
            packet_rows = flags[4 * k : 4 * k + 4]
            if shape.count(1) == 2:
                squares.append(
                    bits(
                        letters[x]
                        for face in indices
                        for x in face
                        if letters[x] in m and labels[x] == 1
                    )
                )
                assert all(j in admissible for j in packet_rows)
                b = mul(q, c)
                for x in range(12 * k, 12 * k + 12):
                    if x < b[x] and letters[x] not in m:
                        links[letters[x]].append((flags[x // 3], flags[b[x] // 3]))
            else:
                assert sum(j in admissible for j in packet_rows) == 3
                rstar.difference_update(packet_rows)
        total += weight * bad
        mix = len(m) - psum + np - rank(squares)
        assert mix >= 0
        assert 0 <= mu - alpha <= qsum - 2 + mix + 8 * bad
        runs = sum(components(v, links[e]) - 1 for e, v in old.items())
        delta = len(rstar) + z(ru - rstar) - z(ru)
        ell = len(eu) - rank(bits(rows[j]) for j in ru)
        untouched = len(es | et) - len(old)
        assert mix <= runs + delta - untouched + ell - psum + np
        stats.update(
            {
                "cuts": 1,
                "mixed": mix,
                "interior": qsum - 2,
                "squares": len(squares),
                "residual": mu - alpha,
                "positive": max(0, mu - alpha - 8 * bad),
            }
        )
    assert total <= 6 * perimeter


def main():
    rng = Random(3412)
    stats = Counter()
    for n in range(1, 7):
        seen = 0
        for _ in range(50000):
            val = action(n, rng)
            if val and not val[3]:
                seen += 1
                for _ in range(3):
                    check(val, rng, stats)
                if seen == 60:
                    break
    print(stats)
    assert stats["squares"] and stats["mixed"]


if __name__ == "__main__":
    main()
