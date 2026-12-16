"""Check crossing witnesses, paired switches and additivity of the two bank genera."""

from itertools import product

from verify_full_wreath_native_doubling import triangulation
from verify_incidence_path_splices import cycles
from verify_mixed_face_port_maps import compose, inverse
from verify_one_moving_involution_over_hexagons import orbits


def rim(m):
    return tuple((i+1) % m for i in range(m))


def rows(a, b, r):
    m = len(r)
    v = tuple(range(m, 2*m)) + tuple(range(m))
    x = a + tuple(m+j for j in b)
    mate = tuple(m+j for j in r) + inverse(r)
    return tuple(range(2*m)), v, x, compose(x, mate)


def genera(a, b, r):
    return tuple((len(r)+1-len(cycles(u))-len(cycles(v)))//2
                 for u, v in ((a, compose(a, inverse(r))), (b, compose(b, r))))


def check_seed(a, b, r, tree, sequence):
    d, q = compose(a, inverse(r)), compose(b, r)
    components = []
    for u, v in ((a, b), (q, d)):
        orbs = list(orbits(u, v))
        lookup = {i: k for k, orb in enumerate(orbs) for i in orb}
        for k, orb in enumerate(orbs):
            assert sum(lookup[row[0]] == k for p in (u, v, compose(u, v))
                       for row in cycles(p)) - len(orb) == 2
        components.append(lookup)
    left, right = components
    n = len(set(left.values()))
    parent = list(range(n+len(set(right.values()))))

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for i in tree:
        u, v = root(left[i]), root(n+right[i])
        assert u != v
        parent[u] = v
    assert len({root(i) for i in range(len(parent))}) == 1
    killed = set(tree)
    for target in sequence:
        units = set()
        for i in range(len(r)):
            stack = []
            for j, sign in ((a[i], 1), (i, -1), (b[r[i]], 1), (r[i], -1)):
                if j in killed:
                    continue
                if stack and stack[-1] == (j, -sign):
                    stack.pop()
                else:
                    stack.append((j, sign))
            if len(stack) == 1:
                units.add(stack[0][0])
        assert target in units
        killed.add(target)
    assert len(killed) == len(r)
    assert triangulation(rows(a, b, r)).isSphere()


def disjoint(p, q):
    return p + tuple(len(p)+j for j in q)


def swap(p, i, j):
    q = list(p)
    q[i], q[j] = q[j], q[i]
    return tuple(q)


def splice(left, right, anchor_l, anchor_r):
    a, b, r0 = (disjoint(p, q) for p, q in zip(left, right))
    i, j = anchor_l, len(left[2])+anchor_r
    r = swap(r0, i, j)
    old = rows(a, b, r0)
    first = swap(old[-1], i, j)
    assert triangulation((*old[:3], first)).isSphere()
    u, v = len(r)+r0[i], len(r)+r0[j]
    shared = [any(u in row and v in row for row in cycles(compose(inverse(p), first)))
              for p in old[:3]]
    assert shared == [True, False, True]
    assert rows(a, b, r)[-1] == swap(first, u, v)
    assert triangulation(rows(a, b, r)).isSphere()
    assert genera(a, b, r) == tuple(x+y for x, y in zip(genera(*left), genera(*right)))
    return a, b, r


def main():
    a = (0, 3, 1, 2)
    cases = [((0, 1, 3, 2), (0, 1), (3, 2)), ((1, 0, 3, 2), (0,), (1, 3, 2)),
             ((2, 0, 1, 3), (0,), (1, 2, 3)), ((3, 0, 2, 1), (0,), (1, 3, 2)),
             ((3, 2, 1, 0), (0,), (2, 1, 3))]
    seeds = []
    for b, tree, units in cases:
        chart = a, b, rim(4)
        check_seed(*chart, tree, units)
        seeds.append(chart)
    a = (0, 4, 3, 1, 2)
    chart = a, inverse(a), rim(5)
    check_seed(*chart, (0, 1), (3, 4, 2))
    seeds.append(chart)
    for left, right in product(seeds, repeat=2):
        splice(left, right, 0, 0)
    chart = seeds[-1]
    for _ in range(3):
        chart = splice(chart, seeds[-1], 0, 0)
    assert genera(*chart) == (4, 4)
    print("Verified 6 crossing certificates and 39 positive splices through bank genera (4,4).")


if __name__ == "__main__":
    main()
