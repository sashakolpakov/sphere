"""Check one protected obstruction and its cyclic insertion in the commutator mother."""

from verify_binary_commutator_rotations import circuits, colours
from verify_half_turn_group import actual
from verify_two_hub_rotations import c, inv, mul, o
from verify_uniform_eight_cycle import eliminate, perm

V = perm(
    30,
    (0, 18, 20),
    (1, 29, 28),
    (2, 19, 22),
    (3, 21, 15),
    (4, 23, 11),
    (5, 16, 26),
    (6, 17, 24),
    (7, 10, 13),
    (8, 9, 14),
    (12, 27, 25),
)
B = tuple((i + 15) % 30 for i in range(30))


def graph():
    edge = {}
    for i, t in enumerate(V):
        s = 4 * (i % 15) + i // 15
        y = 4 * (t % 15) + 2 + t // 15
        edge[s], edge[y] = y, s
    return edge


def cuts(edge):
    m = ((2, 3, 1),) * 15
    internal = []
    observed = set()
    vertices = {1, 14, 13, 7, 10, 12}
    for a in range(3):
        for _, row in circuits(m, edge, a, edge):
            if 0 in row:
                assert not any(x // 4 in vertices for x in row)
                continue
            internal.append((a, row))
            for j in vertices:
                if not set(range(4 * j, 4 * j + 4)) <= row:
                    continue
                for z in (1, 2, 3):
                    n = [list(t) for t in m]
                    n[j][a] = z
                    if len(list(circuits(n, edge, a, row))) == 2:
                        observed.add((j, a, z))
    assert observed == {
        (7, 2, 3),
        (13, 2, 3),
        (10, 1, 2),
        (10, 2, 2),
        (12, 0, 3),
        (12, 2, 3),
    }
    for i in range(1, 30):
        x = 4 * (i % 15) + i // 15
        assert sum(x in row for _, row in internal) >= 2
    return internal


def obstruction(edge, internal):
    # Use just the nine marked edges. Relax every cut choice except
    # the noncrossing condition for the two visits at 7 and at 13.
    starts = (1, 29, 28, 13, 7, 10, 12, 25, 27)
    core = {4 * (i % 15) + i // 15 for i in starts}
    core |= {edge[i] for i in core}
    assert all(sum(i in row for _, row in internal) == 3 for i in core)
    arow = next(row for f, row in internal if f == 2 and 4 * 7 in row)
    x = min(arow)
    visits = []
    while not visits or x != min(arow):
        visits.append(x // 4)
        x = edge[x] ^ 1
    assert [v for v in visits if v in (7, 13)] == [13, 7, 13, 7]
    for mask in range(16):
        if mask & 3 == 3:
            continue
        m = [[2, 3, 1] for _ in range(15)]
        for k, (j, a, z) in enumerate([(13, 2, 3), (7, 2, 3), (10, 2, 2), (12, 2, 3)]):
            if mask >> k & 1:
                m[j][a] = z
        assert colours(m, edge, [(f, core) for f in range(3)]) is None


def ring(k):
    # Join k copies directly on their selected edges, including k=1.
    b = tuple(30 * j + i for j in range(k) for i in B)
    v = [30 * j + i for j in range(k) for i in V]
    for j in range(k):
        v[30 * j] = 30 * ((j + 1) % k) + V[0]
    v = tuple(v)
    assert o(b, v) == 1
    assert c(v) == 9 * k + 1 and c(mul(b, v)) == 4 * k + 1
    assert o(b, mul(inv(v), b, v)) == 2 * k + 1
    eliminate(actual(v, b, 0), 30 * k)


def main():
    edge = graph()
    obstruction(edge, cuts(edge))
    for k in (1, 2, 3, 5):
        ring(k)
    print("Protected crossing and normal generation verified.")


if __name__ == "__main__":
    main()
