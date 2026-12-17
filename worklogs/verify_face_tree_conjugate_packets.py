"""Enumerate the three geodesic packets and the directed face-tree expansion."""

from itertools import permutations, product
from math import comb, prod

from verify_growing_common_power_roots import (
    boundary_euler, compose, connected, cycles, native_table, orbit_names, relative,
)


def catalan(n):
    return comb(2 * n, n) // (n + 1)


def distance(p, q):
    return len(p) - len(cycles(relative(p, q)))


def interval(p, q, x):
    return distance(p, x) + distance(x, q) == distance(p, q)


def bundle_counts(p, q):
    sizes = [len(set(left) & set(right)) for left in cycles(p) for right in cycles(q)]
    return prod(catalan(s) for s in sizes), sum(s > 0 for s in sizes)


def tree_edges(a, c):
    parts = cycles(c)
    face = {v: s for s, block in enumerate(parts) for v in block}
    seen = {face[0]}
    edges = []
    while len(seen) < len(parts):
        i = next(i for i, j in enumerate(a) if face[i] not in seen and face[j] in seen)
        seen.add(face[i])
        edges.append(i)
    return edges, face


def descending_packet(a, b, c, parts, geodesics, face, recognize):
    order = {k: k for k in range(len(parts))}
    candidates = [[i for i in z if order[face[i]] > order[face[a[i]]]] for z in parts]
    outputs = set()
    for base in geodesics:
        q = relative(a, base)
        choices = [[None] + [i for i in group if q[i] == i] for group in candidates]
        for seq in product(*choices):
            selected = {i for i in seq if i is not None}
            pending = selected.copy()
            x = list(base)
            while pending:
                i = next(i for i in pending if a[i] not in pending)
                j = a[i]
                assert x[i] == j
                labels = orbit_names(c, relative(a, tuple(x)))
                assert labels[i] != labels[j]
                x[i], x[j] = x[j], x[i]
                pending.remove(i)
            x = tuple(x)
            assert {i for group in candidates for i in group if x[a[i]] == a[i]} == selected
            assert x not in outputs
            outputs.add(x)
    assert len(outputs) == prod(catalan(len(z)) + len(group)*catalan(len(z)-1)
                                for z, group in zip(parts, candidates))
    if recognize:
        for x in outputs:
            assert native_table(a, relative(x, b), x).isSphere()
    return len(outputs)


def verify_packet(a, b, perms, recognize):
    n = len(a)
    ident = tuple(range(n))
    c = relative(a, b)
    geodesics = (set(), set(), set())
    for x in perms:
        for k, (left, right) in enumerate(((a, b), (ident, b), (ident, a))):
            if interval(left, right, x):
                geodesics[k].add(x)
    rows = (ident, a, b)
    for k in range(3):
        base = rows[k]
        left, right = relative(base, rows[(k+1) % 3]), relative(base, rows[(k+2) % 3])
        count, support = bundle_counts(left, right)
        assert len(geodesics[(k+1) % 3] & geodesics[(k+2) % 3]) == count
        assert len(set.intersection(*geodesics)) == int(support == len(cycles(left)) + len(cycles(right)) - 1)

    edges, face = tree_edges(a, c)
    parts = cycles(c)
    outputs = set()
    for base in geodesics[0]:
        q = relative(a, base)
        free = [i for i in edges if q[i] == i]
        for mask in range(1 << len(free)):
            selected = {i for j, i in enumerate(free) if mask & (1 << j)}
            pending = selected.copy()
            x = list(base)
            while pending:
                i = next(i for i in pending if a[i] not in pending)
                j = a[i]
                assert x[i] == j
                labels = orbit_names(c, relative(a, tuple(x)))
                assert labels[i] != labels[j]
                x[i], x[j] = x[j], x[i]
                pending.remove(i)
            x = tuple(x)
            labels = orbit_names(c, relative(a, x))
            assert selected == {i for i in edges if labels[i] == labels[a[i]]}
            assert x not in outputs
            outputs.add(x)
    assert len(outputs) == prod(catalan(len(z)) + (0 if 0 in z else catalan(len(z)-1)) for z in parts)
    if recognize:
        for x in outputs | set.union(*geodesics):
            assert native_table(a, relative(x, b), x).isSphere()
    return len(outputs), len(set.union(*geodesics)), descending_packet(a, b, c, parts, geodesics[0], face, recognize)


def representatives(n):
    def partitions(total, start):
        if not total:
            yield []
        for size in range(start, total+1):
            for rest in partitions(total-size, size):
                yield [size] + rest

    for lengths in partitions(n, 1):
        row = []
        for length in lengths:
            start = len(row)
            row.extend(start + (i+1) % length for i in range(length))
        yield tuple(row)


def affine(m):
    def index(x, y):
        return (x % m)*m + y % m

    # omega(x+y omega)=-y+(x-y)omega; omega^2(x+y omega)=y-x-x omega.
    a = tuple(index(-y, x-y) for x, y in product(range(m), repeat=2))
    b = tuple(index(y-x+1, -x) for x, y in product(range(m), repeat=2))
    assert connected(a, b)
    for p in (a, b, relative(a, b)):
        lengths = sorted(map(len, cycles(p)))
        assert lengths == [1] + [3]*((m*m-1)//3)


def chain(k):
    n = 3*k - 1
    a, c = list(range(n)), list(range(n))
    for i in range(k):
        slots = [3*i, 3*i+1]
        for row, z in ((a, ([3*i-1] if i else []) + slots),
                       (c, slots + ([3*i+2] if i < k-1 else []))):
            for pos, v in enumerate(z):
                row[v] = z[(pos+1) % len(z)]
    a, c = tuple(a), tuple(c)
    b = compose(a, c)
    rows = (tuple(range(n)), a, b)
    assert connected(a, b) and boundary_euler(rows) == 2
    for k in range(3):
        for flip in (False, True):
            other = [rows[(k+1) % 3], rows[(k+2) % 3]]
            if flip:
                other.reverse()
            transition = relative(rows[k], other[0])
            circle = relative(other[0], other[1])
            parts = cycles(circle)
            address = {v: s for s,z in enumerate(parts) for v in z}
            edges = [(s, address[transition[v]]) for v,s in address.items()
                     if address[transition[v]] != s]
            assert len(edges) == 2*(len(parts)-1) and len(set(edges)) == len(edges)
            assert set(edges) == {(t, s) for s,t in edges}
            assert all(sum(1 for s,t in edges if s == j) <= 2 for j in range(len(parts)))


if __name__ == "__main__":
    for n in range(1, 6):
        ident = tuple(range(n))
        perms = list(permutations(ident))
        anchors = tree = geo = desc = 0
        for a, b in product(representatives(n), perms):
            if connected(a, b) and boundary_euler((ident, a, b)) == 2:
                nt, ng, nd = verify_packet(a, b, perms, recognize=n <= 4)
                anchors += 1
                tree += nt
                geo += ng
                desc += nd
        print(f"d={n} anchors={anchors} tree-packet={tree} geodesic-union={geo} descending={desc}")
    for m in (2, 4, 5, 7, 10, 20):
        affine(m)
    print("Affine profiles verified through d=400.")
    for k in range(2, 60):
        chain(k)
    print("All six bidirected path references verified through d=176.")
