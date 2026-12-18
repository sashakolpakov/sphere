"""Check numerical walks, additive obstructions and finite packet lifts."""

from itertools import permutations
from math import factorial
from random import Random

from verify_negative_letter_returns import signed


def inverse(p):
    result = [0] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return tuple(result)


def compose(p, q):
    return tuple(p[j] for j in q)


def circuits(p):
    unseen = set(range(len(p)))
    while unseen:
        i = min(unseen)
        cycle = []
        while i in unseen:
            unseen.remove(i)
            cycle.append(i)
            i = p[i]
        assert i == cycle[0]
        yield cycle


def walks(rows, cols, pairing):
    """Compute fixed-bijection walks from the actual row edges and pole jumps."""
    m = sum(map(len, rows))
    k = len(rows)
    nxt = [None] * (m + k)
    jump = [None] * (m + k)
    owner = [None] * m
    for i, row in enumerate(rows):
        chain = [m + i] + row + [m + i]
        for a, b in zip(chain, chain[1:]):
            nxt[a] = b
    for i, col in enumerate(cols):
        j = pairing[i]
        assert len(col) == len(cols[j])
        for a, b in zip(col, cols[j]):
            jump[a] = b
            owner[a] = i
        jump[m + j] = m + i
    assert sorted(jump) == list(range(m + k))
    words = [[] for _ in rows]
    for c in circuits(compose(nxt, jump)):
        neg = [a for a in c if a >= m]
        if len(neg) != 1:
            return None
        j = c.index(neg[0])
        letters = c[j + 1 :] + c[:j]
        words[jump[neg[0]] - m] = [owner[a] for a in letters]
    return words


def fixture(d):
    rows = [[i, d + i] for i in range(d)] + [list(range(2 * d, 3 * d))]
    cols = [[i, 2 * d + i] for i in range(d)] + [list(range(d, 2 * d))]
    assert signed(rows, cols) == 2 * d + 1
    total = 0
    for g in permutations(range(d)):
        h = tuple((j + 1) % d for j in g)
        cycles = list(circuits(h))
        words = walks(rows, cols, g + (d,))
        assert (words is not None) == (len(cycles) == 1)
        if words is not None:
            assert words[:-1] == [[i, d] for i in range(d)]
            assert words[-1] == cycles[0]
            total += 1
    assert total == factorial(d - 1)


def build(base_rows, base_cols, d):
    m = sum(map(len, base_rows))
    result = []
    for lists in [base_rows, base_cols]:
        local = [[m * i + a for a in cell] for cell in lists[:-1] for i in range(d)]
        shared = [m * i + a for i in range(d) for a in lists[-1]]
        result.append(local + [shared])
    return result


def verify_character(rows, cols, role_perm, transports, d):
    local = len(rows) - 1
    pairing = [d * role_perm[a] + j for a, g in enumerate(transports) for j in g]
    words = walks(rows, cols, pairing + [local])
    if words is None:
        return False
    for i, word in enumerate(words):
        value = [0] * d
        for a, sign in [(i, -1)] + [(a, 1) for a in word]:
            if a != local:
                role, p = divmod(a, d)
                value[transports[role][p]] += sign
                value[p] -= sign
        assert not any(value)
    return True


def several_transports(rng):
    for d in [3, 5, 8]:
        for q in [2, 4]:
            L = tuple((i + 1) % d for i in range(d))
            rows = [[i, q + i] for i in range(q)] + [list(range(2 * q, 3 * q))]
            cols = [[i, 2 * q + i] for i in range(q)] + [list(range(q, 2 * q))]
            rows, cols = build(rows, cols, d)
            for _ in range(12):
                gs = [tuple(rng.sample(range(d), d)) for _ in range(q - 1)]
                word = tuple(range(d))
                for g in gs:
                    word = compose(g, word)
                pi = tuple(rng.sample(range(d), d))
                target = compose(pi, compose(L, inverse(pi)))
                gs.append(compose(inverse(L), compose(target, inverse(word))))
                assert verify_character(rows, cols, list(range(q)), gs, d)

    for _ in range(500):
        d, q = rng.randrange(2, 5), rng.randrange(1, 4)
        m = 3 * (q + 1)
        slots = rng.sample(range(m), m)
        row = [slots[i : i + 3] for i in range(0, m, 3)]
        cols = [list(range(i, i + 3)) for i in range(0, m, 3)]
        row, cols = build(row, cols, d)
        g = [tuple(rng.sample(range(d), d)) for _ in range(q)]
        verify_character(row, cols, rng.sample(range(q), q), g, d)


def diagonal():
    # F is the regular 5-cycle group. The full S5 stabilizer survives.
    d = 5
    gs = list(permutations(range(d)))
    f = [tuple((i + j) % d for i in range(d)) for j in range(d)]

    def lift(g, i):
        return compose(inverse(f[g[i]]), compose(g, f[i]))

    identity = tuple(range(d))
    for i in range(d):
        assert all(lift(g, i) == identity for g in f)
        for g in gs:
            assert lift(g, i)[0] == 0
            for h in gs:
                assert compose(lift(g, h[i]), lift(h, i)) == lift(compose(g, h), i)
    assert [g for g in gs if all(lift(g, i) == identity for i in range(d))] == [
        g for g in gs if g in f
    ]

    # A4 is transitive on four points with nontrivial stabilizer. In S4
    # its point stabilizer A3 has normal quotient S3/A3 of size two.
    def sign(p):
        return sum(p[i] > p[j] for j in range(len(p)) for i in range(j)) % 2

    gs = list(permutations(range(4)))
    prescribed = [g for g in gs if not sign(g)]
    f = [next(g for g in prescribed if g[0] == i) for i in range(4)]
    for i in range(4):
        for g in gs:
            twist = lift(g, i)
            assert twist[0] == 0 and sign(twist) == sign(g)
            for h in gs:
                assert sign(lift(compose(g, h), i)) == (
                    sign(lift(g, h[i])) ^ sign(lift(h, i))
                )


def main():
    for d in range(3, 8):
        fixture(d)
    several_transports(Random(718))
    diagonal()
    print("Verified exact factorial inventories, native row words and both packet lift tests.")


if __name__ == "__main__":
    main()
