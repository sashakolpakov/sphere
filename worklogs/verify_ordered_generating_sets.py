"""Check forced crossings at all four corners and closure from no pairs."""

from verify_common_order_ranks import matching
from verify_residue_complements import cycles, inv, mul
from verify_signed_dual_pair import count, cycle_names
from verify_twin_tour import orb

A = (
    53,
    17,
    4,
    6,
    2,
    1,
    7,
    3,
    5,
    13,
    11,
    15,
    9,
    12,
    8,
    10,
    19,
    14,
    0,
    28,
    18,
    24,
    22,
    26,
    20,
    25,
    21,
    23,
    30,
    27,
    41,
    29,
    31,
    35,
    37,
    33,
    39,
    32,
    36,
    43,
    34,
    16,
    38,
    42,
    52,
    46,
    48,
    44,
    50,
    45,
    49,
    54,
    47,
    40,
    51,
    55,
)

x = tuple(i ^ 1 for i in range(56))
y = tuple((i + 1 if i % 2 else i - 1) % 56 for i in range(56))


def closure(u, w, r, seed):
    l, h = cycle_names(u), cycle_names(w)
    goals = list(cycles(r))
    layers = [seed]
    while True:
        for i, j in layers[-1]:
            goals.remove((i, j))
            l = [l[i] if x == l[j] else x for x in l]
            h = [h[i] if x == h[j] else x for x in h]
        batch = [(i, j) for i, j in goals if l[i] == l[j] or h[i] == h[j]]
        if not batch:
            return goals, layers
        layers.append(batch)


def circuit(u, sites):
    a = []
    i = sites[0]
    while True:
        if i in sites:
            a.append(i)
        i = u[i]
        if i == sites[0]:
            break
    return a


def squares():
    p = [A[2 * i + 1] // 2 for i in range(28)]
    q = [A[(2 * i + 2) % 56] // 2 for i in range(28)]
    second = [
        0,
        7,
        4,
        6,
        5,
        9,
        14,
        15,
        11,
        12,
        10,
        13,
        20,
        25,
        22,
        24,
        23,
        27,
        26,
        21,
        17,
        18,
        16,
        19,
        8,
        2,
        1,
        3,
    ]
    assert {frozenset(t) for t in zip(p, q)} == {
        frozenset(t) for t in zip(second, second[1:] + second[:1])
    }
    values = list(range(28))
    for i in [1, 2, 0, *range(3, 27)]:
        z = [values[j] for j in [i, p[i], (i + 1) % 28, q[i]]]
        j = next(j for j in range(4) if z[j] == z[(j + 1) % 4])
        a, b = z[(j + 2) % 4], z[(j + 3) % 4]
        assert a != b
        values = [a if t == b else t for t in values]
    assert len(set(values)) == 1


def main():
    squares()
    assert len(orb(x, y)) == len(orb(x, mul(A, y, inv(A)))) == 1
    for h, u in enumerate((A, mul(x, A), mul(A, y), mul(x, A, y))):
        w = mul(x, u)
        assert count(u) == count(w) == 15
        o = 12 * h

        def shifted(*ids, off=o):
            return [i + off for i in ids]

        for row in [shifted(9, 13, 12), shifted(10, 11, 15)]:
            assert [u[i] for i in row] == row[1:] + row[:1]
        for i in shifted(13, 10):
            assert w[i] == i
        assert [(y[i] - o) for i in shifted(13, 10)] == [14, 9]
        test = shifted(9, 12, 15, 11, 14)
        assert circuit(w, test) == test
        added = mul(matching(56, [(i, y[i]) for i in shifted(13, 10)]), w)
        test = shifted(9, 12, 15, 11, 13, 10)
        assert circuit(added, test) == test
        rem, batches = closure(u, w, y, [])
        assert not rem
        assert list(map(len, batches)) == (
            [0, 10, 13, 4, 1] if h < 2 else [0, 11, 12, 3, 2]
        )
    print(
        "Both dihedral orbits, 27 free eliminations, four forced crossings and four closures verified"
    )


if __name__ == "__main__":
    main()
