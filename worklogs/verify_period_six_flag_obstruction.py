"""Verify the affine identities and the normal-generation defect at period six."""

from verify_small_period_flag_blocks import binary_rank_after_returns, inv, mul, order


def affine_chart(modulus):
    sites = [(x, y) for x in range(modulus) for y in range(modulus)]
    names = {v: j for j, v in enumerate(sites)}
    def perm(fn):
        return tuple(names[tuple(a % modulus for a in fn(x, y))] for x, y in sites)

    # The basis is 1,zeta, with zeta squared equal to zeta minus one.
    p = perm(lambda x, y: (-y, x+y))
    omega = mul(p, p)
    first = perm(lambda x, y: (x+1, y))
    second = perm(lambda x, y: (x, y+1))
    b = mul(first, omega)
    t = mul(b, p)
    assert mul(p, mul(first, inv(p))) == second
    assert mul(p, mul(second, inv(p))) == mul(inv(first), second)
    assert order(p) == 6 and order(b) == 3 and order(t) == 2
    assert sum(p[i] == i for i in range(len(sites))) == 1
    assert sum(b[i] == i for i in range(len(sites))) == int(modulus % 3 != 0)
    assert sum(t[i] == i for i in range(len(sites))) == int(modulus % 2 != 0)
    return p, b, t, names


def check_nine_sites():
    p, b, t, names = affine_chart(3)
    units = [names[(1, 0)]]
    while p[units[-1]] != units[0]:
        units.append(p[units[-1]])
    assert len(units) == 6
    # h(1)=-omega^(-1)/2=zeta^4 in this ring.
    h = list(range(9))
    for i, x in enumerate(units):
        h[x] = units[(4-i) % 6]
    h = tuple(h)
    a = mul(h, inv(b))
    assert order(h) == 2 and mul(h, mul(p, h)) == inv(p)
    assert order(a) == 3 and order(mul(a, t)) == 2
    assert a[names[(1, 0)]] == names[(0, 0)]
    assert a[names[(0, 0)]] == names[(2, 0)]
    assert a[names[(2, 0)]] == names[(1, 0)]
    assert sum(h[i] == i for i in range(9)) == 5
    assert binary_rank_after_returns(a, b, t, p) == 1


def check_rank_identity():
    # Double the difference to avoid fractional integer divisions.
    for n, u3, u6, self_six in [(3, 1, 0, 0), (9, 1, 1, 1), (27, 1, 2, 2),
                                  (57, 3, 2, 5)]:
        fixed_h = 3*u3 + 2*u6
        assert fixed_h == 3+2*self_six
        assert (n+3*fixed_h) % 12 == (n+3) % 6 == 0
        graph_rank = n//3-(n+3*fixed_h)//12-(n+3)//6+1
        six = (n-3)//6
        assert (six-self_six) % 2 == 0
        returns = 2+(six+self_six)//2
        assert 2*(graph_rank+2*u3+u6+1-returns) == 1+u3


if __name__ == "__main__":
    for modulus in (3, 5, 6, 9, 15):
        affine_chart(modulus)
    check_nine_sites()
    check_rank_identity()
    print("Verified the period-six affine identities, orbit-rank balance, and the nine-site action with one surviving binary character.")
