"""Read each based transverse co-core from the two sides of its band."""

from itertools import permutations

from verify_dynamic_portal_packets import actual_rim, inverse, multiply, rotate_to


def evaluate(word, images):
    return multiply(*(images[x] if x > 0 else inverse(images[-x]) for x in word))


def actual_dual(outer):
    used = set()
    relations = {}

    def band_image(kind, label):
        if kind == "a" and label in used:
            return relations[label]
        return (label,) if kind == "b" and label in used else ()

    for i in range(1, len(outer) + 1):
        rim = rotate_to(actual_rim(outer, used, True), (0, "a", i))
        factors = []
        for side, kind, label in rim[: rim.index((1, "a", i))]:
            word = band_image(kind, label)
            factors.append(inverse(word) if side else word)
        relations[i] = multiply(*factors)
        used.add(i)

    rim = rotate_to(actual_rim(outer, used, True), (0, "g", 0))
    prefixes = {}
    prefix = ()
    for side, kind, label in rim:
        if kind == "g":
            continue
        word = band_image(kind, label)
        after = multiply(prefix, inverse(word) if side else word)
        prefixes[side, kind, label] = after if side else prefix
        prefix = after
    assert not prefix
    active = {}
    neutral = {}
    for side, kind, label in prefixes:
        if side:
            continue
        word = multiply(prefixes[0, kind, label], inverse(prefixes[1, kind, label]))
        if kind == "a":
            active[label] = inverse(word)
        else:
            neutral[label] = word
    return active, neutral


def check_cartesian(outer, filtered):
    """Price the actual reduced words against independent frontier displacements."""
    children = {}

    def build(seq):
        if not seq:
            return None
        v = min(seq)
        pivot = seq.index(v)
        children[v] = build(seq[:pivot]), build(seq[pivot + 1 :])
        return v

    root = build(outer)
    images = {}
    for v, (left, right) in children.items():
        images[v] = multiply((-right,) if right else (), (v,), (-left,) if left else ())
    h = len(outer)
    value = 2 * sum(map(len, images.values())) + sum(
        len(evaluate(word, images)) for word in filtered.values()
    )
    assert sum(map(len, images.values())) == 2 * h - 1
    left_root = children[root][0]
    assert evaluate(filtered[0], images) == multiply(
        (root,), (-left_root,) if left_root else ()
    )
    frontier = [root]
    passed = leftward = 0
    for i in range(1, h):
        slot = frontier.index(i)
        left, right = children[i]
        frontier[slot : slot + 1] = [v for v in (left, right) if v is not None]
        seam = slot + (left is not None)
        target = frontier.index(i + 1)
        child = children[i + 1][0]
        if target >= seam:
            between = frontier[seam:target]
            expected = inverse(multiply((child,) if child else (), reversed(between)))
        else:
            between = frontier[target + 1 : seam]
            expected = multiply(reversed(between), (i + 1,), (-child,) if child else ())
            leftward += 1
        assert evaluate(filtered[i], images) == expected
        passed += len(between)
    left_children = sum(left is not None for left, _ in children.values())
    assert value == 4 * h - 1 + left_children + leftward + passed


def check_conjugate_equation(outer, filtered):
    """Read the product and its commutator coefficients in the same basis."""
    h = len(outer)
    positions = {label: index for index, label in enumerate(outer)}
    suffix = {h + 1: ()}
    for i in range(h, 0, -1):
        suffix[i] = multiply(filtered[i], suffix[i + 1])
    # In these coordinates the positively oriented active word A_i is -i.
    product = tuple(-label for label in outer)
    conjugates = [
        multiply(inverse(suffix[i]), (-i,), suffix[i]) for i in range(1, h + 1)
    ]
    assert multiply(*conjugates) == product
    assert filtered[0] == inverse(multiply(suffix[1], product))
    for i in range(1, h):
        for j in range(i + 1, h + 1):
            q_ij = suffix[i].count(-j) - suffix[i].count(j)
            q_ji = suffix[j].count(-i) - suffix[j].count(i)
            assert q_ji - q_ij == (positions[j] < positions[i])


def check(outer):
    h = len(outer)
    pos = {x: j for j, x in enumerate(outer)}
    active, neutral = actual_dual(outer)
    cuts = {0: (h,), h + 1: ()}
    for i in outer:
        cuts[i] = multiply(
            *((j, 1 - j) if j > 1 else (1,) for j in range(h, i, -1) if pos[j] < pos[i])
        )
        own = (i, 1 - i) if i > 1 else (1,)
        assert active[i] == multiply(cuts[i], own, inverse(cuts[i]))
    for i in range(h + 1):
        assert neutral[i] == multiply(cuts[i], inverse(cuts[i + 1]))
    filtered = {0: tuple(reversed(outer[pos[1] :])), h: ()}
    for i in range(1, h):
        lo, hi = sorted((pos[i], pos[i + 1]))
        mid = tuple(j for j in reversed(outer[lo + 1 : hi]) if j > i + 1)
        filtered[i] = inverse(mid) if pos[i] < pos[i + 1] else (*mid, i + 1)
    for i, word in filtered.items():
        assert evaluate(word, active) == neutral[i]
    check_cartesian(outer, filtered)
    check_conjugate_equation(outer, filtered)
    mass = 2 * h + sum(map(len, filtered.values()))

    suffix = list(outer)
    for i in range(1, h + 1):
        if suffix[0] == i:
            suffix.pop(0)
        elif suffix[-1] == i:
            suffix.pop()
        else:
            return None
    active_in_partial = {}
    for i in range(1, h + 1):
        after = inverse((i + 1,)) if i < h else ()
        active_in_partial[i] = (
            multiply(after, (i,))
            if pos[i] == min(pos[j] for j in range(i, h + 1))
            else multiply((i,), after)
        )
    optimized = 2 * sum(map(len, active_in_partial.values())) + sum(
        len(evaluate(w, active_in_partial)) for w in filtered.values()
    )
    assert optimized <= 6 * h
    return mass, optimized


def main():
    cases = deque_cases = 0
    for h in range(1, 7):
        for outer in permutations(range(1, h + 1)):
            result = check(outer)
            cases += 1
            deque_cases += result is not None
    print(f"{cases} one-face traces; {deque_cases} endpoint-deletion orders")
    for h in (16, 32, 64):
        outer = (*range(1, h + 1, 2), *range(h, 0, -2))
        original, optimized = check(outer)
        print(f"h={h}: active basis {original}, residual product basis {optimized}")


if __name__ == "__main__":
    main()
