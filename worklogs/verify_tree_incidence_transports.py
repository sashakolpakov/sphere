"""Check the local Catalan criterion against Regina on rooted plane trees."""

from collections import Counter
from functools import cache
from itertools import permutations, product
from math import comb, factorial, prod

from verify_triangular_partition_sphere_transfer import sphere_table


def catalan(d):
    return comb(2 * d, d) // (d + 1)


def plane_trees(n):
    """Balanced parenthesis strings encode rooted plane trees with n edges."""
    def visit(prefix, opens, closes):
        if closes == n:
            yield prefix
        if opens < n:
            yield from visit(prefix + "(", opens + 1, closes)
        if closes < opens:
            yield from visit(prefix + ")", opens, closes + 1)

    yield from visit("", 0, 0)


def stars(tree):
    vertices = [[]]
    depths = [0]
    stack = [0]
    for step in tree:
        if step == ")":
            stack.pop()
            continue
        child = len(vertices)
        edge = child - 1
        vertices[stack[-1]].append(edge)
        depths.append(len(stack))
        vertices.append([edge])
        stack.append(child)
    return tuple(zip(depths, vertices))


def compose(left, right):
    return tuple(left[i] for i in right)


def inverse(a):
    b = [0] * len(a)
    for i, j in enumerate(a):
        b[j] = i
    return tuple(b)


def cycles(a):
    seen = set()
    result = 0
    for x in range(len(a)):
        if x not in seen:
            result += 1
            while x not in seen:
                seen.add(x)
                x = a[x]
    return result


@cache
def local_choices(d):
    rotation = tuple(range(1, d)) + (0,)
    back = inverse(rotation)
    return [(a, cycles(a) + cycles(compose(back, a)) == d + 1)
            for a in permutations(range(d))]


def check_tree(tree):
    vertices = stars(tree)
    n = len(tree) // 2
    identity = tuple(range(n))
    r, v = list(identity), list(identity)
    for depth, edges in vertices:
        row = v if depth % 2 else r
        for idx, e in enumerate(edges):
            row[e] = edges[(idx + 1) % len(edges)]
    seen = set()
    count = 0
    for factors in product(*(local_choices(len(edges)) for _, edges in vertices)):
        red, blue_inverse = list(identity), list(identity)
        for (depth, edges), (a, _) in zip(vertices, factors):
            row = blue_inverse if depth % 2 else red
            for i, e in enumerate(edges):
                row[e] = edges[a[i]]
        t = compose(red, inverse(blue_inverse))
        assert t not in seen
        seen.add(t)
        tv = compose(t, v)
        # The helper fixes colour 3 to the identity. Exchange colours 2 and 3.
        tri = sphere_table((r, tv, t))
        expected = all(ok for _, ok in factors)
        assert tri.isSphere() == expected, (tree, factors)
        count += expected
    assert count == prod(catalan(len(edges)) for _, edges in vertices)
    # The second shore tree has these vertex counts already. It is connected
    # exactly when its face permutation is one full cycle.
    n_red = sum(depth % 2 == 0 for depth, _ in vertices)
    n_blue = n + 1 - n_red
    tree_count = 0
    for t in permutations(range(n)):
        white_v = compose(compose(t, v), inverse(t))
        tree_count += cycles(compose(r, inverse(white_v))) == 1
    assert tree_count == (factorial(n_red - 1) * factorial(n_blue - 1)
                          * prod(len(edges) for _, edges in vertices))
    return len(seen), count


if __name__ == "__main__":
    for n in range(1, 6):
        totals = Counter()
        for tree in plane_trees(n):
            candidate, successes = check_tree(tree)
            totals.update(trees=1, candidates=candidate, spheres=successes)
        assert totals["trees"] == catalan(n)
        print(n, dict(totals), flush=True)
