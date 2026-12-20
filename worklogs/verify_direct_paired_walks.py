"""Read two opposite copies of the same rotations and check the six-return test."""

from random import Random

from verify_letter_choices import chart
from verify_opposite_clock_orders import permutations as clocks
from verify_positive_three_letter_return import inv, mul, orbits
from verify_single_group_walks import normalize


def construct(r, p, kinds):
    m = len(r)
    C = mul(p, r, inv(p))
    L = mul(r, C)
    D = mul(r, p)
    assert chart(r, p) == (1, 2)
    # A, B, F are edge names, one block of four consecutive ports per word.
    orders = []
    A, B, F = [[-1] * m for _ in range(3)]
    after = {}

    def edge(names, seq, ports):
        for i in seq:
            names[i] = len(orders)
        orders.append(ports)

    for row in orbits(r):
        edge(A, row, [4 * i + 3 for i in row])
        edge(B, row, [4 * i + 1 for i in row])
    rev = inv(D)
    for face in orbits(inv(L)):
        edge(F, face, [k for i in face for k in [4 * i, 4 * rev[i] + 2]])
    rows = [[F[i], B[i], F[D[i]], A[i]] for i in range(m)]
    num = 4 * m
    for c, kind in zip(orbits(p), kinds, strict=True):
        j = c[0]
        gaps = []
        if kind == "W":
            # F_j and F_Rj. The gap for F_j is the one just before its first port.
            gaps = [(F[r[j]], 4 * r[j]), (F[j], 4 * rev[L[j]] + 2)]
        else:
            for a, i in enumerate(c):
                use_b = (
                    (a % 2 == 1 or (kind == "B" and a == 0))
                    if len(c) % 2
                    else (kind == "B") == (a % 2 == 0)
                )
                if not a and len(c) % 2 and not use_b:
                    gaps.append((F[i], 4 * rev[L[i]] + 2))
                gaps.append((B[i], 4 * i + 1) if use_b else (A[i], 4 * i + 3))
                if not a and len(c) % 2 and use_b:
                    gaps.append((F[p[i]], 4 * rev[L[p[i]]] + 2))
            # Start with a port traversed from left to right.
            if kind == "B" or len(c) % 2:
                gaps = gaps[1:] + gaps[:1]
        for _, v in gaps:
            assert v not in after
            after[v] = num
            num += 1
        rows.append([u for u, _ in gaps])
    extended = [
        [k for j in order for k in ([j, after[j]] if j in after else [j])]
        for order in orders
    ]
    assert all(len(w) % 2 == 0 for w in rows)
    edges = [(0, 1)] * len(orders)
    normalize(2, edges, rows, extended)
    # Read base ports only, identify row successors and F pairings.
    old = [[i for i in z if i < 4 * m] for z in extended]
    r1 = [None] * m
    d1 = [None] * m
    for row in old:
        for i, j in zip(row, row[1:] + row[:1], strict=True):
            if i % 4 == 3:
                r1[i // 4] = j // 4
            if i % 4 == 0:
                assert j % 4 == 2
                d1[j // 4] = i // 4
    assert tuple(r1) == tuple(r) and mul(inv(r1), d1) == tuple(p)
    return compress(r, p, rows, extended)


def compress(r, p, rows, orders):
    n = len(r)
    L = mul(r, p, r, inv(p))
    D = mul(r, p)
    keep = {0}
    # Every added use of F and every non-singleton L is protected.
    keep.update(i for i in range(n) if L[i] != i)
    extra = {x for w in rows[n:] for x in w}
    keep.update(i for i in range(n) if rows[i][0] in extra)
    for c in orbits(D):
        if not keep.intersection(c):
            keep.add(c[0])
    assert len(keep) <= 1 + 4 * len(list(orbits(r))) + 2 * len(list(orbits(p))) + len(
        list(orbits(D))
    )
    out = []
    for i in sorted(keep):
        s = [i]
        while D[s[-1]] not in keep:
            s.append(D[s[-1]])
        out.append(
            [4 * i]
            + [4 * v + 1 + 2 * (j % 2) for j, v in enumerate(s)]
            + [4 * s[-1] + 2]
            + [4 * v + 3 - 2 * (j % 2) for j, v in reversed(list(enumerate(s)))]
        )
    num = 4 * n
    for w in rows[n:]:
        out.append(list(range(num, num + len(w))))
        num += len(w)
    # Pass only the position in each reduced word and the orders at letters.
    indices = {j: i for i, j in enumerate(u for w in out for u in w)}
    rem = [[indices[j] for j in z if j in indices] for z in orders]
    rem = [z for z in rem if z]
    name = {j: i for i, z in enumerate(rem) for j in z}
    normalize(2, [(0, 1)] * len(rem), [[name[indices[u]] for u in w] for w in out], rem)
    # The two ends on F delimit the runs. Restoring names uses only their offsets.
    length = [len(w) for w in out[: len(keep)]]
    roles = {}
    num = 0
    v = 0
    for size in length:
        k = size // 2 - 1
        roles[v] = 4 * num
        roles[v + 1 + k] = 4 * (num + k - 1) + 2
        for j in range(k):
            roles[v + 1 + j] = 4 * (num + j) + 1 + 2 * (j % 2)
            roles[v + size - 1 - j] = 4 * (num + j) + 3 - 2 * (j % 2)
        num += k
        v += size
    assert num == n
    renumber = {u // 4: roles[a] // 4 for u, a in indices.items() if u < 4 * n}
    assert len(renumber) == n
    succ = [None] * n
    dest = [(i + 1) % n for i in range(n)]
    for seq in rem:
        base = [roles[t] for t in seq if t in roles]
        for i, j in zip(base, base[1:] + base[:1], strict=True):
            if i % 4 == 3:
                succ[i // 4] = j // 4
            elif i % 4 == 0:
                assert j % 4 == 2
                dest[j // 4] = i // 4
    assert all(
        succ[renumber[i]] == renumber[r[i]] and dest[renumber[i]] == renumber[D[i]]
        for i in range(n)
    )
    return len(keep), sum(map(len, out))


def main():
    rng = Random(142)
    for n in range(1, 10):
        for _ in range(300):
            r, p = (tuple(rng.sample(range(n), n)) for _ in range(2))
            if chart(r, p) != (1, 2):
                continue
            construct(r, p, [rng.choice("ABW") for _ in orbits(p)])
    for n in range(2, 12):
        pi, rho = ([0] + rng.sample(range(1, n), n - 1) for _ in range(2))
        r, p, *_ = clocks(
            pi, rho, [[i] for i in range(1, n)], [{0: 0, i: 1} for i in range(1, n)]
        )
        construct(
            r,
            p,
            [
                "B"
                if c[0] == 0
                else "A"
                if c[0] < 2 * n or c[0] % (2 * n) == 0
                else "W"
                for c in orbits(p)
            ],
        )
    print("Direct paired walks and inverse readings verified.")


if __name__ == "__main__":
    main()
