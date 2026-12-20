"""Decode active W columns with arbitrary passive links and marked H vertices."""

from itertools import product
from random import Random

from verify_half_turn_two_matchings import nc, oriented
from verify_three_simultaneous_registrations import components, fixture, inverse, rename
from verify_uniform_eight_cycle import cycles, mul, perm


def rank(vectors):
    basis = {}
    for v in vectors:
        while v:
            p = v.bit_length()
            if p not in basis:
                basis[p] = v
                break
            v ^= basis[p]
    return len(basis)


def endpoint_masks(labels, pairs):
    return [(1 << labels[i]) ^ (1 << labels[j]) for i, j in pairs]


def crossings(p, l, w):
    pos = {}
    i = 0
    for j in range(len(p)):
        pos[i] = j
        i = p[i]
    assert len(pos) == len(p)
    masks = []
    for c, d in oriented(w):
        a, b = sorted((pos[c], pos[d]))
        masks.append(
            sum(
                1 << j
                for j, (u, v) in enumerate(oriented(l))
                if (a < pos[u] < b) != (a < pos[v] < b)
            )
        )
    return masks


def partial(p, selected):
    return tuple(p[i] if i in selected else i for i in range(len(p)))


def check_chart(p, l, w, z, rng, exhaustive=False):
    n = len(p)
    k = n // 4
    h = mul(p, l)
    a = mul(l, w)
    assert mul(z, l, z) == w
    assert cycles(p) == 1 and cycles(h) == cycles(mul(p, w)) == k + 1
    assert cycles(mul(h, z)) == k + 1
    vertices = components(h)
    pairs = oriented(w)
    masks = crossings(p, l, w)
    inc = endpoint_masks(vertices, pairs)
    other = endpoint_masks(vertices, [(z[i], z[j]) for i, j in pairs])
    assert rank(x ^ y for x, y in zip(inc, other, strict=True)) == k
    assert (
        rank(
            v ^ (1 << oriented(l).index(tuple(sorted((z[i], z[j])))))
            for v, (i, j) in zip(masks, pairs, strict=True)
        )
        == k
    )
    seen = set()
    selections = (
        product((0, 1), repeat=k)
        if exhaustive
        else [([1] * k), ([0] * k)]
        + [[rng.randrange(2) for _ in pairs] for _ in range(5)]
    )
    for bits in selections:
        active = [t for t, b in enumerate(bits) if b]
        graph = [t for t in active if inc[t]]
        r = rank(masks[t] for t in active)
        assert rank(inc[t] for t in active) == r
        high = sorted({vertices[x] for t in graph for x in pairs[t]})
        link = perm(n, *(pairs[t] for t in graph))
        blocks = components(h, link)
        d = len({blocks[x] for t in graph for x in pairs[t]})
        assert len(high) == r + d <= 2 * r
        opts = (
            product((0, 1), repeat=len(high))
            if exhaustive
            else [[0] * len(high), [1] * len(high), [rng.randrange(2) for _ in high]]
        )
        for mask in opts:
            roots = {v for bit, v in zip(mask, high, strict=True) if bit}
            seen.update(run(h, a, z, pairs, vertices, active, roots, rng))
    return seen


def run(h, a, z, pairs, vertices, active, roots, rng):
    n = len(h)
    names = tuple(rng.sample(range(n), n))
    h2, z2 = rename(h, names), rename(z, names)
    unresolved = [
        (v, w)
        for t, (v, w) in enumerate(pairs)
        if t in active
        and vertices[v] != vertices[w]
        and not {vertices[v], vertices[w]} <= roots
    ]
    local = {
        x
        for t, (v, w) in enumerate(pairs)
        if t in active and vertices[v] == vertices[w]
        for x in (v, w)
    }
    internal = {
        x
        for t, (v, w) in enumerate(pairs)
        if t in active and {vertices[v], vertices[w]} <= roots
        for x in (v, w)
    }
    passive = {
        x
        for t, (v, w) in enumerate(pairs)
        if t not in active
        for x in (v, w, z[v], z[w])
    }
    first = [vertices.index(v) for v in roots]
    root_flags = {i: names[i] for i in first}
    left = (h, partial(z, passive), partial(a, {z[i] for i in local | internal}))
    atoms = components(*left)
    registered = {atoms[i] for i in first}
    extras = []
    if not first:
        extras.append(0)
        registered.add(atoms[0])
    assert len(set(atoms) - registered) <= len(unresolved)
    ordinals = {}
    seen = set()
    while len(registered) < len(set(atoms)):
        candidates = []
        for c, d in unresolved:
            sq = [c, z[c], z[d], d]
            missing = [atoms[i] for i in sq if atoms[i] not in registered]
            if len(missing) % 2:
                candidates.append((sq, missing))
        sq, missing = rng.choice(candidates)
        seen.add((len(missing), len(set(missing))))
        if len(missing) == 3 and len(set(missing)) == 1:
            i = next(i for i in sq if atoms[i] in registered)
            slots = sorted(names[u] for u in range(n) if atoms[u] == atoms[z[i]])
            ordinals[i] = slots.index(names[a[i]])
        elif len(missing) == 3:
            repeat = {j for j in missing if missing.count(j) == 2}
            for item in repeat or set(missing[:2]):
                extras.append(atoms.index(item))
        registered.update(missing)
    assert len(first) + len(extras) <= max(1, len(roots)) + 2 * len(unresolved) // 3
    if not local:
        seen.add("no loops")
    if internal:
        seen.add("seeded edges")
    if local:
        seen.add("loop")
    mapping = decode(
        left,
        a,
        h2,
        z2,
        {names[i] for i in passive},
        rename(partial(a, local), names),
        internal,
        root_flags,
        {i: names[i] for i in extras},
        ordinals,
    )
    assert mapping == dict(enumerate(names))
    return seen


def decode(first, a, h2, z2, passive, loop, internal, root_flags, seeds, ordinals):
    h = first[0]
    n = len(h)
    known = {}

    def install(i, j, left, right):
        queue = [(i, j)]
        for s, t in queue:
            if s in known:
                assert known[s] == t
                continue
            known[s] = t
            queue.extend((x[s], y[t]) for x, y in zip(left, right, strict=True))

    for i, j in root_flags.items():
        install(i, j, (h,), (h2,))
    for vertex in set(color := components(h2)):
        start = color.index(vertex)
        i = start
        stack = []
        while True:
            if loop[i] != i:
                if stack and stack[-1] == i:
                    stack.pop()
                else:
                    stack.append(loop[i])
            i = h2[i]
            if i == start:
                break
        assert not stack
    wm = list(loop)
    for i in internal:
        wm[known[i]] = known[a[i]]
    second = (h2, partial(z2, passive), mul(z2, wm, z2))
    atom2 = components(*second)
    known = {}
    for i, j in (root_flags | seeds).items():
        install(i, j, first, second)
    old = -1
    while len(known) > old:
        old = len(known)
        back = {v: u for u, v in known.items()}
        for i, j in list(known.items()):
            if i in ordinals:
                slots = [s for s in range(n) if atom2[s] == atom2[z2[j]]]
                install(a[i], slots[ordinals[i]], first, second)
            if z2[j] in back and a[back[z2[j]]] in known:
                install(a[i], z2[known[a[back[z2[j]]]]], first, second)
    return known


def main():
    rng = Random(145)
    seen = set()
    for copies in (1, 2):
        h, j, _ = fixture(copies)
        n = len(h)
        z = mul(inverse(h), j)
        bank = [
            [(0, 2), (5, 7), (8, 10)],
            [(0, 1), (4, 5), (8, 9)],
            [(0, 1), (4, 7), (9, 10)],
        ]
        l = perm(
            n,
            *[
                (x + 12 * u, y + 12 * u)
                for u in range(3 * copies)
                for x, y in bank[u % 3]
            ],
        )
        p = mul(h, l)
        w = mul(z, l, z)
        for _ in range(5):
            seen.update(check_chart(p, l, w, z, rng))
            seen.update(check_chart(p, w, l, mul(z, l, w), rng))
    for k in (1, 2, 3, 4, 6):
        n = 4 * k
        p = perm(n, list(range(n)))
        for _ in range(75):
            ids = rng.sample(range(n), n)
            reds = nc(sorted(ids[: 2 * k]), rng)
            blues = nc(sorted(ids[2 * k :]), rng)
            rng.shuffle(blues)
            l, w = perm(n, *reds), perm(n, *blues)
            z = perm(
                n,
                *(
                    pair
                    for left, right in zip(reds, blues, strict=True)
                    for pair in zip(left, right[:: rng.choice((-1, 1))], strict=True)
                ),
            )
            cols = crossings(p, l, w)
            if (
                cycles(mul(p, z, w)) != k + 1
                or rank(
                    v ^ (1 << oriented(l).index(tuple(sorted((z[i], z[j])))))
                    for v, (i, j) in zip(cols, oriented(w), strict=True)
                )
                < k
            ):
                continue
            seen.update(check_chart(p, l, w, z, rng, k <= 3))
    assert seen == {
        "loop",
        "no loops",
        "seeded edges",
        (1, 1),
        (3, 1),
        (3, 2),
        (3, 3),
    }, seen
    print(
        "Conditional column ranks, seed budgets and independently renamed decodings verified."
    )


if __name__ == "__main__":
    main()
