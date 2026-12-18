"""Check the three-slot realization directly in the six Schreier permutations."""

from collections import defaultdict
from itertools import combinations, product


def cycles(p):
    unseen = set(range(len(p)))
    result = []
    while unseen:
        x = next(iter(unseen))
        walk = []
        while x in unseen:
            unseen.remove(x)
            walk.append(x)
            x = p[x]
        result.append(walk)
    return result


def inverse(p):
    result = [0] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return result


def multiply(p, q):
    return [p[j] for j in q]


def rank_mod_two(rows):
    basis = {}
    for row in rows:
        while row:
            bit = row.bit_length()
            if bit not in basis:
                basis[bit] = row
                break
            row ^= basis[bit]
    return len(basis)


def filled_betti(perms):
    n = len(perms[0])
    rows = []
    for colour, p in enumerate(perms):
        for walk in cycles(p):
            rows.append(sum(1 << (colour * n + i) for i in walk))
    for s, t in combinations(range(len(perms)), 2):
        ret = multiply(inverse(perms[t]), perms[s])
        for walk in cycles(ret):
            rows.append(sum((1 << (s * n + i)) | (1 << (t * n + i)) for i in walk))
    return 2 * n + 1 - rank_mod_two(rows)


def rectangle_chart(path1, path2):
    """Use the cyclic order 1,...,k at the two middle comparison hubs."""
    k = len(path1)
    star = [(2, 0, i) for i in range(1, k + 1)]
    paths = {}
    for kind, order in ((1, path1), (3, path2)):
        edges = [(kind, i, j) for i, j in zip([0] + order[:-1], order)]
        paths[kind] = edges
    hub_rotations = {}
    for h in range(1, 5):
        kind = 1 if h < 3 else 3
        is_middle = h in (2, 3)
        for i in range(k + 1):
            path = [edge for edge in paths[kind] if i in edge[1:]]
            if not is_middle:
                order = path
            elif i == 0:
                first = path[0][2]
                order = star[::-1]
                order.insert(order.index(star[first - 1]) + 1, path[0])
            else:
                to_leaf = [edge for edge in path if 0 not in edge[1:]]
                to_leaf.sort(key=lambda e: ((e[1] + e[2] - i) - i) % k)
                order = [star[i - 1]] + to_leaf + [e for e in path if e not in to_leaf]
            hub_rotations[h, i] = order[::-1] if h == 3 else order

    port_pairs = defaultdict(list)
    internal = []
    edge = 0
    for (h, i), order in hub_rotations.items():
        d = len(order)
        if d <= 3:
            trees = [order + [None] * (3 - d)]
        else:
            trees = [[order[0], order[1], 0]]
            trees.extend([[j - 1, order[j + 1], j] for j in range(1, d - 3)])
            trees.append([d - 4, order[-2], order[-1]])
        joints = defaultdict(list)
        for ports in trees:
            for index, port in enumerate(ports):
                slot = 3 * edge + index
                if isinstance(port, tuple):
                    port_pairs[1, h, port].append(slot)
                    port_pairs[-1, i, port].append(slot)
                elif port is not None:
                    joints[port].append(slot)
            edge += 1
        internal.extend(joints.values())
    half = 3 * edge
    n = 2 * half
    q = list(range(n))
    for (sign, _, _), (i, j) in port_pairs.items():
        offset = half if sign == -1 else 0
        q[offset + i], q[offset + j] = offset + j, offset + i
    for i, j in internal:
        for offset in (0, half):
            q[offset + i], q[offset + j] = offset + j, offset + i
    p = [s - s % 3 + (s % 3 + (1 if s < half else -1)) % 3 for s in range(n)]
    c = [(s + half) % n for s in range(n)]
    assert n + 2 * (k + 5) == len(cycles(q)) + len(cycles(p)) + len(cycles(multiply(q, p)))
    a, b = multiply(c, q), multiply(c, p)
    assert all(len(v) == 3 for v in cycles(multiply(b, c)))
    assert filled_betti([a, b, c]) == 0
    return edge


def boundary_path(k, choices):
    remaining = list(range(2, k + 1))
    out = [1]
    for bit in choices:
        out.append(remaining.pop(0 if bit == 0 else -1))
    return out + remaining


if __name__ == "__main__":
    checked = 0
    for k in range(2, 8):
        orders = [boundary_path(k, bits) for bits in product(range(2), repeat=k - 2)]
        assert len({tuple(o) for o in orders}) == 2 ** (k - 2)
        for path in orders:
            assert rectangle_chart(orders[0], path) <= 6 * k + 4
            checked += 1
    print(f"Checked all hexagon sheets, planar links and native binary filling for {checked} programs.")
