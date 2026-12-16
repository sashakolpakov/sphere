"""Compare the nonlinear tower's six lifted words with its exact three-page criterion."""

from itertools import permutations, product
from math import comb

from regina import engine as regina
from verify_complementary_matching_forests import inverse, number


def path(*perms):
    result = tuple(range(len(perms[0])))
    for perm in perms:
        result = tuple(perm[i] for i in result)
    return result


def cycles(perm):
    unseen = set(range(len(perm)))
    while unseen:
        start = i = min(unseen)
        row = []
        while i in unseen:
            unseen.remove(i)
            row.append(i)
            i = perm[i]
        assert i == start
        yield row


def page_test(lam, z, b, a):
    e = len(lam)
    q = number(lam)
    boundary = []
    for u in (z, inverse(b), inverse(a)):
        components = number(lam, u)
        if number(u) + number(path(inverse(u), lam)) + q != e + 2*components:
            return False
        boundary.append(components)
    return sum(boundary) == 2*q + 1


def lift(lam, z, b, a):
    e = len(lam)
    unit = tuple(range(e))
    y_big = path(z, b)
    h = path(inverse(b), inverse(z), lam, b)
    x_big = path(z, a)
    a_rows = (path(inverse(y_big), x_big, y_big), h, y_big)
    b_rows = (unit, unit, path(a, y_big))
    x, y = [], []
    for i in range(3):
        for side in range(2):
            next_i = (i + (1 if side == 0 else -1)) % 3
            perm = (a_rows if side == 0 else b_rows)[i]
            for j in range(e):
                x.append((2*i + 1-side)*e+j)
                y.append((2*next_i + side)*e+perm[j])
    return x, y


def tower_group(x, y):
    d = len(x)
    pair_id = {s: i for i, row in enumerate(cycles(x)) for s in row}
    # Contract one edge in each x-pair, then select a tree on the resulting pair sites.
    parent = list(range(d//2))

    def root(i):
        while i != parent[i]:
            i = parent[i]
        return i

    names = []
    rank = 0
    for i, j in enumerate(y):
        src, dst = root(pair_id[i]), root(pair_id[j])
        if src != dst:
            parent[src] = dst
            names.append(0)
        else:
            rank += 1
            names.append(rank)
    assert rank == d//2+1
    w = path(x, y, y, x, inverse(y))
    group = regina.GroupPresentation(rank)
    for cycle in cycles(w):
        rel = regina.GroupExpression()
        for i in cycle:
            for dart, sign in ((x[i], 1), (y[x[i]], 1), (w[i], -1)):
                if names[dart]:
                    rel.addTermLast(names[dart]-1, sign)
        group.addRelation(rel)
    return group


def main():
    for e in range(1, 4):
        perms = list(permutations(range(e)))
        full = tuple((i+1) % e for i in range(e))
        transitive = hits = full_hits = 0
        for lam, z, b, a in product(perms, repeat=4):
            if number(lam, z, b, a) != 1:
                continue
            transitive += 1
            good = page_test(lam, z, b, a)
            x, y = lift(lam, z, b, a)
            group = tower_group(x, y)
            assert group.abelianisation().isTrivial() == good
            if good:
                hits += 1
                group.simplify()
                assert group.countGenerators() == 0
                full_hits += int(lam == full)
        assert full_hits == (comb(2*e,e)//(e+1))**3
        print(e, transitive, hits, full_hits)


if __name__ == '__main__':
    main()
