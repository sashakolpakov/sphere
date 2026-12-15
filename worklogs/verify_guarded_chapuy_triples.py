"""Verify guarded crossing spheres and the free handlebody charts for remote third partners."""

from itertools import permutations

from regina import engine as regina
from verify_tree_shore_positive_cycles import compose, cycles, inverse, native_table


def guarded_permutations(triples, gap_switches, active_switches):
    n = sum(map(len, triples))
    p = 4*n+2
    red = tuple(i ^ 1 for i in range(p))
    blue = tuple(i if i in (0, p-1) else 1 + ((i-1) ^ 1) for i in range(p))
    a = list(range(p))
    sigma = list(range(n))
    for part in triples:
        for i, j in zip(part, part[1:] + part[:1]):
            a[4*i+3] = 4*j+3
            a[4*j+2] = 4*i+2
            sigma[i] = j
    selected = {2*i+1 for i in active_switches} | {2*i+2 for i in gap_switches}
    j = tuple(i ^ (i//2 in selected) for i in range(p))
    b = compose(blue, compose(inverse(a), j))
    assert len(cycles(compose(red, compose(a, compose(blue, inverse(a)))))) == 1
    return tuple(sigma), red, blue, tuple(a), j, b


def guarded_rows(triples, gap_switches, active_switches):
    sigma, red, blue, a, _, b = guarded_permutations(triples, gap_switches, active_switches)
    p = len(red)
    new = tuple(range(p, 2*p))
    return sigma, native_table(red + new, new + blue, a + tuple(p+x for x in b))


def reduced_group(sigma, gaps, active):
    n = len(sigma)
    sinv = inverse(sigma)
    a = tuple(2*(sigma if i % 2 else sinv)[i//2] + i % 2 for i in range(2*n))
    s = list(range(2*n))
    for i in gaps:
        s[2*i+1], s[2*i+2] = 2*i+2, 2*i+1
    l = tuple(i ^ (i//2 in active) for i in range(2*n))
    group = regina.GroupPresentation(n)
    for signed, rotation in ((False, sigma), (True, compose(a, compose(s, l)))):
        for part in cycles(rotation):
            word = regina.GroupExpression()
            for i in part:
                if not signed:
                    word.addTermLast(i, 1)
                else:
                    word.addTermLast(i//2 if i % 2 else sigma[i//2], 1 if i % 2 else -1)
            group.addRelation(word)
    group.simplify()
    return group


if __name__ == "__main__":
    crossings = (((0, 1, 3), (2, 4, 5), {0, 4}),
                 ((0, 4, 2), (1, 5, 3), {0, 3}),
                 ((0, 3, 4), (1, 2, 5), {1, 3}))
    for first, second, toggles in crossings:
        gaps = set(range(5))
        sigma, table = guarded_rows((first, second), gaps, toggles)
        assert reduced_group(sigma, gaps, toggles).countGenerators() == 0
        assert table.isSphere()
    print("checked three crossing sphere repairs")

    for g in (1, 2, 3, 4):
        for pi in permutations(range(g)):
            triples = tuple((2*i, 2*i+1, 2*g+pi[i]) for i in range(g))
            selected = set(range(0, 2*g, 2))
            sigma, table = guarded_rows(triples, selected, selected)
            group = reduced_group(sigma, selected, selected)
            assert group.countGenerators() == g and group.countRelations() == 0
            assert table.isValid() and table.homology().rank() == g
            ideal = [u for u in table.vertices() if u.isIdeal()]
            assert len(ideal) == 1 and ideal[0].linkEulerChar() == 2-2*g
        print("all remote third partners", g, "free rank", g, flush=True)
