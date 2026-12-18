"""Check cubic cofactor reductions and their full-row witnesses over finite fields."""

from collections import Counter
from itertools import product
from random import Random


def inverse(matrix, p):
    n = len(matrix)
    augmented = [[x % p for x in row] + [int(i == j) for j in range(n)]
                 for i, row in enumerate(matrix)]
    for i in range(n):
        pivot = next((h for h in range(i, n) if augmented[h][i]), None)
        if pivot is None:
            return None
        augmented[i], augmented[pivot] = augmented[pivot], augmented[i]
        scale = pow(augmented[i][i], -1, p)
        augmented[i] = [x * scale % p for x in augmented[i]]
        for h in range(n):
            if h != i and augmented[h][i]:
                scale = augmented[h][i]
                augmented[h] = [(x - scale * y) % p for x, y in zip(augmented[h], augmented[i])]
    return [row[n:] for row in augmented]


def check(matrix, p, stats, rounds=2):
    if inverse(matrix, p) is None:
        return
    n = len(matrix)
    columns = [list(col) for col in zip(*matrix)]
    rows = list(range(n))
    seeds, batches = set(), []
    prioritize = set()
    while rows:
        a = [[col[i] for col in columns] for i in rows]
        inv = inverse(a, p)
        assert inv is not None
        support = [{j for j, z in enumerate(row) if z} for row in a]
        around = [{i for i, row in enumerate(a) if row[j]} for j in range(len(a))]
        assert all(1 <= len(s) <= 3 for s in support)
        priority = [i for i, label in enumerate(rows) if label in prioritize]
        assert all(len(support[i]) <= 2 for i in priority)
        low = priority or [i for i, s in enumerate(support) if len(s) <= 2]
        seed = False
        excess = None
        if low:
            i = low[0]
            selected = [i]
            take, *other = sorted(support[i])
            basis = [take]
            excess = other[0] if other else None
            stats['free row'] += 1
        else:
            j = max(range(len(a)), key=lambda j: len(around[j]))
            degree = len(around[j])
            if degree == 3:
                distant = []
                for col, neighbors in enumerate(around):
                    nearby_rows = set(neighbors)
                    for _ in range(rounds - 1):
                        nearby_columns = set.union(*(support[h] for h in nearby_rows))
                        nearby_rows = set.union(*(around[k] for k in nearby_columns))
                    distant.extend((col, h) for h, z in enumerate(inv[col]) if z and h not in nearby_rows)
                if not distant:
                    assert max(sum(bool(v) for v in row) for row in inv) <= 4**rounds - 1
                    selected = list(range(len(a)))
                    basis = list(range(len(a)))
                    stats['terminal local inverse'] += 1
                else:
                    j, i = distant[0]
                    assert not support[i] & set.union(*(support[h] for h in around[j]))
                    seed = True
                    stats['distant seed'] += 1
            else:
                candidates = [i for i, z in enumerate(inv[j]) if z]
                nonincident = [i for i in candidates if i not in around[j]]
                if degree >= 5 or nonincident:
                    i = nonincident[0] if nonincident else candidates[0]
                    seed = True
                    stats['maximum-degree seed'] += 1
                else:
                    selected = candidates
                    x = sorted(set.union(*(support[i] for i in selected)) - {j})
                    assert 2 <= len(selected) <= 4 and len(x) in (len(selected) - 1, len(selected))
                    if len(x) == len(selected):
                        excess = x.pop()
                    basis = [j, *x]
                    stats[f'local block {len(selected)}'] += 1
            if seed:
                prioritize = {rows[h] for h in around[j] if h != i}
                seeds.add(rows[i])
                rows.pop(i)
                columns.pop(j)
                continue
        prioritize.difference_update(rows[i] for i in selected)
        block = [[a[i][j] for j in basis] for i in selected]
        bi = inverse(block, p)
        assert bi is not None
        witnesses = [[sum(coef * columns[j][h] for j, coef in zip(basis, coeffs)) % p for h in range(n)]
                     for coeffs in zip(*bi)]
        batch = [(rows[i], witness) for i, witness in zip(selected, witnesses)]
        for i, witness in batch:
            assert all(witness[h] == (i == h) for h, _ in batch)
        batches.append(batch)
        if excess is not None:
            updated = [(columns[excess][h] - sum(a[i][excess] * v[h] for i, v in zip(selected, witnesses))) % p
                       for h in range(n)]
            assert all(not updated[i] for i, _ in batch)
            columns[excess] = updated
        for j in sorted(basis, reverse=True):
            columns.pop(j)
        for i in sorted(selected, reverse=True):
            rows.pop(i)
    assert (5 * rounds - 1) * len(seeds) <= rounds * n
    known = set(seeds)
    for batch in reversed(batches):
        for i, w in batch:
            assert {h for h, x in enumerate(w) if x and h not in known} == {i}
        known.update(i for i, _ in batch)
    assert len(known) == n
    stats['matrices'] += 1


def main():
    rng = Random(431022)
    stats = Counter()
    for p in (2, 3, 5):
        for flat in product(range(2), repeat=9):
            check([flat[:3], flat[3:6], flat[6:]], p, stats)
        for n in range(4, 16):
            for _ in range(70):
                a = [[0] * n for _ in range(n)]
                for row in a:
                    for j in rng.sample(range(n), 3):
                        row[j] = rng.randrange(1, p)
                check(a, p, stats)
            # Cubic regular matrices, including some whose inverse is dense.
            for _ in range(35):
                permutations = [rng.sample(range(n), n) for _ in range(3)]
                a = [[0] * n for _ in range(n)]
                for i in range(n):
                    for perm in permutations:
                        a[i][perm[i]] = (a[i][perm[i]] + rng.randrange(1, p)) % p
                check(a, p, stats)
        # Force an inverse supported on a short cycle at the maximum-degree column zero.
        for s in (2, 3, 4):
            n = s + 4
            for _ in range(100):
                a = [[0] * n for _ in range(n)]
                for i in range(s):
                    a[i][0] = rng.randrange(1, p)
                    a[i][1 + i] = 1
                    a[i][1 + (i + 1) % s] = p-1
                for i in range(s, n):
                    active = rng.sample(range(1, n), 2 if i < 4 else 3)
                    if i < 4:
                        active.append(0)
                    for j in active:
                        a[i][j] = rng.randrange(1, p)
                check(a, p, stats)
    assert all(stats[key] for key in ('terminal local inverse', 'distant seed', 'maximum-degree seed',
                                      'local block 2', 'local block 3', 'local block 4'))
    print(dict(sorted(stats.items())))
    for rounds in (3, 5, 8):
        cutoff_stats = Counter()
        # A cyclic band with a dense inverse separates seed and deleted column.
        for n in (23, 31, 35, 67):
            for offsets in ((0, 1, 2), (0, 1, 4), (0, 3, 7)):
                a = [[int((j - i) % n in offsets) for j in range(n)] for i in range(n)]
                check(a, 2, cutoff_stats, rounds)
        assert cutoff_stats['distant seed'] > 0
        assert cutoff_stats['maximum-degree seed'] > 0
        print(f'r={rounds}', dict(sorted(cutoff_stats.items())))


if __name__ == '__main__':
    main()
