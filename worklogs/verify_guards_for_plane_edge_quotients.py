"""Compile a plane edge map into the four positive comparisons using a tree contour."""

from itertools import permutations, product

from verify_four_comparisons_for_paired_doublets import (
    check, components, compose, cycles, first_return, from_cycles, planar,
)


def tree_edges(R, a):
    vertices = {d: i for i, C in enumerate(cycles(R)) for d in C}
    parent = list(range(len(cycles(R))))
    keep = set()

    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i

    for d, j in enumerate(a):
        if d < j:
            u, v = root(vertices[d]), root(vertices[j])
            if u != v:
                keep.add(d)
                parent[u] = v
    assert len(keep) + 1 == len(parent)
    return keep


def compile_map(R, a, starts):
    """starts contains exactly one dart per edge. Doublets list those darts first."""
    faces = cycles(R)
    vtx = {d: i for i, C in enumerate(faces) for d in C}
    assert planar(R, a) and len(set(components(R, a))) == 1
    assert all((d in starts) != (a[d] in starts) for d in range(len(a)))
    tree = tree_edges(R, a)
    aT = [j if min(i, j) in tree else i for i, j in enumerate(a)]
    tour, = cycles(compose(R, aT))
    source_slot = [-1] * len(a)
    guard_slots = {}
    guard_pairs = []
    free = []
    blue = [[] for _ in faces]
    slot_count = 0

    for d in tour:
        e = min(d, a[d])
        if e in tree:
            if d in starts:
                p = slot_count
                slot_count += 2
                source_slot[d] = p
                source_slot[a[d]] = p + 1
                blue[vtx[d]].append(p)
                blue[vtx[a[d]]].append(p + 1)
                free.append(p // 2)
        elif d in starts:
            p = slot_count
            slot_count += 4
            source_slot[d] = p
            source_slot[a[d]] = p + 1
            blue[vtx[d]].append(p)
            blue.extend(([p + 1, p + 2], [p + 3]))
            free.append(p // 2)
            guard_slots[d] = (p + 2) // 2
        else:
            p = slot_count
            slot_count += 2
            blue[vtx[d]].append(p + 1)
            blue.append([p])
            guard_slots[d] = p // 2

    for d in starts:
        if min(d, a[d]) not in tree:
            guard_pairs.append((guard_slots[d], guard_slots[a[d]]))
    B = from_cycles(slot_count, blue)
    K = [(i + 1) % slot_count for i in range(slot_count)]
    assert len(cycles(B)) + len(cycles(compose(K, inverse(B)))) == slot_count + 1
    hv = list(range(slot_count))
    for i, j in guard_pairs:
        for v in range(2):
            s, t = 2 * i + v, 2 * j + 1 - v
            hv[s], hv[t] = t, s
    retained = sorted(source_slot)
    induced = first_return(compose(B, hv), retained)
    for d, s in enumerate(source_slot):
        assert retained[induced[retained.index(s)]] == source_slot[R[d]]
    assert slot_count // 2 == len(a) // 2 + 2 * (len(a) // 2 - len(faces) + 1)
    for i, j in guard_pairs:
        for k, l in guard_pairs:
            x, y = sorted((i, j))
            u, v = sorted((k, l))
            assert not x < u < y < v
    return B, guard_pairs, free, source_slot


def inverse(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return q


def example():
    ends = [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4),
            (2, 5), (3, 5), (2, 6), (4, 6)]
    half = [[] for _ in range(7)]
    for e, (u, v) in enumerate(ends):
        half[u].append(2 * e)
        half[v].append(2 * e + 1)
    oldrev = [i ^ 1 for i in range(20)]
    for tails in product(*(permutations(C[1:]) for C in half)):
        old = [[C[0], *tail] for C, tail in zip(half, tails)]
        if planar(from_cycles(20, old), oldrev):
            break
    else:
        raise AssertionError('missing split embedding')
    expanded = {}
    pairs = []
    n = 0
    for e in range(10):
        ncopy = 1 if e in (6, 8) else 2
        indices = list(range(n, n + ncopy))
        n += ncopy
        expanded[2 * e] = [2 * j for j in indices]
        expanded[2 * e + 1] = [2 * j + 1 for j in reversed(indices)]
        if ncopy == 2:
            pairs.append(indices)
    pairs.append([expanded[12][0] // 2, expanded[16][0] // 2])
    a = [i ^ 1 for i in range(2 * n)]
    R = from_cycles(2 * n, [[j for d in C for j in expanded[d]] for C in old])
    p = from_cycles(n, pairs)
    h = [2 * p[d // 2] + d % 2 for d in range(2 * n)]
    assert planar(R, a) and planar(R, h)
    owner = components(R, h)
    quotient = {frozenset((owner[2 * i], owner[2 * i + 1])) for i, j in pairs}
    expected_shores = (
        {owner[expanded[d][0]] for d in (0, 6, 13)},
        {owner[expanded[d][0]] for d in (1, 3, 5)},
    )
    assert all(len(S) == 3 for S in expected_shores)
    left, right = expected_shores
    assert quotient == {frozenset((u, v)) for u in left for v in right}
    B, guards, free, slots = compile_map(R, a, set(range(0, 2 * n, 2)))
    assert len(free) == 18 and len(guards) == 12
    pairs_raw = guards + [(slots[2 * i] // 2, slots[2 * j] // 2) for i, j in pairs]
    pi = from_cycles(len(B) // 2, pairs_raw)
    f = [1] * len(pi)
    for i in free:
        f[i] = 0
    assert check(pi, f, B) == (1, True)
    return len(pi), [tuple(C) for C in old]


def main():
    count = 0
    for e in range(1, 4):
        a = [i ^ 1 for i in range(2 * e)]
        for R in permutations(range(2 * e)):
            if not planar(R, a) or len(set(components(R, a))) != 1:
                continue
            for orientation in product(range(2), repeat=e):
                compile_map(R, a, {2 * i + v for i, v in enumerate(orientation)})
                count += 1
    print(f'{count} directed plane source maps compiled')
    n, cycles0 = example()
    print(f'K3,3 checked on {n} doublets; split source rotations {cycles0}')


if __name__ == '__main__':
    main()
