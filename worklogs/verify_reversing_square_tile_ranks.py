"""Compare the tile rotation and both cycle systems in the order-four action."""

from itertools import permutations, product
from random import Random

from verify_binary_four_return_rank import check, incidence, rank
from verify_complementary_matching_forests import number
from verify_positive_tree_branch_extension import cycles, inverse
from verify_seven_block_lifts import mul


def tile_action(p, q, signs):
    m = len(p)
    left = [[] for _ in p]
    right = [[] for _ in p]
    site_sign = []
    for i in range(m):
        for x in (0, 1):
            for y in (0, 1):
                site = 4 * i + 2 * x + y
                left[q[i] if x else i].append((x, site))
                right[p[i] if y else i].append((y, site))
                site_sign.append(signs[i] * (-1) ** (x + y))

    def star_cycles(stars, initial_sign):
        perm = [None] * (4 * m)
        for star in stars:
            # In either bank there is one corner of type 0 and one of type 1
            # (even when the corresponding rail edge is a loop).
            ordered = sorted(star, key=lambda s: (s[0], site_sign[s[1]] != initial_sign))
            sites = [s for _, s in ordered]
            for source, target in zip(sites, sites[1:] + sites[:1]):
                perm[source] = target
        return tuple(perm)

    return star_cycles(left, -1), star_cycles(right, +1)


def outer_faces(p, q, signs):
    permutation = [None] * (4 * len(p))
    pi, qi = inverse(p), inverse(q)
    for i in range(len(p)):
        contacts = ((qi[i], 2), (pi[i], 3), (q[i], 0), (p[i], 1))
        for corner, (j, opposite) in enumerate(contacts):
            permutation[4 * i + corner] = 4 * j + (opposite - signs[j]) % 4
    return len(cycles(permutation))


def test(p, q, signs):
    a, b = tile_action(p, q, signs)
    assert number(a, b) == 1
    c_p, c_q = len(cycles(p)), len(cycles(q))
    small_rank = rank(incidence(p, q))
    f = outer_faces(p, q, signs)
    assert len(cycles(mul(a, b))) == len(p) + f
    assert len(cycles(mul(a, inverse(b)))) == 2 * (c_p + c_q)
    _, h, gap = check(a, b)
    assert h == len(p) - c_p - c_q + small_rank
    assert gap == len(p) + 2 - f - 2 * small_rank


def main():
    total = 0
    for m in (1, 2, 3):
        options = list(permutations(range(m)))
        for p, q in product(options, repeat=2):
            if number(p, q) == 1:
                for signs in product((-1, 1), repeat=m):
                    test(p, q, signs)
                    total += 1
    rng = Random(91917)
    for m in range(4, 25):
        for _ in range(12):
            p = tuple(rng.sample(range(m), m))
            q = tuple(rng.sample(range(m), m))
            if number(p, q) == 1:
                test(p, q, tuple(rng.choice((-1, 1)) for _ in p))
                total += 1
    print(f"{total} connected signed tile constructions verified")


if __name__ == "__main__":
    main()
