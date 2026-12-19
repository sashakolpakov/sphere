"""Repeated paired circles with cuts on the same and on distinct return cycles."""

from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import inv, mul, perm, transitive


def orbit(p, start):
    row = [start]
    while p[row[-1]] != start:
        row.append(p[row[-1]])
    return tuple(row)


def run(s, d, a, b):
    # Each group of four roles is red+, blue+, red-, blue-.
    n = 4 * s
    p = perm(n, tuple(range(n)))
    q = perm(n, tuple(4 * i + j for i in range(s) for j in (0, 2, 1, 3)))
    gamma = mul(inv(p), q)

    def pair(i):
        return 2 * (i // 4) + i % 2

    def face(i):
        return 2 * (i // 4) + int(i % 4 == 3)

    def signed_word(c):
        out = []
        for i in c:
            for x in (pair(i) + 1, -1 - pair(q[i])):
                if out and out[-1] == -x:
                    out.pop()
                else:
                    out.append(x)
        return out

    A, B = face(a), face(b)
    shift = [0]
    for e in range(2 * s):
        start = 4 * (e // 2) + 3 * (e % 2)
        assert signed_word(orbit(gamma, start)) == [e + 1, -1 - (e + 1) % (2 * s)]
        shift.append((shift[-1] + (e == A) - (e == B)) % d)
    assert shift.pop() == 0

    # A mark has coordinates (base role, first copy name).
    P0 = tuple(d * p[i] + j for i in range(n) for j in range(d))
    Q0 = tuple(
        d * q[i] + (j + shift[pair(i)] - shift[pair(q[i])]) % d
        for i in range(n)
        for j in range(d)
    )
    X = mul(inv(P0), Q0)
    assert transitive(P0, Q0) == (A != B)
    assert len(parts(X)) == 2 * s * d - (2 * (d - 1) if A != B else 0)
    for i in range(n):
        row = orbit(X, d * i)
        k = len(orbit(gamma, i))
        assert len(row) == k * (d if A != B and face(i) in (A, B) else 1)
        if len(row) > k:
            assert row[k] == d * i + ((face(i) == B) - (face(i) == A)) % d

    order = tuple(a * d + j for j in range(d))
    if A != B:
        order = tuple(x for x in orbit(X, a * d) if x // d == a)
    sigma = perm(n * d, order)
    switched = mul(inv(sigma), X)
    other = tuple(x for x in orbit(switched, b * d) if x // d == b)
    assert len(other) == d
    eta = inv(perm(n * d, other))
    P, Q = mul(P0, sigma), mul(Q0, eta)
    assert len(parts(P)) == len(parts(Q)) == 1
    assert len(parts(mul(inv(P), Q))) == 2 * s * d
    # Each blue interval contains its own red inverse in P and is empty in Q.
    for base in range(0, n, 4):
        for j in range(d):
            x, y = (base + 1) * d + j, (base + 3) * d + j

            def red_interval(p, x=x, y=y):
                out = []
                i = p[x]
                while i != y:
                    k, u = divmod(i, d)
                    if k % 2 == 0:
                        letter = (k // 4 * d + u + 1) * (1 if k % 4 == 0 else -1)
                        if out and out[-1] == -letter:
                            out.pop()
                        else:
                            out.append(letter)
                    i = p[i]
                return out

            assert red_interval(P) == [-1 - base // 4 * d - j] and red_interval(Q) == []


if __name__ == "__main__":
    for s, d in [(1, 2), (2, 3), (3, 5), (5, 12)]:
        for a, b in ((0, 0), (0, 2), (1, 3), (2, 4 * s - 1), (4 * s - 2, 0)):
            run(s, d, a, b)
    print("Both terminal cases, cyclic transports and interval words verified")
