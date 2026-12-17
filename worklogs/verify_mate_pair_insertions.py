"""Check the three native group transitions for successive ends of one mate pair."""

from collections import Counter
from itertools import permutations, product
from math import gcd


def matchings(points):
    if not points:
        yield {}
        return
    i = points[0]
    for j in points[1:]:
        rest = tuple(k for k in points if k not in (i, j))
        for parent in matchings(rest):
            yield {**parent, i: j, j: i}


def snapshot(p_order, q_order):
    successor = dict(zip(p_order, p_order[1:] + p_order[:1]))
    q_predecessor = dict(zip(q_order[1:] + q_order[:1], q_order))
    h = {i: q_predecessor[successor[i]] for i in p_order}
    cycles = []
    orbit = {}
    for i in p_order:
        if i in orbit:
            continue
        cycle = []
        j = i
        while j not in orbit:
            orbit[j] = len(cycles)
            cycle.append(j)
            j = h[j]
        assert j == i
        cycles.append(cycle)
    return successor, cycles, orbit


def rows(snapshot_data, values):
    successor, cycles, _ = snapshot_data
    return [[k for i in c for k in (values[i], -values[successor[i]])] for c in cycles]


def test_finite_group(words, assignment):
    for word in words:
        g = 0
        for letter in word:
            x = assignment[abs(letter) - 1]
            g = MUL[g][x if letter > 0 else INV[x]]
        if g:
            return False
    return True


def check_stage(points, m, old, gaps, old_assignments):
    i, j, flip = gaps
    orb = old[2]
    if orb[i] == orb[m[j]]:
        kind = "++"
    elif orb[i] == orb[j]:
        kind = "-+"
    else:
        kind = "--"
    u, v = len(points), len(points) + 1
    fresh_m = {**m, u: v, v: u}
    full = []
    for k in points:
        full.append(k)
        if k == i == j:
            full.extend((v, u) if flip else (u, v))
        else:
            if k == i:
                full.append(u)
            if k == j:
                full.append(v)
    other = [fresh_m[k] for k in full]
    middle = snapshot([k for k in full if k != v], [k for k in other if k != v])
    final = snapshot(full, other)
    sizes = [len(s[1]) for s in (old, middle, final)]
    assert tuple(b - a for a, b in zip(sizes, sizes[1:])) == tuple(
        1 if letter == "+" else -1 for letter in kind
    )
    values = {}
    positive = sorted(i for i, j in fresh_m.items() if i < j)
    for idx, a in enumerate(positive, start=1):
        values[a], values[fresh_m[a]] = idx, -idx
    fresh = len(positive)
    all_words = rows(middle, values) + rows(final, values)
    powers = [sum((x > 0) - (x < 0) for x in w if abs(x) == fresh) for w in all_words]
    assert gcd(*powers) == {"++": 1, "-+": 2, "--": 0}[kind]
    if kind == "-+":
        positive_row = next(w for w in rows(final, values) if w.count(fresh) == 2)
        assert -fresh not in positive_row
    for assignment in old_assignments:
        passing = sum(test_finite_group(all_words, assignment + (g,)) for g in range(6))
        if kind == "++":
            assert passing == 1
        elif kind == "--":
            assert passing == 6
        else:
            first = positive_row.index(fresh)
            after = positive_row[first + 1:] + positive_row[:first]
            second = after.index(fresh)
            a, b = after[:second], after[second + 1:]
            # t^2 = B^-1 A, equivalently t^2 A^-1 B=1.
            square_row = [fresh, fresh] + [-val for val in reversed(a)] + b
            assert passing == sum(
                test_finite_group([square_row], assignment + (g,)) for g in range(6)
            )
    return kind


def main():
    counts = Counter()
    for n in range(1, 5):
        points = tuple(range(2 * n))
        for mate in matchings(points):
            old = snapshot(list(points), [mate[i] for i in points])
            old_assignments = []
            if n <= 3:
                values = {}
                for idx, i in enumerate(sorted(i for i in points if i < mate[i]), start=1):
                    values[i], values[mate[i]] = idx, -idx
                old_words = rows(old, values)
                old_assignments = [
                    vals for vals in product(range(6), repeat=n) if test_finite_group(old_words, vals)
                ]
            for i, j in product(points, repeat=2):
                for flip in (False, True) if i == j else (False,):
                    counts[check_stage(points, mate, old, (i, j, flip), old_assignments)] += 1
    assert min(counts.values()) > 0
    print("All native insertion checks passed", dict(sorted(counts.items())))


S3 = list(permutations(range(3)))
MUL = [[S3.index(tuple(a[x] for x in b)) for b in S3] for a in S3]
INV = [row.index(0) for row in MUL]

if __name__ == "__main__":
    main()
