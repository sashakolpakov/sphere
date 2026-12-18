"""Check compressed V-cycles on registrations with both types of empty arc."""

from verify_cubic_leaf_registrations import first
from verify_perfect_matching_cubic_mother import (
    add_leaf, after, complete, components, inverse, white,
)


def cyclic_order(perm, start):
    result = [start]
    while perm[result[-1]] != start:
        result.append(perm[result[-1]])
    return result


def cycle_list(perm):
    return [cyclic_order(perm, min(part)) for part in components(perm)]


def check(old_u, old_v, shift):
    m = len(old_u)
    u, v = complete(old_u, old_v)
    left, right = cycle_list(old_u), cycle_list(old_v)
    r, s = len(left), len(right)
    h = m + r
    # Both coronas are based on the same abstract old tree. Move their
    # distinguished leaf slots independently before registering their cores.
    alpha = [(i+shift) % r for i in range(r)]
    beta = [(i+shift) % s for i in range(s)]
    source, dest = list(range(m)), list(range(m))
    t = [-1] * len(u)
    for i, star in enumerate(left):
        b = m+i
        choice = star[(i+shift) % len(star)] if (i+shift) % 2 else b
        if choice < m:
            source[choice] = b
        t[choice] = m + alpha[i]
    pieces, targets = [], []
    for i in range(s):
        a = h+i
        star = cyclic_order(v, a)[1:]
        cut = (i + shift) % (len(star)+1)
        q = star[cut-1] if cut else a
        if q < m:
            dest[q] = a
        pieces.append((star[:cut], star[cut:]))
        targets.append(q)
    for i, j in enumerate(beta):
        t[h+i] = targets[j]
    for x, z in zip(source, dest):
        assert t[x] == -1
        t[x] = z
    assert sorted(t) == list(range(len(t)))
    assert white(u, v, t)

    f = first(t, h)
    g = first(after(v, t), h)
    delta = after(g, inverse(f))
    predicted = list(range(h))
    mixed = 0
    for block in cycle_list(beta):
        strands = [[z for i in order for z in pieces[i][kind]]
                   for kind, order in ((0, reversed(block)), (1, block))]
        mixed += all(strands)
        for strand in strands:
            for x, y in zip(strand, strand[1:]+strand[:1]):
                predicted[x] = y
    assert predicted == delta
    blocks = len(components(u[:h], delta))
    strand_count = len(components(delta[:m]))
    b = mixed - blocks + 1
    g = m - r - strand_count + blocks
    assert min(g, b) >= 0
    assert g+b == s-len(components(beta))


if __name__ == '__main__':
    u, v = [0], [0]
    for side, location in ((0, 0), (1, 1), (0, 1), (1, 3), (1, 3),
                           (0, 4), (1, 0), (0, 7), (0, 7)):
        if side:
            v, u = add_leaf(v, u, location)
        else:
            u, v = add_leaf(u, v, location)
    for shift in range(8):
        check(u, v, shift)
        check(v, u, shift)
    print('Verified both directions of strand concatenation and the exact rank split.')
