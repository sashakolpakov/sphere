"""Check the phase-eleven return words and the rank test when the local groups vanish."""

from itertools import combinations, permutations, product
from random import Random

from regina import engine as regina
from verify_comb_voltage_presentation import (
    cyclic_class,
    inverse_word,
    multiply,
    two_jumps,
    verify,
)
from verify_full_wreath_native_doubling import inverse
from verify_reversing_cycle_registrations import group_from_words
from verify_separate_shore_cactus_bound import orbit_partition
from verify_six_sheet_three_page_returns import cycles, path
from verify_two_block_cubic_six_words import filled_group


def phase_certificate():
    # A=p^-1 n, B=q^-1 n, C=n B n. Changing B to C is invertible.
    n, a, c = (0,), (-1, 0), (0, -2)
    edges = [n, multiply(a, n, inverse_word(a)), multiply(c, n, inverse_word(c))]
    words = [n, a, c, *(multiply(u, v) for u, v in combinations(edges, 2))]
    assert verify(two_jumps(11, ((0, 1), (2, 3)))) == {cyclic_class(w) for w in words}


def check(a, c, n):
    if len(orbit_partition(a, c, n)[0]) != 1:
        return None
    involutions = (n, path(a, n, inverse(a)), path(c, n, inverse(c)))
    local = orbit_partition(*involutions)[0]
    all_units = True
    local_abelian = regina.AbelianGroup()
    for component in local:
        position = {site: i for i, site in enumerate(component)}
        perms = {
            ch: tuple(position[p[i]] for i in component)
            for ch, p in zip("ijk", involutions)
        }
        group = filled_group(perms, ("i", "j", "k", "ij", "ik", "jk"))
        group.simplify()
        all_units &= group.countGenerators() == 0
        local_abelian.addGroup(group.abelianisation())

    # These are the literal native returns, before contracting the three-colour components.
    triples = ("n", "anA", "cnC")
    words = ["n", "a", "c", *(u + v for u, v in combinations(triples, 2))]
    native = filled_group({"a": a, "c": c, "n": n}, words)
    pair_group = list(cycles(n))
    names = {i: j + 1 for j, orbit in enumerate(pair_group) for i in orbit}
    count = len(pair_group)
    rows = [
        [names[i] + offset for i in cycle]
        for rotation, offset in ((a, 0), (c, count))
        for cycle in cycles(rotation)
    ]
    split = group_from_words(2 * count, rows)
    ab, target = native.abelianisation(), split.abelianisation()
    ab.addRank(len(local) - 1)
    if all_units:
        assert ab == target
    if any(
        all(n[i] != i for i in orbit)
        for p in (a, c)
        for orbit in orbit_partition(n, p)[0]
    ):
        return "split" if all_units else None
    rank = 2 * count - len(list(cycles(a))) - len(list(cycles(c))) - len(local) + 1
    assert rank >= 0
    local_abelian.addRank(rank + len(local) - 1)
    assert ab == local_abelian
    if not all_units:
        return "local groups retained"
    native.simplify()
    assert native.countRelations() == 0 and native.countGenerators() == rank
    return "sphere" if rank == 0 else "positive free rank"


def random_inputs(sites, rng):
    size = len(sites)
    for _ in range(100):
        ordered = rng.sample(sites, size)
        n = list(sites)
        for j in range(0, 2 * rng.randrange(size // 2 + 1), 2):
            i, k = ordered[j : j + 2]
            n[i], n[k] = k, i
        yield tuple(rng.sample(sites, size)), tuple(rng.sample(sites, size)), tuple(n)


def main():
    from collections import Counter

    phase_certificate()
    results = Counter()
    rng = Random(13579)
    for size in range(1, 9):
        sites = tuple(range(size))
        if size <= 4:
            perms = list(permutations(sites))
            inputs = product(perms, perms, (n for n in perms if n == inverse(n)))
        else:
            inputs = random_inputs(sites, rng)
        results.update(result for a, c, n in inputs if (result := check(a, c, n)))
    print(dict(results))


if __name__ == "__main__":
    main()
