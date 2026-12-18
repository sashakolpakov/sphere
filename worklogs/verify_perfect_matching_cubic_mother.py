"""Verify the matching completion and nine-block stabilizer formulas."""

from itertools import permutations
from math import factorial, prod
from random import Random

from verify_two_block_cubic_six_words import filled_group
from verify_two_cyclic_return_splittings import after, components, inverse, regina


def commutator(u, v):
    return after(u, after(inverse(v), after(inverse(u), v)))


def matching_size(u, v):
    # Greedy removal of leaves, also valid in the forests that remain.
    stars = [set(c) for p in (u, v) for c in components(p)]
    count = 0
    while any(stars):
        edge = next(iter(next(c for c in stars if len(c) == 1)))
        deleted = set.union(*(c for c in stars if edge in c))
        for c in stars:
            c.difference_update(deleted)
        count += 1
    return count


def check_tree(u, v):
    n = len(u)
    assert len(components(u)) + len(components(v)) == n + 1
    assert len(components(u, v)) == 1
    assert len(components(after(u, v))) == 1
    assert len(components(commutator(u, v))) == n + 2 - 2 * matching_size(u, v)


def add_leaf(u, v, site):
    n = len(u)
    u, v = list(u), list(v)
    u.append(u[site])
    u[site] = n
    v.append(n)
    return u, v


def complete(u, v):
    left, right = components(u), components(v)
    for c in left:
        u, v = add_leaf(u, v, min(c))
    for c in right:
        v, u = add_leaf(v, u, min(c))
    check_tree(u, v)
    assert len(components(commutator(u, v))) == 1
    return u, v


def positive(u, v, t):
    group = regina.GroupPresentation(len(t))
    for p in (t, after(u, t), after(v, t), after(u, after(v, t))):
        for c in components(p):
            word = regina.GroupExpression()
            i = min(c)
            for _ in c:
                word.addTermLast(i, 1)
                i = p[i]
            assert i == min(c)
            group.addRelation(word)
    return group


def nine_blocks(u, v, t):
    n = len(t)
    unit = list(range(n))
    f = [[unit] * 3, [unit, commutator(u, v), v], [unit, u, inverse(t)]]
    p, q = [], []
    for i in range(3):
        for j in range(3):
            transport = after(inverse(f[(i + 1) % 3][j]), f[i][j])
            for h in range(n):
                p.append(n * (3 * i + (j + 1) % 3) + h)
                q.append(n * (3 * ((i + 1) % 3) + j) + transport[h])
    assert len(components(p, q)) == 1
    assert all(len(c) == 3 for perm in (p, q) for c in components(perm))
    return filled_group({"p": p, "q": q}, ("p", "q", "QPqp"))


def compare(first, second):
    assert first.abelianisation() == second.abelianisation()
    first.simplify()
    second.simplify()
    assert (first.countGenerators() == 0) == (second.countGenerators() == 0)


def candidate_count(u, v):
    r, s = len(components(u)), len(components(v))
    return (
        factorial(r)
        * factorial(s)
        * factorial(r - 1)
        * factorial(s - 1)
        * prod(len(c) * (len(c) + 1) for p in (u, v) for c in components(p))
    )


def white(u, v, t):
    other = after(t, after(u, inverse(t)))
    return len(components(other, v)) == 1 and len(components(commutator(other, v))) == 1


def check(u, v, rng):
    check_tree(u, v)
    n = len(u)
    a, b = complete(u, v)
    if n <= 3:
        assert sum(
            white(a, b, t) for t in permutations(range(len(a)))
        ) == candidate_count(u, v)
    for _ in range(3):
        t = rng.sample(range(n), n)
        tt = t + list(range(n, len(a)))
        assert white(a, b, tt) == (
            len(components(after(t, after(u, inverse(t))), v)) == 1
        )
        compare(positive(u, v, t), positive(a, b, tt))
        compare(positive(a, b, tt), nine_blocks(a, b, tt))
        free = rng.sample(range(len(a)), len(a))
        compare(positive(a, b, free), nine_blocks(a, b, free))


if __name__ == "__main__":
    rand = Random(4901)
    u, v = [0], [0]
    for n in range(1, 11):
        check(u, v, rand)
        if rand.randrange(2):
            u, v = add_leaf(u, v, rand.randrange(n))
        else:
            v, u = add_leaf(v, u, rand.randrange(n))
    check([1, 0, 2], [0, 2, 1], rand)
    print(
        "Verified the matching identity, two-tree slot counts and literal cubic returns."
    )
