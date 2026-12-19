"""Verify the orbit projection of a fixed-degree interval substitution."""

from itertools import permutations
from random import Random

from verify_cubic_path_cut_certificates import apply_binary, site_image
from verify_paired_path_differences import iv, mul, path
from verify_two_interval_substitutions import parity, station


def pair_set(vector, s):
    return {2 * j + side for j in range(s) if (vector >> j) & 1 for side in (0, 1)}


def merge_matching(components, matching):
    for i, j in enumerate(matching):
        a, b = components[i], components[j]
        if a != b:
            components[:] = [a if v == b else v for v in components]


def verify(y, subsets, max_degree):
    s = len(y) // 2
    x, _ = path(s)
    yi = iv(y)
    edges = [(yi[2 * j], yi[2 * j + 1]) for j in range(s)]
    intervals = [sorted(map(station, edge)) for edge in edges]
    rows = [sum(1 << j for j in range(a, b)) for a, b in intervals]
    named_orbits = list(range(len(y)))
    match = x
    orbit_by_degree = [[], named_orbits[:]]
    for _ in range(2, max_degree + 1):
        match = mul(y, mul(match, yi))
        merge_matching(named_orbits, match)
        orbit_by_degree.append(named_orbits[:])

    tests = 0
    for inp in subsets:
        endpoints = site_image(pair_set(inp, s), yi)
        ys = [endpoints]
        powers = [inp]
        for _ in range(max_degree):
            ys.append(site_image(ys[-1], y))
            powers.append(apply_binary(rows, powers[-1]))
        raw = pair_set(powers[1], s)
        for d in range(1, max_degree + 1):
            names = orbit_by_degree[d]
            # The monomials generate all coefficient choices by linearity.
            for j in range(d + 1):
                expected = pair_set(powers[j], s)
                for _ in range(d - 1):
                    expected = site_image(expected, y)
                visits = raw if j == d else ys[d - j]
                assert parity(names[i] for i in expected) == parity(
                    names[i] for i in visits
                )
                tests += 1
    return tests


def main():
    tests = sum(verify(y, range(4), 8) for y in permutations(range(5)))
    rng = Random(284)
    for s in (4, 8, 17, 32):
        for _ in range(12):
            y = list(range(2 * s + 1))
            rng.shuffle(y)
            subsets = [
                0,
                *[1 << j for j in range(s)],
                *[rng.randrange(1 << s) for _ in range(8)],
            ]
            tests += verify(tuple(y), subsets, 8)
    print(f"Verified {tests} orbit projections through degree eight.")


if __name__ == "__main__":
    main()
