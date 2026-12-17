"""Trace the singleton spacer chart through its actual simultaneous caps."""

from collections import defaultdict
from itertools import permutations

from cut_registered_corner_ribbon import cut_normal_ribbon
from verify_adaptive_ribbon_cap_voltages import sew
from verify_private_triple_height_ribbon import (
    entries,
    build,
    cycles,
    inverse,
    right_word,
    skip_zero,
)
from verify_primitive_fills_of_the_full_height_root import Components


def model(order):
    m = len(order)
    sites = []
    for col in range(2):
        for i in range(m):
            sites.append(("G", i + col * m, 0))
            roles = ("A", "Q") if col == 0 else ("R",)
            for role in roles:
                name = order.index(i) if col else i
                sites.extend((role, name, f) for f in range(3))
    ix = {site: j for j, site in enumerate(sites)}
    n = len(sites)
    K = tuple(ix[r, j, (f + 1) % 3] if r != "G" else ix[r, j, f] for r, j, f in sites)
    move = {"A": "Q", "Q": "R", "R": "A"}
    M = tuple(
        ix[move[r], j, f] if r != "G" else ix[r, (j + m - 1) % (2 * m), f]
        for r, j, f in sites
    )
    F = tuple((j + 1) % n for j in range(n))
    assert right_word(K, M) == right_word(M, K)
    X = right_word(M, inverse(K), F)
    orbits = list(cycles(X))
    assert sorted(map(len, orbits)) == [3] * (2 * m) + [5] * m
    D = list(range(n))
    for o in orbits:
        for i, s in enumerate(o):
            D[s] = o[(i + (len(o) + 1) // 2) % len(o)]
    phase = {"D": D, "A": right_word(D, inverse(M)), "K": K, "B": tuple(range(n))}

    def h(site):
        role, j, _ = sites[site]
        if role == "A":
            return ()
        if role == "Q":
            return (j + 1,)
        if role == "R":
            return (-j - 1,)
        return ((m + 1 + j % m) * (1 if j < m else -1),)

    def inv(w):
        return tuple(-a if abs(a) <= 2 * m else a for a in reversed(w))

    def reduce(*pieces):
        stack = []
        for w in pieces:
            for a in w:
                if stack and stack[-1] == inv((a,))[0]:
                    stack.pop()
                else:
                    stack.append(a)
        return tuple(stack)

    state = {}
    for depth, orb in enumerate(orbits):
        at = next(i for i, v in enumerate(orb) if sites[v][0] == "A")
        o = orb[at:] + orb[:at]
        prefix = [()]
        for i in range(len(o)):
            prefix.append(reduce(prefix[-1], h(o[(i + 1) % len(o)])))
        assert prefix[-1] == ()
        t = 2 * m + 1 + depth
        for i, v in enumerate(o):
            state[v] = reduce(inv(prefix[i]), (t,), prefix[(i + len(o) // 2) % len(o)])
    assert all(inv(state[i]) == reduce(h(D[i]), state[D[i]]) for i in range(n))
    table = entries()
    words = []
    for square in range(15):
        for i in range(n):
            for slot in range(4):
                kind, offset = table[square, slot]
                if kind is None:
                    words.append(())
                    continue
                j = phase[offset][i] if offset else i
                x, z, v = h(j), state[j], h(phase["A"][j])
                allwords = (
                    x,
                    z,
                    reduce(v, inv(z)),
                    (),
                    v,
                    z,
                    reduce(x, z),
                    (),
                    z,
                    inv(z),
                    v,
                    inv(v),
                    z,
                    x,
                )
                words.append(allwords[kind])
    return sites, ix, phase, words, inv, reduce


def capped(order, follow=False):
    m = len(order)
    sites, ix, phase, words, inv, reduce = model(order)
    n = len(sites)
    c, _ = build(phase)
    table = entries()
    keep = [table[d // (4 * n), d % 4][0] not in (None, 3, 7) for d in range(60 * n)]
    shuffled = skip_zero(c, keep)
    ds = sorted(shuffled)
    index = {x: i for i, x in enumerate(ds)}
    r = tuple(index[shuffled[d]] for d in ds)
    p = tuple(index[(d + 60 * n) % (120 * n)] for d in ds)
    w = tuple(words[d - 60 * n] if d >= 60 * n else inv(words[d]) for d in ds)
    origin = inverse(phase["A"])

    def height(role, j, f=0):
        return index[60 * n + 4 * (2 * n + origin[ix[role, j, f]]) + 1]

    caps = []
    for j in range(m):
        for f in (0, 1):
            caps.append(tuple(height(b, j, f) for b in "AQR"))
        caps.append((height("A", j, 2),))
        caps.append(
            (height("G", (j + 1) % (2 * m)), height("G", (j + m + 1) % (2 * m)))
        )
    signs = tuple(1 if i < j else -1 for i, j in enumerate(p))
    cut_normal_ribbon(r, p, signs, caps)
    assert all(reduce(*(w[i] for i in cap)) == () for cap in caps)
    if not follow:
        return

    # Supply the actual free-product word operations to the existing cut-and-cap routine.
    from unittest.mock import patch

    old = list(range(len(r)))
    with patch.dict(
        sew.__globals__, freely_reduce=lambda word, _: reduce(word), inverse_word=inv
    ):
        for cap in caps:
            to = {x: i for i, x in enumerate(old) if x is not None}
            path = tuple(to[x] for x in cap)
            r, p, w, sources = sew(r, p, w, path)
            old = [old[i] for i in sources] + [None] * (len(r) - len(sources))
    disks = list(cycles(r))
    owner = {d: i for i, disk in enumerate(disks) for d in disk}
    zero = Components(len(disks))
    for d, e in enumerate(p):
        if d < e and not w[d]:
            zero.unite(owner[d], owner[e])

    # Constructively exhibit loops for the height subgroup in a single boundary component.
    from collections import deque

    graph = defaultdict(list)
    for d, e in enumerate(p):
        graph[zero.root(owner[d])].append((zero.root(owner[e]), w[d]))
    components = []
    unseen = set(graph)
    while unseen:
        start = max(
            unseen,
            key=lambda v: sum(
                v == z and len(wd) == 1 and abs(wd[0]) <= 2 * m for z, wd in graph[v]
            ),
        )
        prefix = {start: ()}
        todo = deque([start])
        loops = set()
        while todo:
            a = todo.popleft()
            unseen.discard(a)
            for b, v in graph[a]:
                dest = reduce(prefix[a], v)
                if b not in prefix:
                    prefix[b] = dest
                    todo.append(b)
                else:
                    z = reduce(dest, inv(prefix[b]))
                    if z:
                        loops.update((z, inv(z)))
        components.append(loops)
    # This last observation is a finite census. The source and height-plane formulas above
    # hold for every order. Avoid asserting that this particular tree basis is canonical.
    return components


if __name__ == "__main__":
    for m in range(1, 5):
        for order in permutations(range(m)):
            capped(list(order))
    sample = [1, 2, 0, 4, 5, 3]
    rows = capped(sample, True)
    pure = lambda r: all(abs(a) <= 2 * len(sample) for w in r for a in w)
    assert all(pure(r) for r in rows)
    from verify_boundary_image_sphere_criterion import stallings

    groups = [stallings(2 * len(sample), gen) for gen in rows if gen]
    assert groups == [((0,) * (4 * len(sample)),)]
    print("All 33 orders of sizes 1 through 4 passed the four native cap batches.")
    print("Six-column nontrivial boundary images:", sum(bool(r) for r in rows))
