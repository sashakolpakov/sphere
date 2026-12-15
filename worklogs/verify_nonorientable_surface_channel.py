"""Verify the even polygon words, their closed surface, and native red diagrams."""

from collections import Counter
from itertools import permutations
from regina import engine as regina
from verify_tree_shore_positive_cycles import compose, cycles, inverse, native_table
from verify_two_exposed_root_gates import orbits, planar, realize, red_group, stars


def rooted_word(letters):
    word = tuple(letters)
    opposite = tuple(-x for x in reversed(word))
    return min(w[k:]+w[:k] for w in (word, opposite) for k in range(len(w)))


def walk_words(tau):
    q = len(tau)
    m = 2*q
    tau_inv = inverse(tau)
    shift = tuple((i+1) % q for i in range(q))
    polygon = compose(tau_inv, compose(inverse(shift), tau_inv))
    t = [0]*m
    for i, j in enumerate(tau):
        t[2*i], t[2*j+1] = 2*j+1, 2*i
    step = tuple((i+1) % m for i in range(m))
    w = compose(t, compose(inverse(step), compose(t, step)))
    signs = tuple((i//2+1 if not i%2 else -tau_inv[i//2]-1) for i in range(m))
    words = Counter()
    for circuit in cycles(w):
        letters = [u for i in circuit for u in (signs[i], -signs[step[i]])]
        words[rooted_word(letters)] += 1
    target = Counter()
    for circuit in cycles(polygon):
        letters = [u for i in circuit for u in (i+1, tau_inv[i]+1)]
        target[rooted_word(letters)] += 2
    assert words == target
    assert len(cycles(compose(polygon, compose(tau, tau)))) == 1
    return tuple(t), polygon


def native_check(t, r, actual):
    m = len(t)
    mirror = lambda i: 2*m-1-i
    red, a, q, rho = stars(tuple(m-1-i for i in t), (1, 0, 3, 2), (0, 3, 2, 1))
    total = len(red)
    tau_sites = list(range(total))
    theta_sites = list(range(total))
    for i in range(m):
        x, y = 16*i, 16*mirror(i)
        theta_sites[x], theta_sites[y] = y, x
        tau_sites[x+8] = 16*((i+1) % m)+8
        tau_sites[y+8] = 16*mirror((i-1) % m)+8
    aa, qq = compose(theta_sites, a), compose(tau_sites, q)
    assert planar(red, aa) and planar(red, qq)
    u = compose(inverse(aa), qq)
    assert len(set(orbits(red, u))) == 1
    assert tuple(aa[4*s]//4 for s in range(len(rho))) == rho
    group, _ = red_group(red, aa, qq, u)
    expected = regina.AbelianGroup(2*r, [2])
    assert group.abelianisation() == expected
    if actual:
        v, b = realize(red, u)
        new = tuple(range(total, 2*total))
        tr = native_table(red+new, new+v, aa+tuple(i+total for i in b))
        tr.simplify()
        assert tr.homology() == expected
        assert not tr.isSphere()


if __name__ == "__main__":
    for size in (1, 3, 5, 7):
        selected = set()
        tested = 0
        for tau in permutations(range(size)):
            if len(cycles(tau)) != 1:
                continue
            t, poly = walk_words(tau)
            shape = [len(c) for c in cycles(poly)]
            if any(x not in (1, 3) for x in shape):
                continue
            r = shape.count(3)
            tested += 1
            if r not in selected:
                native_check(t, r, actual=size <= 3)
                selected.add(r)
        print(size, tested, sorted(selected), flush=True)
