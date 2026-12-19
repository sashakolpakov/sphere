"""Recover both systems from the same based tuple, using path products."""

from itertools import permutations
from itertools import product as tuples

from verify_cubic_trivalent_five_point import inv_word, red
from verify_mixed_cubic_substitution import diagram
from verify_three_phase_planar_interpolations import cycles, inverse, orbits, product


def integrate(r, match, labels):
    potential = {0: []}
    todo = [0]
    while todo:
        i = todo.pop()
        for j, val in [(r[i], potential[i]), (match[i], red(potential[i], labels[i]))]:
            if j in potential:
                assert potential[j] == val
            else:
                potential[j] = val
                todo.append(j)
    return [potential[i] for i in range(len(r))]


def examine(words, orders):
    w, j, jp, active, _, components, euler = diagram(words, orders)
    g = len(words)
    assert components == 1 and euler == 2
    r = product(inverse(w), jp)
    t = product(j, w)
    assert product(jp, inverse(r)) == w
    assert product(t, r) == product(j, jp)
    assert len(cycles(r)) == g + 2 and len(cycles(product(t, r))) == 2 * g
    assert len(orbits([t, r])) == 1
    n = len(r)
    index = {i: k for k, orbit in enumerate(cycles(r)) for i in orbit}
    q = [[index[i]] if index[i] else [] for i in range(n)]
    s = [red(inv_word(q[i]), q[w[i]]) for i in range(n)]
    x = [red(q[i], inv_word(q[t[i]])) for i in range(n)]
    assert integrate(inverse(r), jp, s) == q
    assert integrate(r, t, x) == [inv_word(y) for y in q]
    for i in range(n):
        assert (s[j[i]] == inv_word(s[i])) == (x[w[i]] == x[i])
    for p, values in [(w, s), (product(t, r), x)]:
        for orbit in cycles(p):
            assert not red(*(values[i] for i in orbit))

    # Assign arbitrary noncommutative values on R-cycles and check the
    # two actual equations coincide even away from their identity fibre.
    group = list(permutations(range(3)))
    count = 0
    for values in tuples(group, repeat=g + 1):
        names = [group[0], *values]
        q = [names[index[i]] for i in range(n)]
        s = [product(inverse(q[i]), q[w[i]]) for i in range(n)]
        x = [product(q[i], inverse(q[t[i]])) for i in range(n)]
        assert all((s[j[i]] == inverse(s[i])) == (x[w[i]] == x[i]) for i in range(n))
        if all(x[w[i]] == x[i] for i in range(n)):
            count += 1
            for orbit in active:
                assert product(*(x[i] for i in orbit)) == group[0]
            assert all(
                product(*(s[i] for i in orbit)) == group[0] for orbit in cycles(w)
            )
    actual = 0
    for generators in tuples(group, repeat=g):
        vals = {i: z for i, z in enumerate(generators, 1)}
        vals.update({-i: inverse(z) for i, z in list(vals.items())})
        actual += all(product(*(vals[i] for i in row)) == group[0] for row in words)
    assert actual == count
    return count


if __name__ == "__main__":
    assert examine([[1, 1, 1]], [(0, 1, 2)]) == 3
    assert examine([[1], [-2, 1, 2, 1, 2]], [(0, 2, 4), (1, 3, 5)]) == 1
    assert examine([[-1], [-2, 1, 2, 1, 2]], [(0, 2, 4), (1, 3, 5)]) == 1
    print(
        "Verified both inverse integrations over free words and both assignments over S3."
    )
