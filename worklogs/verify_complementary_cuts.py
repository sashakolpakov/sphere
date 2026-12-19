"""Read the two fixed permutations and the full cycle from a complementary chart."""

from verify_three_phase_planar_interpolations import (
    inverse,
    orbits,
    product,
    tietze_trivial,
)
from verify_uniform_reset_all_degrees import (
    common_order,
    is_plane,
    read_children,
    reset_depth,
    set_cycle,
    strong,
)


def check(omega, colours):
    n = len(omega)
    ids = range(n)
    s = [None] * n
    set_cycle(s, omega)
    rho = [None] * n
    for c in (0, 1):
        set_cycle(rho, [omega[j] for j in ids if colours[j] == c])
    incoming = []
    for i, start in enumerate(omega):
        row = []
        while True:
            row.append((start, colours[i]))
            start = s[start]
            if start == rho[omega[i]]:
                break
        incoming.append(row)
    ab = read_children(incoming)
    assert len(set(map(tuple, ab))) == n
    assert is_plane(incoming) and strong(ab) and reset_depth(ab) is None
    for e in (0, 1):
        slots = [[(k, t ^ e) for k, t in row] for row in incoming]
        order = common_order(slots, read_children(slots))
        assert [s[v] for v in order] == order[1:] + order[:1]

    j = [6 * i + k for i in ids for k in (3, 4, 5, 0, 1, 2)]
    z = [None] * len(j)
    for i, row in enumerate(incoming):
        darts = [6 * i + 5] + [6 * x + t for x, t in row]
        set_cycle(z, darts)
        set_cycle(z, [j[k] for k in reversed(darts)])
    jp = product(j, z)
    mixed = {}
    for v in ids:
        (u,) = [jp[6 * v + 3 + t] for t in (0, 1) if jp[6 * v + 3 + t] % 6 < 3]
        mixed[v] = u // 6
    p = [jp[6 * x + 2] // 6 for x in ids]
    last = [None] * n
    for i in ids:
        last[mixed[i]] = mixed[jp[6 * i + 5] // 6]
    assert p == list(omega)
    assert len(orbits([p, last])) == 1
    for x, row in enumerate(incoming):
        assert mixed[x] == s[x]
        assert last[s[x]] == rho[p[x]] == s[row[-1][0]]
    recovered = {x: s[x] for x, row in enumerate(incoming) if len(row) > 1}
    back = inverse(last)
    while len(recovered) < n:
        before = len(recovered)
        for i in ids:
            if i not in recovered and p[i] in recovered:
                recovered[i] = back[recovered[p[i]]]
        assert len(recovered) > before
    assert [recovered[i] for i in ids] == s

    tietze_trivial(n, [[a + 1, b + 1, -i - 1] for i, (a, b) in enumerate(ab)])
    tietze_trivial(
        n, [[v + 1 for v, _ in row] + [-i - 1] for i, row in enumerate(incoming)]
    )
    increments = [[p[x] + 1, -x - 1, s[x] + 1, -last[s[x]] - 1] for x in ids]
    tietze_trivial(n, [[1]] + increments)


if __name__ == "__main__":
    check((2, 3, 0, 6, 7, 4, 1, 5), (0, 0, 1, 0, 1, 0, 1, 1))
    print("Checked complementary cuts, full-cycle recovery and the three word lists.")
