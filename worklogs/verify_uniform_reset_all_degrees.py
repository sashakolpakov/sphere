"""Check contraction and expansion of registered uniform-reset actions."""

from itertools import pairwise, permutations
from itertools import product as choices
from random import Random

from verify_three_phase_full_contour import cycles, product
from verify_uniform_reset_doubly_cubic import connected, reset_depth, set_cycle


def read_children(incoming):
    children = [[None, None] for _ in incoming]
    for target, slots in enumerate(incoming):
        for source, letter in slots:
            assert children[source][letter] is None
            children[source][letter] = target
    assert all(None not in pair for pair in children)
    return children


def is_plane(incoming):
    """Build both dart rotations directly from the ordered incoming slots."""
    n = len(incoming)
    w = [None] * (6 * n)
    z = w.copy()
    j = tuple(i + 3 if i % 6 < 3 else i - 3 for i in range(6 * n))
    for i, slots in enumerate(incoming):
        k = 6 * i
        set_cycle(w, [k, k + 1, k + 2])
        set_cycle(w, [k + 3, k + 5, k + 4])
        plus = [k + 5, *(6 * source + letter for source, letter in slots)]
        set_cycle(z, plus)
        set_cycle(z, [j[d] for d in reversed(plus)])
    t = product(j, w)
    jp = product(j, z)
    faces = len(cycles(product(z, t)))
    assert faces == len(cycles(product(w, jp)))
    assert connected(z, t) == connected(w, jp)
    return faces == n + 2 and connected(z, t)


def strong(children):
    reverse = [[] for _ in children]
    for source, pair in enumerate(children):
        for target in pair:
            reverse[target].append(source)
    for arrows in (children, reverse):
        todo = [0]
        seen = {0}
        while todo:
            source = todo.pop()
            for target in arrows[source]:
                if target not in seen:
                    seen.add(target)
                    todo.append(target)
        if len(seen) != len(children):
            return False
    return True


def common_order(incoming, children):
    """Contract the plus A-tree and read the surviving cross-edge names."""
    n = len(children)
    root = next(i for i, (a, _) in enumerate(children) if a == i)
    todo = [root]
    omega = []
    while todo:
        i = todo.pop()
        letter = incoming[i][0][1]
        assert all(e == letter for _, e in incoming[i])
        sources = [s for s, _ in incoming[i]]
        if letter == 1:
            omega.extend(sources)
        else:
            if i == root:
                assert sources[0] == root or sources[-1] == root
                sources.remove(root)
            todo.extend(reversed(sources))
    assert sorted(omega) == list(range(n))
    doubled = omega * 2
    for slots in incoming:
        sites = [s for s, _ in slots]
        start = omega.index(sites[0])
        assert doubled[start : start + len(sites)] == sites
    return omega


def adjacent_in_list(slots, first, second):
    return any(a[0] == first and b[0] == second for a, b in pairwise(slots))


def contractions(incoming):
    children = read_children(incoming)
    n = len(children)
    if n <= 2:
        return []
    omega = common_order(incoming, children)
    out = []
    for x, y in zip(omega, omega[1:] + omega[:1]):
        if children[x] != children[y]:
            continue
        a, b = children[x]
        if all(adjacent_in_list(incoming[t], x, y) for t in (a, b)):
            out.append((x, y))
    if not out:
        hubs = next(
            (
                (left, right)
                for left in range(n)
                for right in range(n)
                if all(a == left or b == right for a, b in children)
            ),
            None,
        )
        assert hubs is not None
        if all(len({p[e] for p in children}) > 1 for e in (0, 1)):
            assert all(
                len(slots) == 1 for i, slots in enumerate(incoming) if i not in hubs
            )
            known = set(hubs)
            while (
                new := {
                    i for i, (a, b) in enumerate(children) if a in known and b in known
                }
                - known
            ):
                known.update(new)
            assert len(known) == n
    return out


def contract(incoming, leaves, x, y):
    """Keep x, delete y and relabel densely. Concatenate in common order."""
    n = len(incoming)
    grouped = [[i, y] if i == x else [i] for i in range(n) if i != y]
    site = {s: q for q, group in enumerate(grouped) for s in group}
    smaller = []
    for group in grouped:
        aggregate = []
        for old in group:
            for source, letter in incoming[old]:
                if source != y:
                    aggregate.append((site[source], letter))
        smaller.append(aggregate)
    new_leaves = [[s for old in group for s in leaves[old]] for group in grouped]
    assert reset_depth(read_children(smaller)) is not None
    assert strong(read_children(smaller)) and is_plane(smaller)
    return smaller, new_leaves


def verify_streams(original, coarse, leaves):
    for t, coarse_slots in enumerate(coarse):
        stream = [
            (source, letter)
            for parent, letter in coarse_slots
            for source in leaves[parent]
        ]
        actual = [slot for target in leaves[t] for slot in original[target]]
        assert stream == actual


def run_chain(original, rng):
    high = original
    leaves = [[i] for i in range(len(high))]
    kinds = set()
    while pairs := contractions(high):
        x, y = rng.choice(pairs)
        a, b = read_children(high)[x]
        if a in (x, y) or b in (x, y):
            parent = a if a in (x, y) else b
            slots = high[parent]
            self_at_start = slots[0][0] == parent
            kinds.add(("A" if parent == a else "B", self_at_start))
        else:
            kinds.add(("regular", False))
        high, leaves = contract(high, leaves, x, y)
        verify_streams(original, high, leaves)
    return kinds


def possible_splits(incoming, rng):
    n = len(incoming)
    choices = []
    for old in range(n):
        copied = []
        for slots in incoming:
            row = []
            for s, e in slots:
                row.append((s, e))
                if s == old:
                    row.append((n, e))
            copied.append(row)
        for cut in range(1, len(copied[old])):
            candidate = copied.copy()
            candidate[old] = copied[old][:cut]
            candidate.append(copied[old][cut:])
            choices.append(candidate)
    rng.shuffle(choices)
    for candidate in choices:
        c = read_children(candidate)
        if strong(c) and is_plane(candidate):
            assert reset_depth(c) is not None
            yield candidate


def fixtures():
    # The direct A-root contraction moves its facial loop from one gap to
    # another. Its mirror, exchange of symbols, and their combination
    # cover both roots and both extreme positions for the self slot.
    orders = [[(0, 0), (1, 0), (3, 0)], [(2, 0)], [(0, 1), (1, 1)], [(3, 1), (2, 1)]]
    for flip in (False, True):
        for swap in (False, True):
            high = [
                [(s, int(e) ^ swap) for s, e in (reversed(row) if flip else row)]
                for row in orders
            ]
            yield high


def main():
    rng = Random(170229)
    kinds = set()
    for high in fixtures():
        assert strong(read_children(high)) and is_plane(high)
        kinds |= run_chain(high, rng)

    # Start at each planar two-state ordinal registration. Walk further by
    # local splits, and contract in unrelated orders. Check every stage
    # against the original (precontraction) streams.
    max_degree = 0
    for _ in range(10):
        for plus, minus in choices(permutations((0, 1)), repeat=2):
            high = [[(s, 0) for s in plus], [(s, 1) for s in minus]]
            for _ in range(13):
                candidate = next(possible_splits(high, rng), None)
                if candidate is None:
                    break
                high = candidate
                max_degree = max(max_degree, *(len(r) for r in high))
                kinds |= run_chain(high, rng)
    assert kinds == {
        ("regular", False),
        ("A", False),
        ("A", True),
        ("B", False),
        ("B", True),
    }
    assert max_degree >= 5
    print(
        "Verified both planar charts, both root-loop corners for both symbols, "
        "and exact ordered ancestor streams through arbitrary contraction chains."
    )


if __name__ == "__main__":
    main()
