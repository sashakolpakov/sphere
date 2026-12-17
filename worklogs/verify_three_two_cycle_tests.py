"""Compare the two-cycle distance and the transfer with direct checks."""
from itertools import combinations, permutations, product

from verify_growing_common_power_roots import boundary_euler, compose, connected, cycles, relative
from verify_symmetric_generating_retained_pair import extend
from verify_transversal_conjugate_neighbourhoods import trial


def failed(row, pairs):
    return [p for p in pairs if all(row[i] not in p for i in p)]


def formula(row, pairs):
    bad = failed(row, pairs)
    cycle_masks = set()
    for size in range(2, len(bad) + 1):
        for path in permutations(range(len(bad)), size):
            if path[0] != min(path):
                continue
            if all(any(row[i] in bad[q] for i in bad[p]) for p, q in zip(path, path[1:] + path[:1])):
                cycle_masks.add(sum(1 << p for p in path))
    packing = {0: 0}
    for mask in cycle_masks:
        for used, count in list(packing.items()):
            if not mask & used:
                packing[mask | used] = max(packing.get(mask | used, 0), count + 1)
    return len(bad) - max(packing.values())


def check_formula(n):
    rows = tuple(permutations(range(n)))
    switches = tuple(combinations(range(n), 2))
    count = 0
    for number in range(n // 2 + 1):
        pairs = [(2 * i, 2 * i + 1) for i in range(number)]
        queue = [row for row in rows if not failed(row, pairs)]
        cost = dict.fromkeys(queue, 0)
        for row in queue:
            for i, j in switches:
                new = list(row)
                new[i], new[j] = new[j], new[i]
                other = tuple(new)
                if other not in cost:
                    cost[other] = cost[row] + 1
                    queue.append(other)
        for row in rows:
            assert formula(row, pairs) == cost[row]
        count += len(rows)
    return count


def transfer(a, b, x, repetitions):
    n = len(x)
    first, second = (1, 0, 3, 2), (2, 3, 0, 1)
    partners = [word for word in (second, first, tuple(range(4))) for _ in range(repetitions)]
    rows = [list(row) for row in (a, b, x)]
    starts = [0]
    for word in partners:
        start = len(rows[0])
        starts.append(start)
        for row, tail in zip(rows, (first, second, word)):
            row.extend(start + i for i in tail)
    link = list(range(len(rows[0])))
    for i, j in zip(starts, starts[1:] + starts[:1]):
        link[i] = j
    aa, bb, xx = (compose(tuple(link), tuple(row)) for row in rows)
    identity = tuple(range(len(xx)))
    assert connected(aa, bb) and boundary_euler((identity, aa, bb)) == 2
    assert trial(a, b, x) == trial(aa, bb, xx)
    big_a, big_b, _ = extend(aa, bb)
    h = len(big_a) - len(aa)
    big_x = xx + tuple(range(len(xx), len(xx) + h))
    assert trial(a, b, x) == trial(big_a, big_b, big_x)
    banks = (((identity, aa, bb), xx, 0), ((tuple(range(len(big_x))), big_a, big_b), big_x, 2 * h))
    for bank, (i, j, slots) in enumerate(((0, 1, (2, 3)), (0, 2, (1, 3)), (1, 2, (1, 2)))):
        start = n + 4 * bank * repetitions
        pairs = [tuple(start + 4 * r + s for s in slots) for r in range(repetitions)]
        for anchor, partner, loss in banks:
            delta, row = relative(anchor[i], anchor[j]), relative(anchor[i], partner)
            union = set().union(*pairs)
            retained = [p for p in pairs if delta[p[0]] == p[1] and delta[p[1]] == p[0]
                        and not any(row[s] in union for s in p)]
            assert len(retained) >= repetitions - loss
            assert not any(row[s] in set().union(*retained) for p in retained for s in p)


if __name__ == "__main__":
    for n in range(1, 8):
        print("degree", n, "distance comparisons", check_formula(n), flush=True)
    checked = 0
    for n in range(1, 4):
        rows = tuple(permutations(range(n)))
        for a, b in product(rows, repeat=2):
            if connected(a, b) and boundary_euler((rows[0], a, b)) == 2:
                for x in rows:
                    transfer(a, b, x, 1)
                    checked += 1
    print("original partners checked with and without promotion", checked, flush=True)
