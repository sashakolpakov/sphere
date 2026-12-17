"""Build the trivalent one-face family and verify its marked full symmetric page."""

from itertools import permutations

from verify_four_comparisons_for_paired_doublets import compose, cycles, from_cycles, inverse


def expanded_map(order):
    g = len(order)
    size = 4*g
    u = [-1]*size

    def pair(i, j):
        u[i], u[j] = j, i

    for i in range(g):
        pair(3*i, 3*i+2)
        pair(3*i+1, 3*g+order[i])
    remaining = list(range(size))
    vertices = []
    while len(remaining) > 3:
        first = len(u)
        u.extend((first+1, first))
        vertices.append([remaining[0], remaining[1], first])
        remaining = [first+1]+remaining[2:]
    vertices.append(remaining)
    first = len(u)
    u.extend([-1]*4)
    other = u[0]
    pair(0, first)
    pair(other, first+1)
    pair(first+2, first+3)
    vertices.extend(([first, first+1, first+2], [first+3]))
    t = from_cycles(len(u), vertices)
    x = compose(t, u)
    assert len(cycles(x)) == 1 and len(x) == 12*g-2
    return x, t, first+3


def insert(order):
    x, t, leaf = expanded_map(order)
    y = compose(x, t)
    sites = [leaf]
    for _ in range(len(x)-1):
        sites.append(x[sites[-1]])
    # New sheet 1 follows the old leaf at sheet 0.
    names = {v: j+int(j != 0) for j, v in enumerate(sites)}
    n = len(x)+1
    lifted_y = list(range(n))
    for v in sites:
        lifted_y[names[v]] = names[y[v]]
    successor = [(i+1) % n for i in range(n)]
    lifted_t = compose(inverse(successor), lifted_y)
    z = compose(inverse(lifted_t), compose(lifted_y, lifted_t))
    assert z == [0, n-1]+list(range(1, n-1))
    assert compose(successor, z) == [1, 0]+list(range(2, n))
    pivots = {}
    for i in range(n):
        row = (1 << i) ^ (1 << lifted_t[i]) ^ (1 << z[i])
        while row and row.bit_length() in pivots:
            row ^= pivots[row.bit_length()]
        if row:
            pivots[row.bit_length()] = row
    assert n-len(pivots) >= 2*len(order)
    return tuple(lifted_y), n-len(pivots)


if __name__ == '__main__':
    for g in range(1, 6):
        results = [insert(order) for order in permutations(range(g))]
        print(f"g={g}, degree={12*g-1}, distinct named extensions="
              f"{len({y for y, rank in results})}, minimum binary rank="
              f"{min(rank for y, rank in results)}")
