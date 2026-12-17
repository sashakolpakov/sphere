"""Verify the split ternary root, its registered circles and native sphere folds."""

from itertools import permutations

from verify_removed_exceptional_cycle import orbit_sets
from verify_ternary_square_triangle_test import anchored_wheel, compose, cycle, inverse, presentation


def split(order):
    k = len(order)
    addresses = [(s, i) for i in range(k) for s in range(3)]
    fields = [(t, u, l) for t in "AB" for u in addresses for l in (0, 1)]
    fields.extend(("S", u, 0) for u in addresses)
    label = {value: i for i, value in enumerate(fields)}
    w, v, p = anchored_wheel(order)
    u = compose(w, v)
    q = compose(compose(p, u), p)
    n = len(p)
    flags = list(range(4 * n))
    qinv = inverse(q)
    for i in range(n):
        cycle(flags, [4 * p[i] + 1, 4 * i + 2, 4 * qinv[i] + 3])
    roles = [("A",2,1),("B",2,0),("S",1,0),("A",1,1),("B",1,0),
             ("A",1,0),("B",2,1),("A",2,0),("B",1,1),("S",2,0),
             ("A",0,1),("B",0,0),("A",0,0),("B",0,1)]
    cycle(flags, [4 * label[t, (s,i), l]
                  for i in reversed(range(k)) for t,s,l in roles])
    blue = [4 * label["A", (2,order[i]), 0] + 2 for i in range(k)]
    red = [4 * label["S", (0,(1 + order[i]) % k), 0] + 2 for i in range(k)]
    order_inv = inverse(order)
    theta = tuple(order_inv[(i-1) % k] for i in range(k))
    return tuple(flags), blue, red, theta


def cycles(permutation):
    return len(orbit_sets([permutation]))


def check_native(flags, rank, genus):
    n = len(flags)
    a = tuple(i ^ 1 for i in range(n))
    b = tuple(i ^ 3 for i in range(n))
    for matching in (a, b):
        assert len(orbit_sets([matching, flags])) == 1
        assert cycles(matching) + cycles(flags) + cycles(compose(matching, flags)) == n + 2
    ab, ac = compose(a, b), compose(a, flags)
    assert len(orbit_sets([ab, ac])) == 1
    assert cycles(ab) + cycles(ac) + cycles(compose(ab, ac)) - n == 2 - 2 * genus
    parts = orbit_sets([flags])
    names = {x: i for i, part in enumerate(parts) for x in part}
    # Both polar components are connected. Choose the root label at flag 0
    # for their one tree edge, numbered zero by orbit_sets.
    assert names[0] == 0
    group = presentation(len(parts) - 1, [
        [(names[j + z] - 1, (-1)**z) for z in range(4) if names[j + z] != 0]
        for j in range(0, n, 4)
    ])
    group.simplify()
    assert (group.countGenerators(), group.countRelations()) == (rank, 0)


def display(face, subset, root):
    values = []
    i = root
    while True:
        if i in subset:
            values.append(i)
        i = face[i]
        if i == root:
            return values


def noncrossing(permutation):
    k = len(permutation)
    intervals = [sorted((2 * ((-i) % k) + 1, 2 * ((-j) % k)))
                 for i, j in enumerate(permutation)]
    return all(not (a < c < b < d or c < a < d < b)
               for z, (a,b) in enumerate(intervals) for c,d in intervals[z+1:])


def join(flags, pairs):
    result = list(flags)
    for s, t in pairs:
        result[s], result[t] = result[t], result[s]
    return tuple(result)


def check(order, matchings):
    flags, blue, red, theta = split(order)
    k = len(order)
    n = len(flags)
    a = tuple(i ^ 1 for i in range(n))
    b = tuple(i ^ 3 for i in range(n))
    relevant = set(blue) | set(red)
    for matching, perm in ((a, theta), (b, tuple(range(k)))):
        expected = [site for j in range(k)
                    for site in (blue[-j % k], red[perm[-j % k]])]
        assert display(compose(matching, flags), relevant, blue[0]) == expected
    check_native(flags, k, k)
    f = next((f for f in matchings if compose(f, theta) in matchings), None)
    if f is None:
        return False
    glued = join(flags, [(red[i], blue[f[i]]) for i in range(k)])
    check_native(glued, 0, 0)
    return True


if __name__ == "__main__":
    for k in range(1, 6):
        matchings = {p for p in permutations(range(k)) if noncrossing(p)}
        count = sum(check(p, matchings) for p in permutations(range(k)))
        print(f"k={k}, noncrossing matchings={len(matchings)}, sphere inputs={count}")
    # A 12-letter certificate using private faces. Each number names the
    # outgoing corner whose successor is exchanged. Check legality at every join.
    order = [0,10,11,4,8,9,2,6,3,5,1,7]
    flags, _, _, _ = split(order)
    pairs = [(295, 588), (18, 710), (50, 574), (42, 602), (234, 698), (282, 638), (210, 614), (138, 650), (162, 686), (114, 626), (90, 674), (463, 660)]
    for s, t in pairs:
        assert all(t in display(tuple(i ^ side for i in flags), {t}, s)
                   for side in (1, 3))
        assert t not in display(flags, {t}, s)
        flags = join(flags, [(s,t)])
    check_native(flags, 0, 0)
    print("12-letter private-face sphere certificate verified")
