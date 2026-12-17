"""Expand a plane tree and compare the two-shore formulas to its native square rows."""
from itertools import permutations, product

from verify_full_wreath_native_doubling import compose, cycles, inverse
from verify_tree_square_groups_for_the_four_letter_test import rooted_trees


def tree_data(a0, b0):
    m = len(a0)
    a = tuple(m+i for i in range(m)) + a0 + tuple(2*m+i for i in range(m))
    b = tuple(2*m+i for i in range(m)) + tuple(m+i for i in range(m)) + b0
    u = compose(inverse(b), compose(inverse(a), b))
    v = compose(inverse(a), compose(b, a))
    s = compose(inverse(b0), compose(inverse(a0), b0))
    t = b0
    outer = tuple(2*m+i for i in range(m))
    inner = tuple(m+j for j in compose(inverse(a0), b0))
    for i in range(m):
        assert u[i] == v[i] == i
        assert u[outer[i]] == v[outer[i]] == inner[i]
        assert u[inner[i]] == outer[s[i]] and v[inner[i]] == outer[t[i]]
    assert len(list(cycles(compose(inverse(s), t)))) == 1
    assert sum(len(list(cycles(p))) for p in (s, t)) == m+1
    return u, v, s, t, outer, inner


def check_separate(data, p, q):
    u, v, s, t, outer, inner = data
    m = len(s)
    n = list(range(3*m))
    labels = [0] * (3*m)
    counter = 0
    for shore, action in ((outer, p), (inner, q)):
        for i, j in enumerate(action):
            n[shore[i]] = shore[j]
            if i < j:
                counter += 1
                labels[shore[i]], labels[shore[j]] = counter, -counter
    w = compose(u, compose(n, v))
    first, second = compose(s, q), compose(p, t)
    passes = compose(w, n) == compose(n, w)
    assert passes == (compose(first, p) == compose(p, first) and compose(second, q) == compose(q, second))
    if passes:
        x = [labels[j] for j in outer]
        y = [labels[j] for j in inner]
        for i in range(m):
            for site, expect in (
                (outer[i], (x[i], y[p[i]], -x[first[i]], -y[i])),
                (inner[i], (y[i], x[t[q[i]]], -y[second[i]], -x[t[i]])),
            ):
                assert (labels[site], labels[v[n[site]]], -labels[w[site]], -labels[v[site]]) == expect
    return passes


def check_crossed(data, pi):
    u, v, s, t, outer, inner = data
    m = len(s)
    n, names = list(range(3*m)), [0] * (3*m)
    for i, j in enumerate(pi):
        n[outer[i]], n[inner[j]] = inner[j], outer[i]
        names[outer[i]], names[inner[j]] = i+1, -(i+1)
    pinv = inverse(pi)
    w = compose(u, compose(n, v))
    passes = compose(w, n) == compose(n, w)
    cube = compose(pinv, compose(pinv, pinv))
    assert passes == (s == compose(cube, compose(inverse(t), pinv)))
    if passes:
        for i, site in enumerate(outer):
            assert (names[site], names[v[n[site]]], -names[w[site]], -names[v[site]]) == (
                i+1, t[pi[i]]+1, pinv[pinv[i]]+1, pinv[i]+1)
    return passes


def main():
    sep_total = sep_pass = cross_total = cross_pass = 0
    for m in range(1, 6):
        perms = tuple(permutations(range(m)))
        involutions = [p for p in perms if p == inverse(p)]
        for a0, b0 in rooted_trees(m):
            data = tree_data(a0, b0)
            for p, q in product(involutions, repeat=2):
                sep_pass += check_separate(data, p, q)
                sep_total += 1
            for pi in perms:
                cross_pass += check_crossed(data, pi)
                cross_total += 1
    print(f'Separate shore permutations: {sep_pass} commuting out of {sep_total}, all native rows checked.')
    print(f'Exchanged shores: {cross_pass} commuting out of {cross_total}, all native rows checked.')


if __name__ == '__main__':
    main()
