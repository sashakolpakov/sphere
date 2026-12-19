"""Check the two rotations, higher-block quotient and signed inverse."""

from collections import Counter
from itertools import product as choices

from verify_three_phase_full_contour import cycles, inverse, product


def set_cycle(rotation, darts):
    for source, target in zip(darts, darts[1:] + darts[:1]):
        rotation[source] = target


def connected(p, q):
    reached = {0}
    todo = [0]
    while todo:
        dart = todo.pop()
        for target in (p[dart], q[dart]):
            if target not in reached:
                reached.add(target)
                todo.append(target)
    return len(reached) == len(p)


def plane(children, signs):
    n = len(children)
    incoming = [[] for _ in children]
    w = [None] * (6 * n)
    j = tuple(i + 3 if i % 6 < 3 else i - 3 for i in range(6 * n))
    z = w.copy()
    for i, pair in enumerate(children):
        base = 6 * i
        set_cycle(w, [base, base + 1, base + 2])
        set_cycle(w, [base + 3, base + 5, base + 4])
        for slot, target in enumerate(pair):
            incoming[target].append(base + slot)
    for i, slots in enumerate(incoming):
        assert len(slots) == 2
        row = [6 * i + 5, *(reversed(slots) if signs[i] else slots)]
        set_cycle(z, row)
        set_cycle(z, [j[d] for d in reversed(row)])
    jp = product(j, z)
    t = product(j, w)
    assert tuple(inverse(jp)) == jp and tuple(inverse(t)) == t
    assert connected(w, jp) == connected(z, t)
    faces = len(cycles(product(z, t)))
    assert faces == len(cycles(product(w, jp)))
    return connected(w, jp) and faces == n + 2


def reset_depth(children):
    classes = list(range(len(children)))
    depth = 0
    while len(set(classes)) > 1:
        keys = [(classes[a], classes[b]) for a, b in children]
        if len(set(keys)) == len(set(classes)):
            return None
        labels = {key: i for i, key in enumerate(sorted(set(keys)))}
        classes = [labels[key] for key in keys]
        depth += 1
    return depth


def register(d):
    n = 1 << d
    return [((2 * i) % n, (2 * i + 1) % n) for i in range(n)]


def check_inverse(d, children):
    n = len(children)
    mask = n - 1
    signed = [
        [
            sum(
                (u & ((1 << overlap) - 1)) == (v >> (d - overlap))
                for overlap in range(1, d + 1)
            )
            - 1
            for v in range(n)
        ]
        for u in range(n)
    ]
    assert max(map(max, signed)) == d - 1
    for u, (a, b) in enumerate(children):
        assert all(
            signed[u][v] - signed[a][v] - signed[b][v] == (u == v) for v in range(n)
        )
        assert a == ((u & mask) << 1) & mask
    if d >= 2:
        assert 8 * sum(row.count(-1) for row in signed) >= n * n + 8 * n


def longer_memory_lift():
    # Split the two input slots of base target 01 by copy index.
    # At every other target split by the first bit of the old source.
    children = []
    for source, pair in enumerate(register(2)):
        for lane in (0, 1):
            children.append(
                tuple(
                    2 * target + (lane if target == 1 else source >> 1)
                    for target in pair
                )
            )
    return children


def main():
    counts = []
    for d in range(8):
        children = register(d)
        n = len(children)
        assert reset_depth(children) == d
        assert plane(children, [False] * n)
        if d:
            check_inverse(d, children)
            lower = register(d - 1)
            assert all(
                children[2 * q + s] == (2 * lower[q][s], 2 * lower[q][s] + 1)
                for q in range(len(lower))
                for s in (0, 1)
            )
        if d <= 3:
            accepted = sum(
                plane(children, signs) for signs in choices((False, True), repeat=n)
            )
            counts.append(accepted)
    assert counts == [2, 4, 4, 4]

    lifted = longer_memory_lift()
    assert reset_depth(lifted) == 4
    assert Counter(t for pair in lifted for t in pair) == dict.fromkeys(range(8), 2)
    assert not any(
        plane(lifted, signs) for signs in choices((False, True), repeat=len(lifted))
    )
    print(
        "Verified both rotations through 128 states, four indexed rotations "
        "at degrees 2, 4 and 8, and an excluded balanced four-step-reset lift."
    )


if __name__ == "__main__":
    main()
