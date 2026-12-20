"""Compare consecutive-power equations with the registered Klein action."""

from random import Random

from verify_commuting_tree_slope import S3
from verify_imprimitive_klein_registrations import lift
from verify_two_square_powers import power, prefix
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def chain(s):
    k = (s + 1) // 2
    vertices = [[0]]
    for j in range(1, k):
        i = 4 * j
        middle = [i + 2, i + 3, i + 1] if s % 2 and j == k - 1 else [i]
        vertices.append(([i - 5] if j > 1 else []) + [i - 2] + middle + [i - 3])
    i = 4 * k - 4
    vertices.append(([i - 1] if i else []) + ([i] if s % 2 else [i + 1, i + 3, i + 2]))
    assert sorted(i for row in vertices for i in row) == list(range(4 * k))
    return vertices


def compare(s, f, p, d, x, *, labelled=False):
    m = len(x)
    e = perm(m)
    k = (s + 1) // 2
    vertices = chain(s)
    h = perm(4 * k, *vertices)
    a = tuple(i ^ 1 for i in range(4 * k))
    z = tuple(i ^ 2 for i in range(4 * k))
    l = inv(p) if s % 2 else p
    hh = lift(h, [f] + [e] * (4 * k - 1))
    aa = lift(a, [e] * (4 * k - 4) + [l, inv(l)] * 2)
    zz = lift(z, [e] * (4 * k - 4) + [d] * 4)
    regs = [None] * (4 * k)
    for j, row in enumerate(vertices):
        t = power(x, j)
        for i in row:
            regs[i] = t
    change = lift(perm(4 * k), regs)
    assert mul(hh, change) == mul(change, hh)
    reg = mul(inv(change), zz, change)
    assert tuple(i % m for i in reg[:m]) == (inv(x) if k > 1 else mul(inv(x), d))
    if not labelled:
        assert prefix(d, f) and prefix(p, f)
        assert transitive(hh, aa) and transitive(hh, reg)
        assert cycles(mul(hh, aa)) == cycles(mul(hh, reg)) == cycles(hh) == k * m + 1
    actual = mul(aa, reg) == mul(reg, aa)
    assert actual == (
        mul(d, x, d) == inv(x) and mul(power(x, s), p) == mul(d, p, d, power(x, s - 1))
    )
    v = mul(d, power(x, s))
    y = mul(d, v)
    r = mul(p, d)
    w = mul(inv(r), v, r, v)
    assert actual == (
        inv(v) == v
        and mul(y, w) == mul(w, y)
        and power(y, 2 * s - 1) == power(w, s)
        and mul(y, y, inv(w)) == x
    )
    if actual:
        assert power(x, 2 * s - 1) == w
    return actual


def main():
    rng = Random(198)
    yes = no = 0
    for s in range(2, 23):
        b = 2 * s - 1
        m = 2 * b
        f = perm(m, list(range(m)))
        d = tuple(i ^ 1 for i in range(m))
        p = mul(f, d)
        v = power(f, b)
        x = power(mul(d, v), 2)
        assert compare(s, f, p, d, x)
        for z in (perm(m), tuple(rng.sample(range(m), m))):
            compare(s, f, p, d, z)
        if s > 10:
            continue
        bare = [perm(3)] * m
        for _ in range(8):
            labels = [rng.choice(S3) for _ in range(m)]
            if compare(
                s,
                lift(f, bare),
                lift(p, bare),
                lift(d, bare),
                lift(x, labels),
                labelled=True,
            ):
                yes += 1
            else:
                no += 1
        # A nontrivially labelled solution. D lifts a reflection, P equals D.
        # X^s D=D X^(s-1) reduces to X^(2s-1)=1.
        e = perm(3)
        u = perm(3, (0, 1))
        t = perm(3, (1, 2))
        right = lift(x, bare)
        gauge = lift(perm(m), [u, u, t, t] + [e] * (m - 4))
        new = mul(inv(gauge), right, gauge)
        assert right != new
        assert compare(
            s, lift(f, bare), lift(d, bare), lift(d, bare), new, labelled=True
        )
    assert no and not yes
    print("Both parities through s=22, labelled substitutions through s=10")


if __name__ == "__main__":
    main()
