"""Check the A5 formula on every possible local transition."""

from itertools import permutations

I = tuple(range(5))


def cycle(*x):
    out = list(I)
    for i, j in zip(x, x[1:] + x[:1]):
        out[i] = j
    return tuple(out)


def mul(*args):
    p = I
    for arg in args:
        p = tuple(p[i] for i in arg)
    return p


def inv(p):
    return tuple(p.index(i) for i in range(len(p)))


def odd(p):
    return sum(p[i] > p[j] for i in range(5) for j in range(i + 1, 5)) % 2


A5 = {p for p in permutations(I) if not odd(p)}
P = (I, cycle(0, 1, 2, 4, 3), cycle(0, 2, 3, 4, 1), cycle(0, 3, 1, 4, 2))
K = mul(cycle(0, 1), cycle(2, 3))
FLAG = [p for p in A5 if p[4] == 4]
GLUE = [mul(r, cycle(0, 1)) for r in FLAG]


def R(r):
    i, j, k, h, _ = r
    return mul(cycle(i, j, k), cycle(h, 4))


def abc(r, sign, H):
    i, j = r[:2]
    w = K if sign else I
    return mul(inv(P[j]), H), mul(w, inv(r), P[i]), mul(inv(H), r, w)


def main():
    assert len(FLAG) == len(GLUE) == 12
    assert all(t in A5 for t in P) and K in A5
    assert len({R(r) for r in FLAG}) == 4
    differences = [mul(inv(P[r[1]]), P[r[0]]) for r in FLAG]
    closure = {I}
    queue = [I]
    for x in queue:
        for y in differences:
            z = mul(x, y)
            if z not in closure:
                closure.add(z)
                queue.append(z)
    assert closure == A5
    for r in FLAG:
        i, j, k, h, _ = r
        ar = (k, i, j, h, 4)
        br = (j, i, h, k, 4)
        assert ar in FLAG and br == mul(r, K)
        assert mul(cycle(k, h), P[i], inv(P[j])) == inv(R(r))
        for g in GLUE:
            cr = mul(g, r, cycle(0, 1))
            assert cr in FLAG
            assert R(cr) == mul(g, inv(R(r)), inv(g))
            for sign in (0, 1):
                for H in A5:
                    other = mul(g, inv(R(r)), H)
                    assert other in A5 and mul(inv(g), inv(R(cr)), other) == H
                    a, b, c = abc(r, sign, H)
                    a1 = abc(ar, sign, H)[0]
                    b1 = abc(br, 1 - sign, H)[1]
                    c1 = abc(cr, 1 - sign, other)[2]
                    assert mul(a1, c, b) == mul(b1, a, c) == mul(c1, b, a) == I
                    assert mul(a, inv(a1)) == mul(inv(P[j]), P[i])
    print("Verified all 144 transitions, both edge directions and all 60 side values.")
    print("The gauge-stable differences generate A5.")


if __name__ == "__main__":
    main()
