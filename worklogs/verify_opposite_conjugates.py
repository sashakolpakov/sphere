"""Check opposite pairs, free-word integration and trees in the short square."""

from itertools import permutations, product
from random import Random

from verify_closing_shores import check, cycles, inv, mul, orbits, regina
from verify_cubic_involution_tree import defect
from verify_pure_square_trees import Forest


def names(p):
    return {i: k for k, row in enumerate(cycles(p)) for i in row}


def tree(edges, order):
    f = Forest()
    return {i for i in order if f.add(*edges[i])}


def reduce_word(word):
    stack = []
    for x in word:
        if not x:
            continue
        if stack and stack[-1] == -x:
            stack.pop()
        else:
            stack.append(x)
    return tuple(stack)


def inverse(w):
    return tuple(-i for i in reversed(w))


def test(p, r, full=False):
    q = len(p)
    I = list(range(q))
    assert len(orbits(p, r)) == 1
    A = mul(inv(p), r, p)
    C = mul(inv(r), p, r)
    a = mul(p, r, inv(p))
    b = mul(r, p, inv(r))
    F = mul(a, b)
    assert mul(b, a) == mul(r, p, C, A, inv(p), inv(r))
    v = mul(inv(p), r)
    assert mul(v, v, C) == mul(A, v)
    assert mul(v, C, inv(v)) == p
    assert all((r[C[i]], r[v[C[i]]]) == (p[r[i]], r[r[i]]) for i in I)
    nullity = defect(q, [(i, p[i], r[i]) for i in I])
    both = max(len(orbits(A, C)), len(orbits(a, b)))
    if not nullity:
        assert both == 1
    d = q + 1 - len(cycles(p)) - len(cycles(r))
    if both != 1 or len(cycles(F)) != d + 1:
        assert not full
        return False
    rng = Random(q)
    f = names(F)
    X = [(-f[i], f[a[i]]) for i in I]
    assert all(f[a[i]] == f[inv(b)[i]] for i in I)
    for s in (a, inv(b)):
        for row in cycles(s):
            assert not reduce_word(x for i in row for x in X[i])
    W = [reduce_word(X[i] + inverse(X[r[i]]) + inverse(X[p[i]])) for i in I]
    assert all(len(w) <= 6 for w in W)
    assert F == mul(r, C, A, inv(r))
    g = [f[r[i]] for i in I]
    h = [reduce_word((g[C[i]], -g[i])) for i in I]
    for i in I:
        assert reduce_word((-g[i], g[C[v[i]]])) == reduce_word(X[r[i]])
        assert W[r[i]] == reduce_word(
            (-g[i],) + h[v[i]] + inverse(h[r[i]]) + h[i] + (g[i],)
        )
    for s in (inv(C), A):
        for row in cycles(s):
            assert not reduce_word(x for i in row for x in h[i])
    for s in (p, r):
        for row in cycles(s):
            coeff = {}
            for i in row:
                for x in W[i]:
                    coeff[abs(x)] = coeff.get(abs(x), 0) + (1 if x > 0 else -1)
            assert not any(coeff.values())
    P, R, B, H = map(names, (p, r, a, b))
    vertex = [((0, P[i]), (1, R[i])) for i in I]
    face = [(f[i], f[a[i]]) for i in I]
    other = [((0, B[i]), (1, H[i])) for i in I]
    for _ in range(2):
        rng.shuffle(I)
        T = tree(vertex, I)
        U = tree(face, I)
        assert len(U) == len(I) - len(T) == d
        assert tree(other, [i for i in I if i not in U]) == set(I) - U
        off = [W[i] for i in I if i not in T]
        assert defect(d, [[abs(x) - 1 for x in w] for w in off]) == nullity
        if full:
            group = regina.GroupPresentation(d)
            for w in off:
                rel = regina.GroupExpression()
                for x in w:
                    rel.addTermLast(abs(x) - 1, 1 if x > 0 else -1)
                group.addRelation(rel)
            group.simplify()
            assert group.countGenerators() == 0
    return True


if __name__ == "__main__":
    for q in (3, 4):
        n = sum(
            test(p, r)
            for p, r in product(permutations(range(q)), repeat=2)
            if len(orbits(p, r)) == 1
        )
        print(
            f"Checked identity on {n} transitive inputs of degree {q} with both charts."
        )
    for sph in [regina.Example3.threeSphere(), regina.Example3.simplicialSphere()]:
        check(sph, lambda p, r: test(p, r, True))
