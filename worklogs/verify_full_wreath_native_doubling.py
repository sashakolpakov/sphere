"""Test the two-phase native table using Regina and exact permutation-group orders."""

from itertools import combinations, permutations, product
from math import factorial

from regina import engine as regina
from sympy.combinatorics import Permutation, PermutationGroup
from verify_prime_block_symmetric_monodromy import insert_melon, two_colour_return
from verify_triangle_cactus_transfer import flag_rotations


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def compose(p, q):
    return tuple(p[i] for i in q)


def cycles(p):
    unseen = set(range(len(p)))
    while unseen:
        start = current = min(unseen)
        cycle = []
        while current in unseen:
            unseen.remove(current)
            cycle.append(current)
            current = p[current]
        assert current == start
        yield cycle


def two_phases(a, u, v):
    n = len(a)
    identity = tuple(range(n))

    def switch(p):
        return tuple(n + x for x in p) + identity

    return tuple(range(2 * n)), switch(a), identity + tuple(n + x for x in u), switch(v)


def marginal_profiles(matchings):
    """Black orbit and Euler characteristic of every three-colour component."""
    n = len(matchings[0])
    for colours in combinations(range(4), 3):
        returns = [
            compose(inverse(matchings[i]), matchings[j])
            for i, j in combinations(colours, 2)
        ]
        faces = [cycle for perm in returns for cycle in cycles(perm)]
        unseen = set(range(n))
        profile = []
        while unseen:
            reached = {min(unseen)}
            stack = list(reached)
            while stack:
                x = stack.pop()
                for perm in returns:
                    y = perm[x]
                    if y not in reached:
                        reached.add(y)
                        stack.append(y)
            unseen -= reached
            euler = sum(c[0] in reached for c in faces) - len(reached)
            profile.append((tuple(sorted(reached)), euler))
        yield profile


def triangulation(matchings):
    n = len(matchings[0])
    result = regina.Triangulation3()
    tetra = result.newTetrahedra(2 * n)
    for colour, matching in enumerate(matchings):
        for i, j in enumerate(matching):
            tetra[i].join(colour, tetra[n + j], regina.Perm4())
    return result


def is_odd(p):
    return (len(p) - sum(1 for _ in cycles(p))) % 2 == 1


def group_order(generators):
    return int(PermutationGroup([Permutation(list(g)) for g in generators]).order())


def check(table, reported_sphere=None):
    identity, t, r, b = table
    n = len(t)
    assert identity == tuple(range(n))
    double = two_phases(t, r, b)
    _, a, u, v = double
    c = compose(inverse(a), v)
    old_v = compose(inverse(t), b)
    assert c == old_v + tuple(n + i for i in identity)
    for old, new in zip(marginal_profiles(table), marginal_profiles(double)):
        expected = sorted((tuple(sorted((*orbit, *(n + i for i in orbit)))), euler)
                          for orbit, euler in old)
        assert sorted(new) == expected
    before, after = triangulation(table), triangulation(double)
    assert after.size() == 2 * before.size()
    assert (before.isValid(), before.isIdeal()) == (after.isValid(), after.isIdeal())
    before.simplify()
    after.simplify()
    assert before.homology() == after.homology()
    sphere = before.isSphere()
    assert sphere == after.isSphere()
    if reported_sphere is not None:
        assert sphere == reported_sphere
    full = False
    if (is_odd(r) or is_odd(old_v)) and group_order([t, r, old_v]) == factorial(n):
        assert group_order([a, u, v]) == 2 * factorial(n) ** 2
        full = True
    return sphere, full


def prime_seed(tri):
    """The prime-block melon insertion at p=19 on a one-tetrahedron input."""
    rows, opposite = flag_rotations(tri)
    black = sorted(v for v, row in rows.items() if row[1] % 4 == 1)
    white = {v: i for i, v in enumerate(sorted(set(rows) - set(black)))}
    matchings = [[white[opposite[4 * v + c] // 4] for v in black] for c in range(4)]
    assert len(black) == 12
    for colour, count in ((0, 1), (1, 2), (3, 4)):
        for _ in range(count):
            insert_melon(matchings, colour, 0)
    return tuple(tuple(two_colour_return(matchings, c, 2)) for c in (2, 3, 0, 1))


def main():
    for n in (2, 3):
        sphere_count = wreath_count = count = 0
        identity = tuple(range(n))
        for triple in product(permutations(identity), repeat=3):
            sphere, full = check((identity, *triple))
            sphere_count += sphere
            wreath_count += full
            count += 1
        print(f"degree {n}: {count} tables, {sphere_count} spheres, {wreath_count} full wreath checks")
    for name, tri in (("sphere", regina.Example3.threeSphere()), ("L(5,2)", regina.Example3.lens(5, 2))):
        table = prime_seed(tri)
        identity, t, r, tv = table
        old_v = compose(inverse(t), tv)
        assert is_odd(r) and not is_odd(old_v)
        assert check(table, name == "sphere")[1]
        second = identity, old_v, inverse(t), compose(inverse(t), r)
        assert check(second, name == "sphere")[1]
        _, a, u, v = two_phases(*second[1:])
        d = compose(inverse(u), v)
        n = len(identity)
        assert d == tuple(n + x for x in r) + identity
        assert sorted(map(len, cycles(d))) == sorted(2 * len(c) for c in cycles(r))
        odd_return = compose(inverse(a), d)
        assert odd_return == compose(inverse(old_v), r) + tuple(n + x for x in identity)
        assert is_odd(odd_return[:n])
        print(f"degree {n} {name}: both palettes give order {2 * factorial(n) ** 2}, "
              f"residual periods {sorted(set(map(len, cycles(d))))}")


if __name__ == "__main__":
    main()
