"""Check the common signed relator directly in the b,r Schreier table."""

from collections import Counter

from verify_modular_corner_returns import cycles
from verify_pairing_triples_in_the_modular_count import word_class
from verify_phase_port_cyclic_repair import cyclic_reduce


def words(b_shift, root, charges, steps):
    back = [0] * len(root)
    for i, j in enumerate(root):
        back[j] = i
    ends, weights = [], []
    for i in range(len(root)):
        path = []
        for step in steps:
            if step == 'r':
                path.append(charges[i])
                i = root[i]
            elif step == 'R':
                i = back[i]
                path.append(-charges[i])
            elif step == 'b':
                i = (i + b_shift) % len(root)
            else:
                assert step == 'B'
                i = (i - b_shift) % len(root)
        ends.append(i)
        weights.append(path)
    return Counter(word_class(tuple(cyclic_reduce(x for i in row for x in weights[i])))
                   for row in cycles(ends))


def check(j):
    k = 6*j + 1
    n = 17*k
    clock = (n + 1)//3
    active = {i for i in range(n) if i % 17 in (0, 2)}
    other = [i for i in range(n) if i not in active]
    root = list(range(n))
    for index, i in enumerate(other):
        root[i] = other[(index + (len(other)+1)//2) % len(other)]

    order = []
    packet = 0
    for _ in range(k):
        order.extend((17*packet, 17*packet + 2))
        packet = (packet - j) % k
    assert set(order) == active
    weights = [0] * n
    next_label = 1
    for i in range(0, len(order)-3, 4):
        for a, b in ((order[i], order[i+2]), (order[i+1], order[i+3])):
            root[a], root[b] = b, a
            weights[a], weights[b] = next_label, -next_label
            next_label += 1

    # Successive steps are written from left to right.
    c_rows = words(clock, root, weights, 'rB')
    a_rows = words(clock, root, weights, 'bbbRB')
    e_rows = words(clock, root, weights, 'rrBBB')
    assert set(e_rows) == {()}
    assert sum(a_rows.values()) == 1
    assert c_rows.pop(()) == 2*k
    assert c_rows == a_rows
    relator = next(iter(a_rows))
    assert Counter(relator) == Counter(x for x in weights if x)


if __name__ == '__main__':
    for j in (1, 2, 3):
        check(j)
    print('The native a and C returns give the same signed quadratic word.')
