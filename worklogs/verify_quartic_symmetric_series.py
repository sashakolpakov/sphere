"""Check the based first returns and recover the independent quartic coset choices."""

from itertools import product

from verify_neutral_schreier_rows import cyclically_reduce, inverse as reverse_word, reduce_word, substitute
from verify_ribbon_obstruction_for_one_short_return import compose, inverse, orbits


SEED = ((1, 2, 3, 0, 4, 5, 6), (3, 4, 5, 6, 2, 0, 1))
CLOCK = (1, 2, 3, 4, 5, 6, 7, 0)
PADS = (
    (0, 2, 1, 7, 4, 6, 5, 3),
    (0, 5, 3, 2, 4, 1, 7, 6),
    (0, 5, 7, 6, 4, 1, 3, 2),
    (0, 6, 5, 7, 4, 2, 1, 3),
)


def native_word(a, t):
    return compose(t, compose(a, compose(inverse(t), compose(a, t))))


def cycle_at(p, root):
    cycle = [root]
    while p[cycle[-1]] != root:
        cycle.append(p[cycle[-1]])
    return cycle


def check_filling(a, t):
    # All but the arrow of T entering zero form a Schreier tree.
    n = len(t)
    assert len(cycle_at(t, 0)) == n
    back = inverse(t)
    rows = []
    for word in ((1,), (2, 1, -2, 1, 2)):
        unseen = set(range(n))
        while unseen:
            i = root = min(unseen)
            letters = []
            while True:
                unseen.remove(i)
                for symbol in word:
                    if symbol == 1:
                        letters.append(i + 1)
                        i = a[i]
                    elif symbol == 2:
                        i = t[i]
                        if i == 0:
                            letters.append(n + 1)
                    else:
                        if i == 0:
                            letters.append(-(n + 1))
                        i = back[i]
                if i == root:
                    break
            rows.append(cyclically_reduce(reduce_word(letters)))
    for _ in range(n + 1):
        pivots = [(len(row), j, k) for j, row in enumerate(rows)
                  for k, letter in enumerate(row) if row.count(letter) + row.count(-letter) == 1]
        assert pivots, "no defining relation left for the next Tietze elimination"
        _, j, k = min(pivots)
        row = rows.pop(j)
        replacement = reverse_word(row[k+1:] + row[:k])
        rows = [cyclically_reduce(substitute(other, row[k], replacement)) for other in rows]
    assert all(not row for row in rows)


def extend(a, t, old_port, pad):
    offset = len(t)
    a = a + tuple(offset + x for x in pad)
    t = t + tuple(offset + x for x in CLOCK)
    swap = list(range(len(t)))
    swap[old_port], swap[offset] = offset, old_port
    w = native_word(a, t)
    assert a[old_port] == old_port and a[offset] == offset
    assert len(cycle_at(w, old_port)) == len(cycle_at(w, offset)) == 2
    new_t = compose(swap, t)
    assert native_word(a, new_t) == compose(swap, w)
    return a, new_t, offset + 4


def check_series(choices):
    a, t = SEED
    port = 5
    for choice in choices:
        a, t, port = extend(a, t, port, PADS[choice])
    n = len(a)
    order = cycle_at(t, 5)
    assert len(order) == n
    name = {sheet: i for i, sheet in enumerate(order)}
    aa = tuple(name[a[i]] for i in order)
    a_squared = compose(aa, aa)
    assert [(i, a_squared[i]) for i in range(n) if a_squared[i] > i] == [(1, 6), (2, 4)]
    shift = tuple(range(1, n)) + (0,)
    moved = compose(shift, compose(a_squared, inverse(shift)))
    three = compose(compose(moved, a_squared), compose(moved, a_squared))
    assert {i for i in range(n) if i != three[i]} == {2, 4, 7 % n}
    assert all(len(part) in (1, 2, 4) for part in orbits(range(n), native_word(a, t)))
    for j, choice in enumerate(choices):
        left = list(range(7 + 4*j, 11 + 4*j))
        right = list(range(n - 4*j - 4, n - 4*j))
        slot = left + right
        assert tuple(slot.index(aa[i]) for i in slot) == PADS[choice]
    if len(choices) <= 2:
        check_filling(a, t)


if __name__ == "__main__":
    check_filling(*SEED)
    for pad in PADS:
        check_filling(pad, CLOCK)
    for k in range(5):
        for choices in product(range(4), repeat=k):
            check_series(choices)
    print("Five seed presentations eliminated; 341 series records decoded; all joins through depth two eliminated directly.")
