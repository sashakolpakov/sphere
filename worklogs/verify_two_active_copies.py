"""Check the active copies against the original windows and coefficient tests."""

from random import Random

from verify_antipodal_klein_action import check
from verify_five_directed_returns import parts
from verify_three_layer_character_defects import rank
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def sums(*args):
    return [[i + 1 for i in row] for p in args for row in parts(p)]


def test(f, g, l, tau, rng, plane=False):
    n = len(l)
    ii = range(n)
    one = perm(n)
    assert all(len(o) % 2 == 1 for o in parts(tau))
    assert inv(l) == mul(tau, f, inv(tau), inv(tau), inv(g), tau)
    u, v, t = mul(inv(f), l), mul(g, l), mul(tau, l)
    assert mul(tau, tau, tau) == mul(t, inv(v), t, t, inv(u))

    def blocks(*args):
        return tuple(n * j + i for j, p in args for i in p)

    a = blocks((0, f), (2, one), (1, one), (3, one))
    beta = blocks((3, one), (1, g), (2, one), (0, one))
    b = blocks((2, mul(inv(l), f)), (0, l), (3, one), (1, mul(inv(g), inv(l))))
    k = blocks((1, tau), (0, inv(tau)), (2, one), (3, one))
    d = mul(inv(a), k, inv(b), k, beta)
    assert d == blocks(
        (1, one), (0, mul(inv(tau), inv(tau))), (2, mul(tau, u)), (3, mul(l, g, tau))
    )
    assert len(parts(a, b, beta)) == len(parts(f, g, l))
    count = cycles(f) + cycles(g) + cycles(u) + cycles(v)
    assert (
        cycles(a) + cycles(beta) + cycles(mul(b, inv(a))) + cycles(mul(b, beta))
        == 6 * n + count
    )
    if plane:
        assert count == 2 * n + 2 and transitive(a, b, beta)
    rows = sums(tau, mul(u, tau), mul(l, g, tau))
    for i in ii:
        rows.append([1 + i, 1 + tau[i], -1 - f[i], -1 - l[tau[f[i]]]])
    dim = n - rank(rows)
    assert dim == check(a, b, beta, k, d, rng)
    if mul(tau, tau, tau) == mul(t, t, t) == one:
        assert u == mul(t, inv(v), inv(t))
        reduced = sums(t, tau, mul(u, tau), mul(inv(u), tau))
        reduced.extend([[i + 1, -1 - u[i]] for i in ii])
        # p_j=z_(tau^-1 j).
        back = inv(tau)
        converted = [
            [(1 if x > 0 else -1) * (1 + back[abs(x) - 1]) for x in row]
            for row in reduced
        ]
        assert n - rank(converted) == n - rank(rows + converted) == dim
    return dim


if __name__ == "__main__":
    rng = Random(321001)
    for n in (3, 5, 7, 9, 11, 13):
        tau = perm(n, tuple(range(n)))
        f = tuple((-i) % n for i in range(n))
        g = mul(tau, tau, f, inv(tau), inv(tau))
        assert test(f, g, perm(n), tau, rng, True) == 0
    for n, k in [(7, 2), (13, 3), (19, 7)]:
        tau = tuple(k * i % n for i in range(n))
        t = tuple((k * i + 1) % n for i in range(n))
        l = mul(inv(tau), t)
        for v in [perm(n), perm(n, (0, 1)), perm(n, (0, 4))]:
            u = mul(t, inv(v), inv(t))
            test(mul(l, inv(u)), mul(v, inv(l)), l, tau, rng, True)
    for n in range(1, 13):
        tau = perm(n, tuple(rng.sample(range(n), n if n % 2 else n - 1)))
        l = tuple(rng.sample(range(n), n))
        f = tuple(rng.sample(range(n), n))
        g = mul(tau, l, tau, f, inv(tau), inv(tau))
        test(f, g, l, tau, rng)
    print("6 path actions, 9 cubic actions and 12 numerical window checks passed.")
