"""Exact rank and endpoint tests for simultaneous deletion in positive tours."""

from itertools import combinations, pairwise, permutations, product
from random import Random

from verify_five_directed_returns import parts, plane
from verify_two_block_five_returns import nullity
from verify_uniform_eight_cycle import cycles, inv, mul, perm, reduce_word, transitive


def dist(p, q):
    return len(p) - cycles(mul(inv(p), q))


def differences(ps):
    return [mul(inv(p), q) for p, q in zip(ps, ps[1:] + ps[:1])]


def gap(ps):
    return sum(len(p) - cycles(p) for p in differences(ps))


def rank(ps):
    n = len(ps[0])
    return n - nullity([perm(n)], [[x + 1 for x in c] for p in ps for c in parts(p)])


def geodesic(group):
    p = group[0]
    q = group[-1]
    good = dist(p, q) == sum(dist(a, b) for a, b in pairwise(group))
    if good:
        assert len(parts(*group)) == len(parts(p, q))
        label = {v: j + 1 for j, c in enumerate(parts(mul(q, inv(p)))) for v in c}
        for r in group:
            assert all(label[r[i]] == label[p[i]] for i in p)
            for c in parts(r):
                assert not reduce_word(t for i in c for t in (-label[i], label[p[i]]))
    return good and plane(p, q)


def verify(ps):
    n, k = len(ps[0]), len(ps)
    assert gap(ps) == 2 * n - 2 and transitive(*differences(ps))
    if rank(ps) != n:
        return 0
    count = 0
    for r in range(1, k + 1):
        for j in combinations(range(k), r):
            sub = [ps[i] for i in j]
            arcs = [(ps + ps)[a : b + 1] for a, b in zip(j, j[1:] + (j[0] + k,))]
            z = rank(sub)
            assert z == sum(map(cycles, sub)) + 1 - sum(
                len(parts(*arc)) for arc in arcs
            )
            clean = all(geodesic(arc) for arc in arcs)
            assert clean == (z == n and transitive(*differences(sub)))
            count += 1
    return count


def main():
    rng = Random(249)
    for n in range(2, 6):
        cases = 0
        for _ in range(4):
            step = [perm(n, (i, rng.randrange(i))) for i in range(1, n)]
            rng.shuffle(step)
            hist = step + step[::-1]
            for _ in range(4 * n):
                j = rng.randrange(len(hist) - 1)
                a, b = hist[j : j + 2]
                hist[j : j + 2] = b, mul(b, a, b)
            ps = [perm(n)]
            for t in hist[:-1]:
                ps.append(mul(ps[-1], t))
            for s in list(permutations(range(n)))[:6]:
                cases += verify([mul(p, s) for p in ps])
        print(n, cases)
    ps = list(permutations(range(3)))
    count = 0
    for others in product(ps, repeat=3):
        group = [perm(3), *others]
        if gap(group) == 4 and transitive(*differences(group)):
            for s in ps:
                count += verify([mul(p, s) for p in group])
    print("four phases", count)


if __name__ == "__main__":
    main()
