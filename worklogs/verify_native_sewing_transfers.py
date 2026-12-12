"""Independent checks for the native sewing minor and tagged finite-group trace."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb


def compose(left, right):
    return tuple(left[x] for x in right)


def inverse(perm):
    result = [0] * len(perm)
    for i, j in enumerate(perm):
        result[j] = i
    return tuple(result)


def cycles(perm):
    visited = set()
    result = []
    for start in range(len(perm)):
        if start in visited:
            continue
        cycle = []
        i = start
        while i not in visited:
            visited.add(i)
            cycle.append(i)
            i = perm[i]
        result.append(cycle)
    return result


def sewing_matrix(perm, block):
    """The j-th column of P sends the j-th basis vector to e_{perm[j]}."""
    h = max(block) + 1
    return [
        [int(i == j) - int(i == target) for j, target in enumerate(perm)]
        + [int(block[i] == b) for b in range(h)]
        for i in range(len(perm))
    ]


def elimination(matrix, p):
    """Return row and column indices of a maximal minor and its signed pivot product."""
    rows = [[x % p for x in row] for row in matrix]
    row_ids = list(range(len(rows)))
    cols = []
    value = 1
    for j in range(len(rows[0])):
        i = len(cols)
        pivot = next((k for k in range(i, len(rows)) if rows[k][j]), None)
        if pivot is None:
            continue
        if pivot != i:
            rows[i], rows[pivot] = rows[pivot], rows[i]
            row_ids[i], row_ids[pivot] = row_ids[pivot], row_ids[i]
            value = -value
        value = value * rows[i][j] % p
        inv = pow(rows[i][j], -1, p)
        for k in range(i + 1, len(rows)):
            if rows[k][j]:
                factor = rows[k][j] * inv % p
                rows[k] = [(a - factor * b) % p for a, b in zip(rows[k], rows[i])]
        cols.append(j)
    return row_ids[: len(cols)], cols, value


def minor_value(matrix, rows, cols, p):
    submatrix = [[matrix[i][j] for j in cols] for i in rows]
    pivots, _, value = elimination(submatrix, p)
    return value if len(pivots) == len(rows) else 0


def betti(perm, block, p):
    words = [[block[i] for i in cycle] for cycle in cycles(perm)]
    h = max(block) + 1
    incidence = [[word.count(b) for b in range(h)] for word in words]
    rank = len(elimination(incidence, p)[0])
    return h - rank, len(words)


def check_left_nullity():
    tested = 0
    for sizes in [(2,), (3,), (2, 2), (2, 3), (3, 3), (2, 2, 2)]:
        block = tuple(b for b, size in enumerate(sizes) for _ in range(size))
        m = len(block)
        for perm in permutations(range(m)):
            matrix = sewing_matrix(perm, block)
            for p in (2, 3, 7):
                b, c = betti(perm, block, p)
                rank = len(elimination(matrix, p)[0])
                assert m - rank == c - (len(sizes) - b)
                tested += 1
    return tested


def binary_remainder(vector, pivots):
    while vector:
        leading = vector.bit_length() - 1
        if leading not in pivots:
            break
        vector ^= pivots[leading]
    return vector


def binary_minor_space(group):
    """Columns g ↦ det P_g[I,J] of all orders, including the empty minor."""
    t = len(group[0])
    columns = {}
    for size in range(t + 1):
        for subset in combinations(range(t), size):
            for index, g in enumerate(group):
                image = tuple(sorted(g[i] for i in subset))
                key = subset, image
                columns[key] = columns.get(key, 0) | (1 << index)
    assert len(columns) == comb(2 * t, t)
    pivots = {}
    for column in columns.values():
        rem = binary_remainder(column, pivots)
        if rem:
            pivots[rem.bit_length() - 1] = rem
    return pivots


def check_fixed_minor():
    # Three singleton relators kill all generators. Their other occurrences form
    # one cycle. The last slot is fixed by the exchange group in every test.
    block = (0, 0, 1, 1, 2, 2, 2, 0)
    seed = (0, 3, 2, 5, 4, 6, 7, 1)
    m = len(seed)
    c0 = len(cycles(seed))
    reports = []
    for t, p in [(3, 3), (4, 7), (7, 2)]:
        group = list(permutations(range(t)))
        # Noncontiguous support checks that fixed outside columns are retained.
        support = (0, 1, 3, 4, 2, 5, 6)[:t]
        rows, cols, _ = elimination(sewing_matrix(seed, block), p)
        values = {}
        for g in group:
            s = list(range(m))
            for i, j in enumerate(g):
                s[support[i]] = support[j]
            cross = compose(s, seed)
            value = minor_value(sewing_matrix(cross, block), rows, cols, p)
            b, c = betti(cross, block, p)
            if value:
                assert b <= c0 - c
            values[g] = value
        assert values[tuple(range(t))] and betti(seed, block, p)[0] == 0
        assert 0 in values.values()
        if p == 2:
            # Here 7! > binom(14,7). Each left translate of a permutation minor
            # is another minor up to sign, so membership certifies the whole
            # 5040-square translate matrix without dense elimination.
            pivots = binary_minor_space(group)
            vector = sum(values[g] << i for i, g in enumerate(group))
            assert not binary_remainder(vector, pivots)
            for j in range(t - 1):
                swap = list(range(t))
                swap[j], swap[j + 1] = swap[j + 1], swap[j]
                translated = sum(
                    values[compose(swap, g)] << i for i, g in enumerate(group)
                )
                assert not binary_remainder(translated, pivots)
            bound = comb(2 * t, t) // (t + 1)
            assert len(pivots) == bound
            rank_caption = f"minor feature rank {len(pivots)}"
        else:
            matrix = [[values[compose(inverse(u), v)] for v in group] for u in group]
            rank = len(elimination(matrix, p)[0])
            bound = comb(2 * t - 2, t - 1)
            assert rank <= bound
            rank_caption = f"pair-matrix rank {rank}"
        reports.append(
            f"S{t}, F{p}: {sum(bool(x) for x in values.values())}/{len(group)} "
            f"nonzero, {rank_caption}, bound {bound}"
        )
    return reports


def bivalent_exchanges():
    return [
        tuple(2 * perm[i // 2] + ((i % 2) ^ flips[i // 2]) for i in range(6))
        for perm in permutations(range(3))
        for flips in product(range(2), repeat=3)
    ]


def check_block_quotient():
    # The whole C2 wreath S3 acts on three bivalent blocks. The fourth stays
    # fixed. Subtracting the two rows in each block kills its indicator.
    block = (0, 0, 1, 1, 2, 2, 3, 3)
    seed = (0, 3, 2, 5, 4, 7, 6, 1)
    h = 4
    m = len(seed)
    c0 = len(cycles(seed))
    group = [g + (6, 7) for g in bivalent_exchanges()]

    def projected(s):
        matrix = sewing_matrix(s, block)
        return [
            [matrix[i][j] - matrix[i + 1][j] for j in range(m)] for i in range(0, m, 2)
        ]

    reports = []
    for p in (2, 5):
        row_ids, columns, _ = elimination(projected(seed), p)
        values = {}
        for g in group:
            cross = compose(g, seed)
            quotient = projected(cross)
            rank = len(elimination(quotient, p)[0])
            assert h + rank == len(elimination(sewing_matrix(cross, block), p)[0])
            values[g] = minor_value(quotient, row_ids, columns, p)
            if values[g]:
                b, c = betti(cross, block, p)
                assert b <= c0 - c
        matrix = [[values[compose(inverse(u), v)] for v in group] for u in group]
        rank = len(elimination(matrix, p)[0])
        # In F2 the C2 sign on each quotient line disappears.
        bound = 5 if p == 2 else comb(6, 3)
        assert rank <= bound < len(group) and 0 in values.values()
        reports.append(
            f"C2 wreath S3, F{p}: quotient pair-matrix rank {rank}, bound {bound}"
        )
    return reports


def check_height_trace():
    symmetric = list(permutations(range(3)))
    index = {g: i for i, g in enumerate(symmetric)}
    multiplication = [[index[compose(x, y)] for y in symmetric] for x in symmetric]
    inverses = [index[inverse(x)] for x in symmetric]
    q = len(symmetric)
    p = 7
    tags = pow(q, -1, p)
    assert q == tags == 6
    block = (0, 0, 1, 1, 2, 2)
    seed = (2, 3, 4, 5, 0, 1)  # The two relators are xyz and xyz.
    ident = tuple(range(len(block)))
    swap = (0, 1, 4, 3, 2, 5)
    shift = (1, 2, 3, 0, 4, 5)

    def closes(cycle, xs):
        value = 0
        for i in cycle:
            value = multiplication[value][xs[block[i]]]
        return value == 0

    def reorder(state, inv_u, v):
        # Independent chart operations give state[u^{-1} v s0(i)] at i.
        return compose(compose(compose(state, inv_u), v), seed)

    tested = 0
    for u, v in [(ident, ident), (swap, ident), (shift, swap), (swap, shift)]:
        inv_u = inverse(u)
        s = compose(compose(inv_u, v), seed)
        components = cycles(s)
        # Record the actual individual generator assignments for which all
        # cyclic words vanish, preserving the order of noncommuting letters.
        direct = set()
        reverse_differs = False
        for xs in product(range(q), repeat=3):
            valid = all(closes(c, xs) for c in components)
            if valid:
                direct.add(xs)
                if not all(closes(reversed(c), xs) for c in components):
                    reverse_differs = True
        if u == v == ident:
            assert reverse_differs

        by_generators = Counter()
        for heights in product(range(q), repeat=len(block)):
            far = reorder(heights, inv_u, v)
            steps = [multiplication[inverses[x]][y] for x, y in zip(heights, far)]
            if all(steps[j] == steps[j + 1] for j in (0, 2, 4)):
                by_generators[tuple(steps[::2])] += 1
        tag_trace = sum(
            reorder(colours, inv_u, v) == colours
            for colours in product(range(tags), repeat=len(block))
        )
        assert tag_trace == tags ** len(components)
        assert set(by_generators) == direct
        assert set(by_generators.values()) == {q ** len(components)}
        assert tag_trace * sum(by_generators.values()) % p == len(direct) % p
        tested += 1

    def orbit(state):
        # Right multiplying both heights of a block preserves h_1 h_0^{-1}.
        return tuple(
            multiplication[state[j + 1]][inverses[state[j]]] for j in (0, 2, 4)
        )

    # Form a single transfer in the basis of orbits under the three independent
    # diagonal right actions. This has only 6^3 states instead of 6^6.
    transfers = Counter()
    inverse_seed = inverse(seed)
    for state in product(range(q), repeat=6):
        transfers[orbit(state), orbit(compose(state, inverse_seed))] += 1
    reps = {
        key: tuple(x for v in key for x in (0, v))
        for key in product(range(q), repeat=3)
    }
    quotient_tests = 0
    for g in bivalent_exchanges():
        # row=orbit before the seed, column=orbit after the seed. In the trace
        # g sends that column back to the row. Use one signed tag since 6=-1 mod 7.
        inv_g = inverse(g)
        trace = sum(
            transfers[orbit(compose(rep, inv_g)), col] for col, rep in reps.items()
        )
        s = compose(g, seed)
        sign = (-1) ** (
            len(s) + sum(a > b for i, a in enumerate(s) for b in s[i + 1 :])
        )
        words = cycles(s)
        valid = sum(
            all(closes(word, xs) for word in words)
            for xs in product(range(q), repeat=3)
        )
        assert trace == q ** len(words) * valid
        assert sign * trace % p == valid % p
        quotient_tests += 1
    return tested, quotient_tests


if __name__ == "__main__":
    print(f"{check_left_nullity()} finite-field nullity identities passed.")
    print(*check_fixed_minor(), sep="\n")
    print(*check_block_quotient(), sep="\n")
    heights, orbits = check_height_trace()
    print(
        f"{heights} tagged S3 traces passed generator-by-generator; "
        f"{orbits} signed orbit traces passed."
    )
