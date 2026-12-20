"""Check the alternating letters, integer determinant and mixed nine-site action."""

from itertools import permutations, product
from random import Random

from verify_paired_activations import det
from verify_positive_three_letter_return import cycles, inv, mul, orbits, perm
from verify_two_block_return_endomorphism import eliminate


def relations(R, P, k):
    n = len(R)
    a = [i + 1 for i in range(n)]
    rows = [[a[i], a[R[P[i]]], -a[P[i]], -a[R[i]]] for i in range(n)]
    for c, m in zip(orbits(P), k, strict=True):
        i = c[0]
        w = [a[R[i]], -a[i]] if m >= 0 else [a[i], -a[R[i]]]
        rows.append(w * abs(m) + [a[j] for j in c])
    return rows


def check_det(R, P, k):
    n = len(R)
    pc = list(orbits(P))
    N = [[len(set(row) & set(c)) for c in pc] for row in orbits(R)]
    d = len(N)
    M = [[0] * d + [2 * i for i in r] for r in N]
    M.extend(
        [
            [2 * i for i in col]
            + [(2 * k[a] - len(pc[a])) * int(a == b) for b in range(len(pc))]
            for a, col in enumerate(zip(*N))
        ]
    )
    h = abs(det(M))
    rows = relations(R, P, k)
    D = [[w.count(i) - w.count(-i) for i in range(1, n + 1)] for w in rows]
    keep = set(range(n + len(pc))) - {c[-1] for c in pc}
    actual = abs(det([D[i] for i in sorted(keep)]))
    assert h == actual * (1 << len(M))
    return actual


group = list(permutations(range(3)))
table = [[group.index(mul(x, y)) for y in group] for x in group]
back = [group.index(inv(x)) for x in group]


def read(letters):
    value = 0
    for z in letters:
        value = table[value][z]
    return value


def literal(words, x):
    return all(
        read(x[i - 1] if i > 0 else back[x[-1 - i]] for i in w) == 0 for w in words
    )


def alt(R, P, signs, exhaust=True):
    n = len(R)
    rc = list(orbits(R))
    who = {i: j for j, c in enumerate(rc) for i in c}
    pc = list(orbits(P))
    k = [(len(c) - s) // 2 for c, s in zip(pc, signs, strict=True)]
    words = relations(R, P, k)
    answers = set()
    for z in product(range(6), repeat=2 * len(rc)):
        A, B = [[z[2 * who[i] + s] for i in range(n)] for s in (0, 1)]
        F, G = [0] * n, [0] * n
        for c, s in zip(pc, signs, strict=True):
            for j, i in enumerate(c):
                seq = c[j:] + c[:j]
                for w, X, Y in ((F, A, B), (G, B, A)):
                    if s == 1:
                        w[i] = read((X, Y)[j % 2][v] for j, v in enumerate(seq))
                    else:
                        w[i] = read(
                            back[(Y, X)[j % 2][v]] for j, v in enumerate(reversed(seq))
                        )
        if F[0] or any(table[G[i]][F[R[i]]] for i in range(n)):
            continue
        x = tuple(table[back[F[i]]][A[i]] for i in range(n))
        assert x == tuple(table[B[i]][F[R[P[i]]]] for i in range(n))
        assert x not in answers and literal(words, x)
        answers.add(x)
    if exhaust:
        assert answers == {x for x in product(range(6), repeat=n) if literal(words, x)}
    return answers


def main():
    rng = Random(913)
    for n in (1, 2, 3, 4, 5, 6, 8, 10):
        for _ in range(70):
            R, P = (tuple(rng.sample(range(n), n)) for _ in range(2))
            C = mul(P, R, inv(P))
            if (
                len(list(orbits(R, C))) != 1
                or 2 * cycles(R) + cycles(mul(R, C)) != n + 2
            ):
                continue
            pc = list(orbits(P))
            check_det(R, P, [rng.randint(-2, len(c) + 1) for c in pc])
            if n <= 4 and all(len(c) % 2 for c in pc):
                alt(R, P, [rng.choice([-1, 1]) for _ in pc])
    R = perm(9, tuple(range(6)), (6, 7, 8))
    P = perm(9, (1, 5, 6, 3, 8), (2, 4, 7))
    C = mul(P, R, inv(P))
    assert len(list(orbits(R, C))) == 1 and 2 * cycles(R) + cycles(mul(R, C)) == 11
    assert [check_det(R, P, k) for k in [[0, 2, 1], [1, 3, 2], [0, 2, 2]]] == [3, 3, 1]
    for s in [(1, 1, -1), (1, 1, 1), (-1, -1, -1)]:
        ans = alt(R, P, s, False)
        assert (len(ans) == 1) == (s[1] != s[2])
    # At 0 the fixed P letter dies, then eliminate the mixed rows.
    words = relations(R, P, [0, 2, 2])
    for j, c in enumerate(orbits(P)):
        k = [0, 2, 2][j]
        words[9 + j] = [1 + (R[i] if a < k else i) for a, i in enumerate(c)]
    eliminate(words, 9)
    print("Checked the determinant, group substitutions and mixed-sign example.")


if __name__ == "__main__":
    main()
