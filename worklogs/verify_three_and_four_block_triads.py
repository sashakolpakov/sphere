"""Compare the full native return groups in the cyclic three- and four-phase models."""

from verify_double_colour_black_splices import triangulation
from verify_rectangle_return_group import doubled, filled_group
from verify_two_cyclic_return_splittings import after, components, inverse


def walk(rows, word):
    result = list(range(len(rows[0])))
    for index in word:
        edge = rows[abs(index) - 1]
        result = after(edge if index > 0 else inverse(edge), result)
    return result


def construct(l, m, q):
    if q == 3:
        # b = l; c = l^-1 m^-1 in traversal order.
        c = walk((l, m), (-1, -2))
        generators = (l, c)
        table = (((), (1,), (1, -2, -1)), ((), (2,), (1, 2)), ((), (-2, -1), (-1,)))
        raw_role = ((0, 1, 2), (2, 0, 1), (0, 1, 2))
    else:
        generators = (l, m)
        table = (((), (), ()), ((), (-1,), (-2, -1)), ((), (-2,), (1,)), ((), (2, 1), (2,)))
        raw_role = ((0, 1, 2), (0, 1, 2), (0, 2, 1), (0, 2, 1))

    n = len(l)
    size = q * 3 * n
    p = [0] * size
    for j, (sheet_roles, arrows) in enumerate(zip(raw_role, table)):
        next_j = (j + 1) % q
        for role, word in enumerate(arrows):
            transport = walk(generators, word)
            for i, target in enumerate(transport):
                site = 3 * (j * n + i) + sheet_roles[role]
                p[site] = 3 * (next_j * n + target) + raw_role[next_j][role]
    r = [3 * i + role for i in range(q * n) for role in (1, 0, 2)]
    s = [3 * i + role for i in range(q * n) for role in (0, 2, 1)]
    assert len(components(p, r, s)) == 1

    def read(j, role):
        return [(p[3 * (j * n + i) + raw_role[j][role]] // 3) % n for i in range(n)]

    recovered = (read(0, 1), read(2, 1)) if q == 3 else (read(2, 2), read(3, 2))
    assert recovered == (l, m)
    return p, r, s


def check(q, l, m, expected, sphere):
    p, r, s = construct(l, m, q)
    x, y = after(p, r), after(p, after(r, after(s, r)))
    unit = list(range(len(p)))
    a = doubled(unit, unit, True)
    alpha, beta = doubled(x, r, True), doubled(s, y, True)
    c = after(a, alpha)
    native = filled_group(dict(a=a, b=beta, c=c), ('a', 'b', 'c', 'bA', 'cA', 'cB'))
    pure = filled_group(dict(l=l, m=m), ('l', 'm', 'lmLM'))
    assert native.abelianisation() == pure.abelianisation()
    assert str(pure.abelianisation()) == expected
    tri = triangulation((list(range(2 * len(p))), a, beta, c))
    assert tri.size() == 12 * q * len(l)
    assert tri.isSphere() == sphere
    if sphere:
        native.simplify()
        assert native.countGenerators() == 0


if __name__ == "__main__":
    for phases in (3, 4):
        check(phases, [0], [0], '0', True)
        check(phases, [1, 0, 2], [2, 1, 0], '0', True)
        check(phases, [1, 2, 0], [1, 2, 0], 'Z_3', False)
    print("Both phase tables decode the pair and reproduce all six native controls.")
