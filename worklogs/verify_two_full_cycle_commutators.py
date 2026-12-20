"""Check both full cycles and their prefix trees on lifted inputs."""

from verify_alternating_transport_products import comm, many
from verify_positive_to_three import Components, check_helper, choose_intervals, realize
from verify_positive_to_two import cases, check
from verify_residue_complements import cycles, inv, length


def connected(p, q):
    u = Components(enumerate(p))
    for i, j in enumerate(q):
        u.link(i, j)
    return len({u(i) for i in range(len(p))}) == 1


def check_trees(p, pi, b, s):
    d = len(p)
    x, y = many((inv(s), pi)), inv(s)
    h, z = many((p, b)), p
    assert many((inv(y), x)) == pi
    assert many((inv(z), h)) == b
    assert length(y) + length(z) == length(h) == length(x) == d - 1
    assert comm(x, z) == comm(y, h)
    assert connected(z, pi)
    assert connected(z, many((pi, p, inv(pi))))
    q = len(cycles(z))
    f = comm(inv(p), pi)
    assert f == comm(b, s)
    assert length(f) == 2 * q - 2
    assert 3 * min(q - 1, d + 1 - 2 * q) <= d - 1
    for c in cycles(f):
        assert len(c) % 2 == 1
        names = set(c)
        assert all(b[i] in names and s[i] in names for i in c)
    check_helper(b, s)
    a = (pi, inv(x), y)
    r = (z, b, inv(h))
    assert (
        many(tuple(u for pair in zip(a, r, strict=True) for u in pair))
        == many(a)
        == many(r)
        == tuple(range(d))
    )


if __name__ == "__main__":
    for p, pi in cases():
        check_trees(
            *check(*realize(p, pi, choose_intervals(p, pi), True, return_action=True))
        )
    print(
        "Both full cycles, the common commutator and the forced second group verified."
    )
