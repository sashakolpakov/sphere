"""Recover tree choices and replay open paths on two separately named maps."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_extra_word_ranks import clock, rank
from verify_three_bank_positive_conjugator import prefix
from verify_three_letter_square_root import c, inv, mul, orbits


def tree_record(P, Q, E, blocks):
    n = len(P)
    rot = P + tuple(n + i for i in inv(Q))
    mate = tuple(n + i for i in inv(E)) + E
    for chosen in product(*blocks):
        m = list(range(2 * n))
        for i in chosen:
            m[n + i] = E[i]
            m[E[i]] = n + i
        contour = orbits(mul(rot, tuple(m)))
        if len(contour) == 1:
            break
    else:
        raise AssertionError
    # Decode with only the two subsets, the block partition and a bit on each free end.
    targets = {E[i] for i in chosen}
    m = list(range(2 * n))
    for w in blocks:
        (i,) = set(w).intersection(chosen)
        (j,) = set(w).intersection(targets)
        assert (i == j) == (len(w) == 1)
        m[n + i] = j
        m[j] = n + i
    seq = orbits(mul(rot, tuple(m)))[0]
    assert len(seq) == 2 * n
    stack = []
    pos = {i: h for h, i in enumerate(seq)}
    for i in seq:
        if m[i] != i:
            continue
        if pos[i] < pos[mate[i]]:
            stack.append(i)
        else:
            j = stack.pop()
            m[i], m[j] = j, i
    assert not stack and tuple(m) == mate


def initial(vertices, visits, stats):
    selected = {i for i, w in enumerate(vertices) if len(w) >= 4}
    if not selected:
        selected.add(0)
    start = len(selected)
    unknown = set(range(len(vertices))) - selected
    while unknown:
        left = [[i for i in w if i in unknown] for w in visits]
        if item := next((x for x in left if len(x) == 1), None):
            unknown.remove(item[0])
        else:
            pair = next(w for w in left if len(w) == 2 and w[0] != w[1])
            selected.add(pair[0])
            unknown.difference_update(pair)
            stats["two distinct visits"] += 1
    assert len(selected) <= start + (len(vertices) - start) // 2
    return selected


def replay(rot, edges, vertices, known, *, images=None, code=None):
    trace = []
    found = {}
    ends = {i: j for i, j in enumerate(edges)}
    tasks = []

    def add(i, j):
        while i not in found:
            found[i] = j
            x = ends.pop(i)
            y = ends.pop(j)
            if x != j:
                ends[x] = y
                ends[y] = x
                tasks.append((x, y))
            i, j = rot[i], rot[j]

    for i, j in known:
        add(i, j)
    tasks[:] = [(i, j) for i, j in ends.items() if i < j]
    for i, j in tasks:
        if ends.get(i) != j:
            continue
        if j < i:
            i, j = j, i
        answer = images.get(i) == j if images is not None else next(code)
        trace.append(answer)
        if answer:
            add(i, j)
    assert not ends and len(trace) <= len(rot)
    assert len(found) == sum(map(len, vertices))
    return trace, found


def check(P, Q, E, stats, rng):
    n = len(P)
    blocks = orbits(E)
    vertices = orbits(P) + [[i + n for i in w] for w in orbits(Q)]
    loc = {i: h for h, w in enumerate(vertices) for i in w}
    visits = [[loc[x] for i in w for x in (i, i + n)] for w in blocks]
    matrix = [[l.count(i) for l in visits] for i in range(len(vertices))]
    if any(rank(matrix, k) < len(blocks) for k in (2, 3)):
        return
    tree_record(P, Q, E, blocks)
    selected = initial(vertices, visits, stats)
    small = {i for i, w in enumerate(vertices) if len(w) > 2} or {0}
    # The second map is renamed independently of the first.
    perm = tuple(rng.sample(range(2 * n), 2 * n))

    def joined(a, b):
        return a + tuple(2 * n + i for i in mul(perm, b, inv(perm)))

    r = P + tuple(n + i for i in inv(Q))
    rot = joined(r, r)
    edges = joined(
        tuple((n + i) % (2 * n) for i in range(2 * n)), tuple(n + i for i in inv(E)) + E
    )
    images = {i: v + 2 * n for i, v in enumerate(perm)}
    for seeds in [small, selected]:
        known = [(i, images[i]) for k in seeds for i in vertices[k][:1]]
        trace, all_images = replay(rot, edges, vertices, known, images=images)
        assert all_images == images
        assert replay(rot, edges, vertices, known, code=iter(trace)) == (trace, images)
    stats["tree recoveries"] += 1


def main():
    stats = Counter()
    rng = Random(36711)
    for n in range(1, 7):
        A = clock(n)
        perms = list(permutations(range(n)))
        nc = [p for p in perms if prefix(p, A)]
        for _ in range(2500):
            P, Q = rng.choices(nc, k=2)
            E = rng.choice(perms)
            if c(E) == c(P) + c(Q) - 1 and c(mul(P, E, inv(Q), inv(E))) == n + 1 - c(E):
                check(P, Q, E, stats, rng)
    assert stats["two distinct visits"]
    print(dict(stats))


if __name__ == "__main__":
    main()
