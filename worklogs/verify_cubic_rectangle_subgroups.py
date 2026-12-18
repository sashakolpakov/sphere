"""Compare the two-exception fibre and diagonal lattices to the cubic mother's rows."""

from random import Random

from verify_two_stem_rotation_transfers import compose, first_returns, inverse, rank


def native(rows):
    """Edge indices are named at their row vertex; Q transports through a column."""
    degree = len(rows[0][0])
    back = [[inverse(matching) for matching in row] for row in rows]
    p, q = [], []
    for row in range(3):
        for col in range(3):
            for i in range(degree):
                p.append((3 * row + (col + 1) % 3) * degree + i)
                nr = (row + 1) % 3
                q.append((3 * nr + col) * degree + back[nr][col][rows[row][col][i]])
    return p, q


def is_connected(perms):
    seen = {0}
    todo = [0]
    while todo:
        i = todo.pop()
        for p in perms:
            j = p[i]
            if j not in seen:
                seen.add(j)
                todo.append(j)
    return len(seen) == len(perms[0])


def dimension(perms, words):
    assert is_connected(perms)
    return (len(perms) - 1) * len(perms[0]) + 1 - rank(
        row for word in words for row in first_returns(perms, word)
    )


def grid_dimension(a, b, c, d):
    ident = list(range(len(a)))
    p, q = native([[ident, ident, ident], [ident, a, b], [ident, c, d]])
    return dimension((p, q), [(1,), (2,), (-2, -1, 2, 1)])


def four_cells(x, y, z):
    n = len(x)
    first, second = x, compose(z, compose(y, inverse(z)))
    shifts = [z, compose(second, compose(z, first))]
    reverse_shifts = [inverse(v) for v in shifts]
    a, b, c, d = [], [], [], []
    for s in range(2):
        for t in range(2):
            for i in range(n):
                a.append((2 * (1 - s) + t) * n + i)
                b.append((2 * (1 - s) + t) * n
                         + (reverse_shifts if s else shifts)[t][i])
                c.append((2 * s + 1 - t) * n + i)
                d.append((2 * s + 1 - t) * n + (second if s else first)[i])
    return a, b, c, d


def lattice(s, t):
    # Translation coordinates in each moving sign frame are x+y and x-y.
    sites = [(i, j, u, v) for i in (-1, 1) for j in (-1, 1)
             for u in range(2 * s) for v in range(2 * t) if (u - v) % 2 == 0]
    lookup = {site: i for i, site in enumerate(sites)}
    a, b, c, d = [], [], [], []
    for i, j, u, v in sites:
        a.append(lookup[-i, j, u, v])
        b.append(lookup[i, -j, u, v])
        c.append(lookup[i, -j, (u + j) % (2 * s), (v - j) % (2 * t)])
        d.append(lookup[-i, j, (u + i) % (2 * s), (v + i) % (2 * t)])
    return a, b, c, d


def matching(rng, n):
    order = list(range(n))
    rng.shuffle(order)
    result = [0] * n
    for i, j in zip(order[::2], order[1::2]):
        result[i], result[j] = j, i
    return result


def main():
    rng = Random(95137)
    count = 0
    for n in range(2, 12, 2):
        for _ in range(12):
            x, y = matching(rng, n), matching(rng, n)
            z = list(range(n))
            rng.shuffle(z)
            if is_connected((x, y, z)):
                small = dimension((x, y, z),
                                  [(1,), (2,), (3,), (1, 3), (2, 3), (1, 2, 3)])
                assert small == grid_dimension(*four_cells(x, y, z))
                count += 1
    for s, t in [(1, 1), (1, 2), (2, 2), (2, 3), (1, 4), (3, 3)]:
        assert grid_dimension(*lattice(s, t)) == 0
    print(f"{count} two-exception rank comparisons, six passing diagonal lattices")


if __name__ == "__main__":
    main()
