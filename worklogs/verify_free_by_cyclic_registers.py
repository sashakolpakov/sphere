"""Free bases, a single primitive word and reduced cyclic products."""

from itertools import permutations, product

from verify_all_commuting_registers import invariants
from verify_commuting_tree_slope import ONE, S3, compose, word
from verify_commuting_tree_slope import inverse as pinv
from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import cycles, inv, inverse, mul, reduce_word


def basis(rows, size):
    assert len(rows) == size
    expressions = {0: []}
    while len(expressions) <= size:
        old = len(expressions)
        for i, row in enumerate(rows, 1):
            assert row and len(row) <= 2
            if len(row) == 1:
                expressions[abs(row[0])] = [i if row[0] > 0 else -i]
                continue
            a, b = row
            assert a * b < 0
            if abs(a) in expressions:
                x = expressions[abs(a)]
                expressions[abs(b)] = [-i] + x if a > 0 else x + [i]
            elif abs(b) in expressions:
                x = expressions[abs(b)]
                expressions[abs(a)] = [i] + x if a > 0 else x + [-i]
        assert len(expressions) > old
    for i, row in enumerate(rows, 1):
        out = []
        for j in row:
            x = expressions[abs(j)]
            out.extend(x if j > 0 else inverse(x))
        assert reduce_word(out) == [i]


def check(u, k):
    n = len(u)
    p = tuple((i + k) % n for i in range(n))
    s = tuple((i + k + 1) % n for i in range(n))
    r = inv(u)
    t = mul(p, r)
    f = mul(t, inv(s))
    delta = mul(f, r)
    if cycles(f) != 1 or cycles(delta) + cycles(u) != n + 1:
        return
    j = mul(p, r, inv(p))
    rank = n - cycles(u)
    x = [None] * n
    for a, block in enumerate(parts(delta)):
        for i in block:
            x[i] = [a] if a else []
    left = [x[t[i]] + inverse(x[t[u[i]]]) for o in parts(u) for i in o[:-1]]
    right = [inverse(x[i]) + x[u[i]] for o in parts(u) for i in o[:-1]]
    z = [x[i] + inverse(x[j[i]]) for i in range(n)]
    for i in range(n):
        assert x[j[i]] == x[u[(i + 1) % n]]
    basis(left, rank)
    basis(right, rank)
    basis([z[i] for o in parts(j) for i in o[:-1]], rank)
    if rank == 0:
        assert all(not row for row in z)
        return
    expected = invariants(
        rank, [a + inverse(b) for a, b in zip(left, right, strict=True)]
    )
    assert rank % 2 == 0
    active = [i for o in parts(r) for i in o[:-1]]
    letters = [None] * n
    for a, i in enumerate(active, 1):
        letters[i] = [a]
    for o in parts(r):
        letters[o[-1]] = inverse([v for i in o[:-1] for v in letters[i]])
    q = [[v for h in range(i - k, i) for v in letters[h % n]] for i in range(n)]
    rows = [q[i] + letters[i] + inverse(q[r[i]]) for i in active]
    assert invariants(rank, rows) == expected

    if all(len(o) <= 2 for o in parts(r)):
        matrix = []
        for i in active:
            line = [active.index(i) + 1]
            for sign, v in ((1, i), (-1, u[i])):
                for h in range(v - k, v):
                    a = h % n
                    if a in active:
                        line.append(sign * (active.index(a) + 1))
                    if u[a] in active:
                        line.append(-sign * (active.index(u[a]) + 1))
            matrix.append(line)
        assert invariants(rank, matrix) == expected
    if rank > 4:
        return
    reduced = set()

    def evaluate(row, values):
        return word(values[a - 1] if a > 0 else pinv(values[-1 - a]) for a in row)

    for values in product(S3, repeat=rank):
        if all(evaluate(row, values) == ONE for row in rows):
            reduced.add(tuple(evaluate(w, values) for w in letters))
    for i in (0, n - 1):
        w = [
            v for h in range(k) for v in x[u[(i - h) % n]] + inverse(x[(i - h - 1) % n])
        ] + x[u[(i - k) % n]]
        filled = set()
        for values in product(S3, repeat=rank):
            if all(
                evaluate(inverse(w) + a + w + inverse(b), values) == ONE
                for a, b in zip(left, right, strict=True)
            ):
                start = pinv(evaluate(w, values))
                d = [compose(evaluate(v, values), start) for v in x]
                for h in range(n):
                    assert compose(d[h], d[t[h]]) == compose(d[u[h]], d[t[u[h]]])
                filled.add(tuple(evaluate(z[p[h]], values) for h in range(n)))
        assert filled == reduced


def main():
    for n in range(1, 6):
        for k in range(n):
            for u in permutations(range(n)):
                check(u, k)
    print(
        "Free tree bases, filled groups, interval rows and noncommuting solutions verified."
    )


if __name__ == "__main__":
    main()
