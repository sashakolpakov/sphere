"""Check the folded quotient and its Euler equality for partial matching returns."""

from collections import defaultdict

from verify_complementary_matching_forests import number, orbit_labels
from verify_open_alternating_face_forests import involutions
from verify_positive_tree_branch_extension import cycles, cyclic_word, inverse
from verify_seven_block_lifts import cancel, invword, mul
from verify_two_clock_cycle_flows import rank_mod


def native_rank(clock, unknown, matching):
    n = len(clock)
    back = inverse(unknown)
    rows = []
    for i in range(n):
        j = matching[i]
        row = [0] * n
        for site, sign in (
            (i, 1),
            (back[i], 1),
            (clock[back[i]], -1),
            (clock[back[j]], 1),
            (back[j], -1),
        ):
            row[site] += sign
        rows.append(row)
    return rank_mod(rows, 1009)


def check_fold(clock, p, h, matching, unknown):
    n = len(clock)
    b = mul(p, h, p)
    c = mul(inverse(h), matching, h, p)
    ci = inverse(c)
    u = mul(ci, h, c)
    q = mul(c, c, c)
    qi = inverse(q)
    j = mul(p, c)
    t = mul(u, j, inverse(u))
    assert mul(j, u, j) == b and mul(j, c, j) == ci
    assert mul(ci, matching, c) == t and mul(b, u, inverse(b), inverse(u)) == q

    potentials = [v + 1 for v in orbit_labels(u, q)]
    y = [cancel((potentials[i], -potentials[t[i]])) for i in range(n)]
    z = [cancel((potentials[i], -potentials[j[i]])) for i in range(n)]
    for i in range(n):
        v = b[i]
        vi, vii = ci[v], ci[ci[v]]
        assert y[t[i]] == invword(y[i])
        native = invword(y[i]) + y[u[i]] + y[u[vi]] + y[u[vii]] + y[qi[v]]
        assert cyclic_word(native) == cyclic_word(z[v] + z[vi] + z[vii])

    fixed = sum(i == v for i, v in enumerate(p))
    cube_cycles = cycles(q)
    assert sum(j[v[0]] in v for v in cube_cycles) == fixed
    genus_twice = 2 * len(set(potentials)) - len(cube_cycles) - 2 + fixed
    assert genus_twice >= 0 and genus_twice % 2 == 0
    folded = number(u, q, j)
    mixed = [v for v in cycles(c) if len(v) % 3 == 0]
    preserved = sum(j[v[0]] in v for v in mixed)
    exchanged = len(mixed) - preserved
    assert exchanged % 2 == 0
    tree_size = 1 + preserved + exchanged
    assert folded <= tree_size
    full_rank = native_rank(clock, unknown, matching) == n
    if full_rank:
        assert genus_twice == 0 and folded == tree_size
    return full_rank


def main():
    checked = full = 0
    for n in range(2, 9):
        clock = tuple(range(1, n)) + (0,)
        by_cycle_count = defaultdict(list)
        for matching in involutions(n):
            by_cycle_count[len(cycles(matching))].append(tuple(matching))
        for count, matchings in by_cycle_count.items():
            for p in matchings:
                h = mul(clock, p)
                if len(cycles(h)) + count != n + 1:
                    continue
                for matching in matchings:
                    unknown = mul(inverse(h), matching)
                    clock_image = mul(unknown, clock, inverse(unknown))
                    if mul(clock_image, matching, inverse(clock_image)) == p:
                        full += check_fold(clock, p, h, matching, unknown)
                        checked += 1
    assert (checked, full) == (1243, 1028)
    print(
        f"Verified {checked} numerical solutions, including {full} of full rank modulo 1009."
    )


if __name__ == "__main__":
    main()
