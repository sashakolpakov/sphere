"""Test the chain rotations, four-layer transpose and inverse cubic test."""

from itertools import permutations, product

from verify_all_commuting_registers import invariants
from verify_shift_four_plane_pairs import count, cycles, orbits
from verify_uniform_eight_cycle import inv, mul, perm, transitive


def prefix(p, a):
    return count(p) + count(mul(inv(p), a)) == len(p) + 1


def chain(h, layers):
    """Build both turn matchings and the unreduced based walk presentation."""
    d, n = len(layers) + 1, len(h)
    slots, rows, left, right = [[] for _ in range(d * n)], [], [], []
    pins = []
    delta = h

    def edge(t, i):
        return n * t + i + 1

    def walk(names, roles):
        base = len(left)
        rows.append(names)
        for k, (x, r) in enumerate(zip(names, roles)):
            slots[abs(x) - 1].append((r, base + k))
            left.append(base + (k ^ 1))
            right.append(base + (k - 1 if k % 2 == 0 else k + 1) % len(names))

    for i, j in enumerate(h):
        walk([-edge(0, i), edge(0, j)], [2, 3])
    for t, p in enumerate(layers + [perm(n)]):
        parts = list(orbits(p, delta))
        assert count(p) + count(delta) + count(mul(p, delta)) == n + 2 * len(parts)
        pins.extend([edge(t, min(c))] for c in parts)
        if t == d - 1:
            break
        delta = mul(h, p)
        for i in range(n):
            walk(
                [-edge(t, i), edge(t, p[i]), -edge(t + 1, delta[i]), edge(t + 1, i)],
                [0, 1, 3, 2],
            )
    rot = perm(len(left), *[[i for _, i in sorted(s)] for s in slots])
    assert len(left) == (4 * d - 2) * n
    for matching, num in ((left, len(pins)), (right, 1)):
        assert len(list(orbits(rot, matching))) == num
        assert count(mul(rot, matching)) + d * n == len(left) // 2 + 2 * num
    # Identify a shuffled right graph with the fixed indexed model from one slot.
    shuffle = tuple((13 * i + 3) % len(left) for i in range(len(left)))
    if len(set(shuffle)) < len(shuffle):
        shuffle = tuple(reversed(range(len(left))))
    r, q, p = [mul(shuffle, z, inv(shuffle)) for z in (rot, right, left)]
    origin = (0, 0, 0)  # (layer, site, role)
    placement = {origin: shuffle[dict(slots[0])[0]]}
    todo = [origin]
    for t, j, role in todo:
        i = placement[t, j, role]
        rot_role = (role + 1) % 4 if t < d - 1 else 5 - role
        if role == 0:
            target = t + 1, j, 2
        elif role == 1:
            target = t + 1, h[j], 3
        elif role == 2:
            target = (t - 1, j, 0) if t else (0, h[j], 3)
        else:
            target = (t - 1, inv(h)[j], 1) if t else (0, inv(h)[j], 2)
        for key, dest in [((t, j, rot_role), r[i]), (target, q[i])]:
            if key not in placement:
                todo.append(key)
                placement[key] = dest
            assert placement[key] == dest
    names = {i: key for key, i in placement.items()}
    assert len(names) == len(left)
    for t, expected in enumerate(layers):
        assert tuple(names[p[placement[t, j, 0]]][1] for j in range(n)) == expected
    return invariants(d * n, pins + rows)


def front(t, pi):
    """Represent A_i by 2i and B_i by 2i+1."""
    n = len(t)
    a, b = lambda i: 2 * i, lambda i: 2 * i + 1
    h = tuple(z for i in range(n) for z in [b(i), a(t[i])])
    p = perm(2 * n, *[(b(i), a(t[i])) for i in range(n)])
    (order,) = cycles(inv(t))
    q = perm(2 * n, [z for i in order for z in (b(i), a(pi[i]))])
    assert mul(h, q) == tuple(z for i in range(n) for z in (a(inv(pi)[i]), b(pi[i])))
    return h, [p, q]


def tail(t, rho):
    return tuple(z for i in range(len(t)) for z in (2 * inv(t)[i] + 1, 2 * rho[i]))


def four(t, pi, rho):
    assert prefix(rho, t) and prefix(mul(inv(pi), rho, pi), t)
    assert count(pi) == count(rho)
    assert transitive(pi, mul(t, pi, inv(t)), mul(rho, inv(t)))
    h, layers = front(t, pi)
    names = {i: k for k, part in enumerate(cycles(pi), 1) for i in part}
    rows = [[names[i] for i in c] for c in cycles(rho)]
    assert chain(h, layers + [tail(t, rho)]) == invariants(count(pi), rows)


def labels_four(t, pi, rho):
    """Choose the middle c values in S3 and solve the actual chain rows."""
    h, layers = front(t, pi)
    layers += [tail(t, rho)]
    n = len(t)
    chain(h, layers)
    cycles_pi = list(cycles(pi))
    group = list(permutations(range(3)))
    one = perm(3)
    for values in product(group, repeat=len(cycles_pi)):
        c = {i: g for orbit, g in zip(cycles_pi, values) for i in orbit}

        def words(order, c=c):
            return all(mul(*(c[i] for i in orbit)) == one for orbit in cycles(order))

        direct = words(rho) and words(t)
        # v(0) based, with h_2 constant on the b bank.
        v, cur = {0: one}, 0
        for _ in range(n - 1):
            cur = t[cur]
            v[cur] = mul(inv(c[cur]), v[inv(t)[cur]])
        u = [mul(c[i], v[i]) for i in range(n)]
        second = []
        for i in range(n):
            second += [mul(inv(v[inv(pi)[i]]), v[i]), one]
        third = [x for i in range(n) for x in (u[i], v[i])]
        chain_values = [[one] * (2 * n), second, third, [None] * (2 * n)]
        end = mul(h, layers[-1])
        for orbit in cycles(end):
            last = chain_values[-1]
            last[orbit[0]] = one
            for i in orbit[:-1]:
                last[end[i]] = mul(last[i], inv(third[i]), third[layers[-1][i]])
        valid = True
        for row, nxt, p in zip(chain_values, chain_values[1:], layers):
            for i, j in enumerate(p):
                valid &= mul(inv(row[i]), row[j]) == mul(inv(nxt[i]), nxt[h[j]])
        assert valid == direct


def triangles(r, p, *, order_three=False):
    m = len(r)
    y, z = mul(r, r, inv(p)), mul(r, p)
    assert mul(r, r) == mul(y, inv(r), z)
    assert y == mul(r, r, inv(z), r)
    rows = [[i + 1, r[i] + 1, p[i] + 1] for i in range(m)]

    # Slots (i, role, end), end 0 at arrival, 1 at departure.
    def slot(i, role, end):
        return 6 * i + 2 * (role % 3) + end

    rotation = perm(
        6 * m,
        *[
            [slot(i, role, end) for role in (0, 1 - 2 * end, 2 - 4 * end)]
            for i in range(m)
            for end in (0, 1)
        ],
    )
    turn = perm(
        6 * m,
        *[
            (slot(row[k] - 1, k, 0), slot(row[(k + 1) % 3] - 1, k + 1, 1))
            for row in rows
            for k in range(3)
        ],
    )
    assert count(mul(rotation, turn)) == count(y) + count(z) + count(mul(inv(y), z))
    assert len(list(orbits(rotation, turn))) == len(list(orbits(y, z)))
    if not transitive(r, p):
        assert not transitive(y, z)
        return
    if not transitive(y, z):
        f = {i: j for j, c in enumerate(orbits(y, z)) for i in c}
        x = [f[r[i]] - f[i] for i in range(m)]
        assert any(x) and all(sum(x[i - 1] for i in row) == 0 for row in rows)
        return
    assert count(mul(rotation, turn)) == m + 2
    # Decode the colours from one known arrival dart.
    colours = {0: 0}
    work = [0]
    for i in work:
        for j, colour in [
            (turn[i], colours[i]),
            (rotation[i], (colours[i] + (1 if i % 2 == 0 else -1)) % 3),
        ]:
            if j not in colours:
                colours[j] = colour
                work.append(j)
            assert colours[j] == colour
    assert len(colours) == 6 * m
    maps = [[None] * m for _ in range(3)]
    for i in range(0, 6 * m, 2):
        maps[colours[i]][i // 6] = turn[i] // 6
    a, b, g = map(tuple, maps)
    assert (a, b, g) == (r, mul(p, inv(r)), inv(p))
    assert mul(a, inv(b)) == y and mul(a, inv(g)) == z
    assert mul(b, inv(g)) == mul(inv(y), z)
    if order_three:
        assert invariants(m, rows) == (0, [3])
    if m <= 4:
        group = list(permutations(range(3)))
        for x in product(group, repeat=m):
            for i, j in enumerate(p):
                assert j == inv(r)[z[i]]
                word = mul(x[i], x[r[i]], x[j])
                # Y = r^2 Z^-1 r, starting at j.
                assert mul(x[j], x[inv(z)[r[j]]], x[r[inv(z)[r[j]]]]) == mul(
                    x[j], word, inv(x[j])
                )


if __name__ == "__main__":
    chain(perm(1), [perm(1)])
    chain(perm(4, [0, 1, 2, 3]), [perm(4, [0, 1]), perm(4), perm(4, [1, 3])])
    for size in (2, 4, 8):
        successor = perm(size, list(range(size)))
        four(successor, successor, successor)
        four(successor, perm(size), perm(size))
    successor = perm(5, [0, 1, 2, 3, 4])
    block = perm(5, [0, 1, 2, 3])
    four(successor, block, block)
    labels_four(successor, block, block)
    # Include a nonredundant T product in (4).
    labels_four(perm(4, [0, 1, 2, 3]), perm(4), perm(4, [0, 2], [1, 3]))
    for size in (1, 2, 4, 5, 7, 8):
        shift = perm(size, list(range(size)))
        triangles(mul(shift, shift), shift, order_three=True)
    triangles(perm(2, [0, 1]), perm(2), order_three=True)
    triangles(perm(4, [0, 1], [2, 3]), perm(4, [1, 2]))
    triangles(perm(3, [0, 1, 2]), perm(3, [0, 2, 1]))
    triangles(perm(4), perm(4))
    print("Verified the two chain rotations, four layers and the cubic turn test.")
