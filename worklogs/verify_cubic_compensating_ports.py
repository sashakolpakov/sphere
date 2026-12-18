"""Compare the compensated cubic-port presentation with literal native returns."""

from verify_ribbon_obstruction_for_one_short_return import compose, inverse, native_betti, orbits


def cycle_count(p):
    return len(orbits(range(len(p)), p))


def check(blocks, phases):
    k = len(blocks)
    n = 3 * k
    s = tuple(3 * (i // 3) + (i + 1) % 3 for i in range(n))
    q0 = tuple((i + 3) % n if i % 3 == 0 else i for i in range(n))
    h = tuple(3 * blocks[i // 3] + (i + phases[i // 3]) % 3 for i in range(n))
    a = compose(h, inverse(s))
    b = compose(inverse(h), q0)
    # Use the four-role table after absorbing h on x. Indices n+i are unary guards.
    m = 2 * n
    r = tuple(n + i for i in a) + b
    for joined in (False, True):
        z_action = tuple((i + n) % m if joined else i for i in range(m))
        x_action = s + tuple(range(n, m))
        aa = (z_action + tuple(range(2*m, 3*m)) + tuple(range(m, 2*m))
              + tuple(3*m + v for v in x_action))
        tt = tuple(range(m, 4*m)) + r
        assert len(orbits(range(4*m), aa, tt)) == 1
        prediction = 2*n - k + 1 - cycle_count(a) - cycle_count(compose(s, b)) if joined else 0
        assert native_betti(aa, tt) == prediction
        assert (prediction == 0) == (not joined or h == s)


if __name__ == "__main__":
    for k in (1, 4, 13):
        check(tuple(range(k)), (1,) * k)
        check(tuple(range(k)), (0,) * k)
        check(tuple(reversed(range(k))), tuple(i % 3 for i in range(k)))
    print("Literal native ranks agree with both four-role presentations through 312 sheets.")
