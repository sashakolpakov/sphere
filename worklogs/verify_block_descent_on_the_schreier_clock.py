"""Check the two fixed-origin stocks, CRT reconstruction and Betti descent."""

from math import gcd, lcm
from random import Random

from verify_two_rail_involution_path import after, inverse, product
from verify_universal_involutive_comparison import first_betti_mod_two


def extend(row, factor, rng):
    base = len(row)
    fibres = [rng.sample(range(factor), factor) for _ in row]
    return tuple(row[i % base] + base * fibres[i % base][i // base] for i in range(base * factor))


def project(row, modulus):
    induced = tuple(value % modulus for value in row[:modulus])
    assert all(value % modulus == induced[i % modulus] for i, value in enumerate(row))
    return induced


def simultaneous(left, right):
    a, b = len(left), len(right)
    size = lcm(a, b)
    names = {(i % a, i % b): i for i in range(size)}
    return tuple(names[left[i % a], right[i % b]] for i in range(size))


def rails(a, b):
    size = len(a)
    ab = product(b, a)
    states = [state for i in range(size) for state in ((0, i), (1, a[i]), (2, ab[i]))]
    labels = {state: i for i, state in enumerate(states)}
    return tuple(labels[(layer - 1) % 3, j] for layer, j in states)


def indices(p):
    size = len(p) // 3
    a = tuple(p[3*i+1] // 3 for i in range(size))
    b_in_first_coordinates = tuple(p[3*i+2] // 3 for i in range(size))
    return a, after(a, b_in_first_coordinates, inverse(a))


def betti(a, b):
    ident = tuple(range(len(a)))
    clock = ident[1:] + ident[:1]
    return first_betti_mod_two([ident, a, b, after(clock, inverse(a), inverse(b))])


def main():
    rng = Random(951147)
    total = 0
    for a, b in ((2, 3), (4, 6), (10, 15), (9, 12), (12, 20)):
        g = gcd(a, b)
        size = lcm(a, b)
        assert 6 * (a + b) <= 5 * size
        for _ in range(12):
            reconstructed = []
            for _ in range(2):
                base = rng.sample(range(g), g)
                left, right = (extend(base, n // g, rng) for n in (a, b))
                combined = simultaneous(left, right)
                assert project(combined, a) == left and project(combined, b) == right
                reconstructed.append(combined)
            p = rails(*reconstructed)
            assert indices(p) == tuple(reconstructed)
            child_betti = betti(*reconstructed)
            for modulus in (g, a, b):
                parent = tuple(project(row, modulus) for row in reconstructed)
                assert project(p, 3 * modulus) == rails(*parent)
                assert betti(*parent) <= child_betti
            total += 1
    print(f"Checked named CRT reconstruction, rail projections and binary Betti descent on {total} compatible pairs.")


if __name__ == "__main__":
    main()
