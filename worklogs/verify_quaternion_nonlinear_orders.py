"""Verify the nonlinear quaternion comparisons as signed cyclic words."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_cubic_prism_sphere_actions import four_row_group
from verify_mixed_face_port_maps import inverse
from verify_quaternion_parent_clocks import ncycles, transition
from verify_six_sheet_three_page_returns import cycles, path


def rotation(order):
    out = list(order)
    for a, b in zip(order, order[1:]+order[:1]):
        out[a] = b
    return tuple(out)


def compose(*items):
    return path(*reversed(items))


def normalized(word):
    reduced = []
    for x in word:
        if not x:
            continue
        if reduced and reduced[-1] == -x:
            reduced.pop()
        else:
            reduced.append(x)
    while reduced and reduced[-1] == -reduced[0]:
        reduced = reduced[1:-1]
    if not reduced:
        return ()
    back = [-x for x in reversed(reduced)]
    return min(tuple(s[j:]+s[:j]) for s in (reduced, back) for j in range(len(s)))


def inventory(words):
    return Counter(key for w in words if (key := normalized(w)))


def comparison(u, v, names):
    return [[x for i in face for x in (names[i], -names[u[i]])]
            for face in cycles(compose(inverse(v), u))]


def positives(p, names):
    return [[names[i] for i in face] for face in cycles(p)]


def table(pi, ta, tb):
    k = len(pi)
    order = tuple(range(k))+tuple(k+i for i in pi)
    full = rotation(order)
    reversal = [None]*(2*k)
    cap = [None]*(2*k)
    for i in range(2*k):
        reversal[order[i]] = order[2*k-1-i]
    for i in range(k):
        cap[order[i]] = order[ta[i]]
        cap[order[k+i]] = order[k+tb[i]]
    return tuple(range(2*k)), full, tuple(reversal), tuple(cap)


def dummy_return(pi, names):
    k = len(pi)
    return comparison(rotation((k,)+tuple(range(k))), rotation((k,)+tuple(pi)), names+(0,))


def run(pi, a, b, c, d, names):
    k = len(pi)
    unit = tuple(range(k))
    rev = tuple(reversed(unit))
    left, right = table(unit, a, b), table(pi, c, d)
    raw = [comparison(transition(left, j, col), transition(right, j, col), (0,)*k+names)
           for j, col in ((0, 1), (2, 3))]
    sigma = compose(d, inverse(b))
    tau = compose(rev, inverse(c), a, rev)
    pairs = positives(compose(pi, sigma), names)+positives(compose(pi, tau), names)
    assert inventory(raw[0]) == inventory(dummy_return(pi, names))
    assert inventory(raw[1]) == inventory(pairs)
    return raw


def noncrossing(k):
    full = rotation(tuple(range(k)))
    return [u for u in permutations(range(k)) if ncycles(u)+ncycles(compose(full, inverse(u))) == k+1]


def one_lane(p, lane):
    return tuple(2*(p[j] if e == lane else j)+e for j in range(len(p)) for e in (0, 1))


def main():
    rng = Random(84266)
    checks = 0
    for k in range(1, 8):
        unit = tuple(range(k))
        nc = noncrossing(k)
        for _ in range(12):
            pi = tuple(rng.sample(unit, k))
            a, b, c, d = (rng.choice(nc) for _ in range(4))
            names = tuple(i+1 for i in unit)
            run(pi, a, b, c, d, names)
            for row in (table(unit, a, b), table(pi, c, d)):
                group = four_row_group(row)
                group.simplify()
                assert group.countGenerators() == 0

            double = tuple(2*pi[j]+e for j in unit for e in (0, 1))
            rev = tuple(reversed(range(2*k)))
            u, v, w, z = (rng.choice(nc) for _ in range(4))
            b, d = one_lane(v, 1), one_lane(u, 0)
            c = compose(rev, inverse(one_lane(w, 0)), rev)
            a = compose(rev, inverse(one_lane(z, 1)), rev)
            raw0, raw1 = run(double, a, b, c, d, tuple(i for i in names for _ in (0, 1)))
            assert inventory(raw0) == inventory(dummy_return(pi, names))
            expected = [word for choice in (u, inverse(v), w, inverse(z))
                        for word in positives(compose(pi, choice), names)]
            assert inventory(raw1) == inventory(expected)
            checks += 1
    print(checks, "nonlinear tables and doubled four-order reductions with exact signed words.")


if __name__ == '__main__':
    main()
