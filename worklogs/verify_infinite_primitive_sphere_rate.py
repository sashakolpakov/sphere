"""Certify the sphere rate by retaining all reassemblies of the primitive stock."""

from fractions import Fraction
from functools import lru_cache

from count_collar_free_reassemblies import census_stock
from verify_multivertex_native_sphere_rate import decoration_weights, profile_mass
from verify_prefix_pruning_sphere_rate import enriched_library
from verify_reusable_lune_channels import stock_counts
from verify_slit_word_census_rate import read_rows


GRID = 10**20
Y_PROBE = Fraction(93, 1000)
EXTRA = Fraction(1535, 10000)


def down(value):
    return Fraction((value.numerator * GRID) // value.denominator, GRID)


def evaluate(poly, x):
    value = Fraction()
    for i in range(max(poly), 0, -1):
        value = down((value + poly.get(i, 0)) * x)
    return value


def inventory():
    census = {(int(r["n"]), r["scope"]): r for r in read_rows("sphere_census_counts.csv", ",")}
    small = stock_counts(census, 15)
    cap = {n: (int(r["spheres_rooted"]) if n <= 7 else 24 * n * int(r["spheres_unoriented"]))
           for (n, scope), r in census.items() if scope == "one"}
    primitive = census_stock()
    for n in range(8, 16):
        collar_upper = 6 * n * sum(cap[i] * cap[n - 4 - i] for i in range(1, n - 4))
        primitive[n] = max(0, small[n] - collar_upper)
    return primitive, cap


def certify():
    prim, cap = inventory()
    counts, profiles, coarse = enriched_library(125)
    y = Y_PROBE
    b_test = Fraction(212937, 10000)
    h0 = sum(a * y**i for i, a in prim.items())
    assert 36 * y**4 * b_test < 1
    assert b_test - 18 * y**4 * b_test**2 > h0 + EXTRA
    s = 1 + 6 * y**4 * b_test
    assert evaluate(counts, y / s**2) > b_test * s

    def h_lower(t):
        result = evaluate(prim, t)
        if t < y:
            return result
        ratio = t / y
        # h_i <= cap_i; all primitive flag counts through seven are exact.
        extra = max(EXTRA * ratio**j - sum(
            (cap[i] - prim[i]) * y**i * (ratio**j - ratio**i) for i in range(8, j)
        ) for j in range(8, 12))
        return down(result + extra)

    check_rate(h_lower, profiles, coarse, Fraction(1046751, 100000), Fraction(1067401, 100000))


def check_rate(h_lower, profiles, coarse, q_one, q, *, join_weights=None):
    """Contradict convergence using a proved pointwise lower bound on H."""
    if join_weights is None:
        join_weights = {(4, 2): Fraction(1, 4)}

    def join_terms(t, b):
        # For each template the count and the opening correction depend on its arity.
        registration = 1
        corrections = quadratic = 0
        for (size, arity), weight in join_weights.items():
            term = weight * t**size
            registration += 12 * arity * term * b**(arity - 1)
            opening = 12 * (2 * size - arity) * term
            corrections += opening * b**arity
            if arity == 2:
                quadratic += opening
        return registration, corrections, quadratic

    t = b = Fraction()
    for step in range(1, 4001):
        h = h_lower(t)
        s, corrections, quadratic = join_terms(t, b)
        if 4 * quadratic * h > 1:
            print(f"One-vertex inverse radius >= {q_one} after {step-1} steps")
            break
        t, b = down(s**2 / q_one), down(h + corrections)
    else:
        raise ArithmeticError("one-vertex lower iteration failed to escape")

    z = 1 / q

    @lru_cache(maxsize=None)
    def native(u):
        weights, slopes, _ = decoration_weights(z, u, False)
        I, J, e, d0, d1, d2, _, _ = weights
        i, j, _, a, b, c, _, _ = slopes
        x = down(z * I**2 * d0)
        y_face = down(6 * z**6 * I**2 * J**10 * d1**4 * d2**2)
        bare = z**2 * e**4 + z**5 * e**10
        rest = down(bare + profile_mass(z, u, profiles, False, coarse))
        return x, y_face, a + 2 * i, 2 * i + 10 * j + 4 * b + 2 * c, rest

    u = w = t = b = Fraction()
    for step in range(1, 4001):
        h = h_lower(t)
        s, corrections, quadratic = join_terms(t, b)
        obstruction = 4 * quadratic * h
        if obstruction > 1:
            print(f"Unrestricted rate >= {q} after {step-1} steps")
            print(f"Quadratic discriminant test > {float(obstruction):.9f}, t >= {float(t):.10f}")
            return
        assert w < 1
        # Each nonnegative decoration series and its derivative is increasing.
        # A coarser lower grid here lets repeats reuse the same profile evaluation.
        u_grid = Fraction((u.numerator * 10**5) // u.denominator, 10**5)
        x, y_face, alpha, beta, rest = native(u_grid)
        flags = down(b * s)
        bank = down(flags / (1 - w))
        u, w, t, b = (
            down(alpha * flags + beta * y_face * bank**2 + rest),
            down(y_face * bank),
            down(x * s**2 / (1 - w)**2),
            down(h + corrections),
        )
    raise ArithmeticError("the lower iteration failed to escape")


if __name__ == "__main__":
    certify()
