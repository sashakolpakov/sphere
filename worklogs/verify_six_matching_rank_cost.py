"""Compare six-matching ranks, orbit forests and noncommutative path labels."""

from itertools import combinations
from random import Random

from verify_four_column_mother import (
    S3,
    C,
    alt,
    binary,
    intersections,
    orbits,
)
from verify_four_element_packets import make

STARS = [tuple(i for i, c in enumerate(C) if j in c) for j in range(4)]
TRIPLES = STARS + [tuple(i for i in range(6) if i not in st) for st in STARS]


def inv(p):
    a = [None] * len(p)
    for i, x in enumerate(p):
        a[x] = i
    return tuple(a)


def mul(p, q):
    return tuple(p[x] for x in q)


def compose(Q, P):
    return tuple(mul(q, p) for q, p in zip(Q, P))


def inverse(P):
    return tuple(inv(p) for p in P)


def comps(P, inds=range(6)):
    return orbits([alt(P[inds[0]], P[i]) for i in inds[1:]], len(P[0]))


def relrank(P):
    m = len(P[0])
    rows = []
    for side in (P, [range(m)] * 6):
        for x in range(m):
            for i, j in combinations(range(1, 4), 2):
                a, b, c = (C.index(edge) for edge in ((0, i), (0, j), (i, j)))
                rows.append(sum(1 << (k * m + side[k][x]) for k in (a, b, c)))
    return binary(rows, 6 * m)[0] - 3 * m


def direct(P):
    m = len(P[0])
    c = len(comps(P))
    rows = []
    basis = []
    w = 0
    for st in STARS:
        # Build the binary cycle basis of a three-colour graph from a forest.
        adj = [[] for _ in range(2 * m)]
        for i in st:
            for x, y in enumerate(P[i]):
                bit = 1 << (i * m + x)
                adj[x].append((y + m, bit))
                adj[y + m].append((x, bit))
        vals = {}
        for x in range(m):
            if x in vals:
                continue
            w += 1
            vals[x] = 0
            q = [x]
            for a in q:
                for b, bit in adj[a]:
                    if b not in vals:
                        vals[b] = vals[a] ^ bit
                        q.append(b)
                    else:
                        basis.append(vals[a] ^ vals[b] ^ bit)
        for i, j in combinations(st, 2):
            for orb in comps(P, (i, j)):
                rows.append(sum((1 << (i * m + x)) + (1 << (j * m + x)) for x in orb))
    b = 4 * m + c - binary(rows, 6 * m)[0]
    strong = 4 * m + c - binary(basis, 6 * m)[0]
    assert strong <= b
    assert relrank(P) == 3 * m - w + c - strong
    return c, w, b, strong


def forest(P, Q, inds):
    # An edge of the incidence graph corresponds to each middle site.
    m = len(P[0])
    B = inverse(P)
    a, b = comps(B, inds), comps(Q, inds)
    cyclic = len(a) + len(b) - m
    return cyclic == len(
        orbits(
            [
                tuple(g)
                for g in [alt(B[inds[0]], B[i]) for i in inds[1:]]
                + [alt(Q[inds[0]], Q[i]) for i in inds[1:]]
            ],
            m,
        )
    )


def plane(P):
    return all(
        sum(len(comps(P, s)) for s in combinations(t, 2))
        == len(P[0]) + 2 * len(comps(P, t))
        for t in TRIPLES
    )


def verify_turns(P, Q, rng):
    # Compare all middle turns using a random S3 voltage constant
    # on each middle edge of the graph of whole components.
    R = compose(Q, P)
    m = len(P[0])
    roots = [rng.choice(S3) for _ in range(m)]
    left = [rng.choice(S3) for _ in range(m)]
    right = [rng.choice(S3) for _ in range(m)]

    def label(i, x):
        return mul(mul(inv(left[x]), roots[P[i][x]]), right[R[i][x]])

    for i, j in (s for st in STARS for s in combinations(st, 2)):
        step = alt(R[j], R[i])
        turns = {}
        for orb in orbits([step], m):
            z = S3[0]
            for x in orb:
                turns[x] = z
                z = mul(mul(z, label(i, x)), inv(label(j, step[x])))
            assert z == S3[0]
        for x, y in enumerate(P[i]):
            u = inv(P[j])[y]
            assert mul(inv(turns[x]), turns[u]) == mul(inv(left[x]), left[u])


def check():
    rng = Random(734)
    tests = 0
    for m in range(2, 12):
        I = list(range(m))

        def sample(I=I, m=m):
            return tuple(tuple(rng.sample(I, m)) for _ in range(6))

        for _ in range(5):
            P = sample()
            Q = sample()
            direct(P)
            direct(Q)
            assert relrank(P) == relrank(inverse(P))
            R = compose(Q, P)
            assert relrank(R) <= relrank(P) + relrank(Q)
            direct(R)
            a = list(P)
            k = rng.randrange(6)
            q = list(a[k])
            q[0], q[-1] = q[-1], q[0]
            a[k] = tuple(q)
            assert abs(relrank(P) - relrank(a)) <= 1
            tests += 1
    # Construct the two layers on the F4 packets, using an arbitrary pairing
    # of B rows to the same set of unchanged A rows for the first table.
    for r in [1, 2]:
        A, B = make(r)
        if r == 1:
            # No direction shift on this example. Strip the trade before factoring.
            U = []
            from verify_four_element_packets import mul as scalar

            for row in A:
                U.append(tuple(x ^ scalar(i, i) for i, x in enumerate(row)))
            P = intersections(A, U)
            Q = intersections(U, B)
            assert plane(P) and plane(Q)
            assert all(forest(P, Q, t) for t in TRIPLES)
            R = compose(Q, P)
            assert R == intersections(A, B) and plane(R)
            verify_turns(P, Q, rng)
            assert direct(P) == (16, 256, 48, 48)
            assert direct(Q) == (196, 832, 12, 12)
            assert direct(R) == (1, 64, 105, 105)
            assert relrank(P) + relrank(Q) == relrank(R)
        else:
            from verify_four_column_mother import returns

            table = intersections(A, B)
            N = 16**r
            assert returns(table, 4 ** (r + 1)) == (8 * N - 6 * 4**r + 1, 0, 0)
    print(
        "Verified rank inequalities on",
        tests,
        "products and packet group dimensions at 16 and 64.",
    )


if __name__ == "__main__":
    check()
