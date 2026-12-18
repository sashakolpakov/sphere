"""Check native two-sheet port switches and decode the old labelled chain."""

from verify_quartic_symmetric_series import PADS, SEED, compose, extend, inverse, native_word


def make_chain(choices):
    a, t = SEED
    port = 5
    for choice in choices:
        a, t, port = extend(a, t, port, PADS[choice])
    return a, t


def get_link(a, t, root):
    """Follow alternate known lane and port steps from the distinguished head."""
    back = inverse(t)
    d = compose(back, compose(a, t))
    marks = {i for i in range(len(a)) if a[i] != i and a[a[i]] == i and d[i] == i}
    source = {back[i] for i in marks}
    destination = {}
    for head in marks:
        i = head
        while True:
            # The initial conjugate may use cut arrows; its retained D-step is known.
            tail = a[d[i]]
            if tail in source:
                destination[head] = tail
                break
            i = t[tail]
    origins = {tail: head for head, tail in destination.items()}
    circle = []
    head = root
    while True:
        # Store left and right incident lane ends at alternating head and tail ports.
        circle.append((a[head], head))
        tail = destination[head]
        circle.append((tail, d[tail]))
        head = a[origins[d[tail]]]
        if head == root:
            break
    assert len(circle) == len(marks)
    assert set().union(*(set(c) for c in circle[::2])) == marks
    assert set().union(*(set(c) for c in circle[1::2])) == source
    return circle


def matched_intervals(start, length, salt):
    """Build a noncrossing matching recursively using different first-chord spans."""
    if length == 0:
        return []
    inside = 2 * (salt % (length // 2))
    other = start + inside + 1
    return ([(start, other)]
            + matched_intervals(start + 1, inside, salt // 2 + 1)
            + matched_intervals(other + 1, length - inside - 2, salt + 5))


def check_switch(choices, salt):
    k = len(choices)
    a, t = make_chain(choices)
    root = len(SEED[0]) + 3
    circle = get_link(a, t, root)
    matching = matched_intervals(0, 2*k, salt)
    new_t = list(t)
    for left, right in matching:
        h, s = (left, right) if left % 2 == 0 else (right, left)
        new_t[circle[s][0]] = circle[h][1]
        new_t[circle[s][1]] = circle[h][0]
    new_t = tuple(new_t)
    assert len(set(new_t)) == len(t)
    assert get_link(a, new_t, root) == circle
    new_w = native_word(a, new_t)
    marked = set().union(*(set(c) for c in circle[::2]))
    remaining = set(marked)
    rows = 0
    while remaining:
        i = first = next(iter(remaining))
        while True:
            remaining.discard(i)
            i = new_w[i]
            if i == first:
                break
        rows += 1
    assert rows == k + 1
    # Reinsert the standard pairing in link coordinates, using a fixed reference.
    reference_a, reference_t = make_chain((0,) * k)
    reference = get_link(reference_a, reference_t, root)
    names = {i: j for p, q in zip(reference, circle) for i, j in zip(p, q)}
    restored = list(new_t)
    for left, right in reference[1::2]:
        for tail in (left, right):
            restored[names[tail]] = names[reference_t[tail]]
    assert tuple(restored) == t


if __name__ == "__main__":
    for choices in [(0,), (3, 0), (0, 3, 3, 0, 3), (3, 0, 3) * 7]:
        for salt in [0, 1, 17, 8881]:
            check_switch(choices, salt)
    print("Native row counts and link-based reconstruction agree through 21 two-sheet ports.")
