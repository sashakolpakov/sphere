"""Check both cap systems on the native private-sector order for a split exterior."""

from itertools import permutations

from cut_registered_corner_ribbon import cut_normal_ribbon
from verify_two_list_private_packet_addresses import check as check_sectors


def check(order):
    m = len(order)
    n = 4 * m + 1
    sigma, theta = list(range(n)), list(range(n))
    for i, j in enumerate(order):
        a, b = 2 * i + 1, 2 * (m + j) + 1
        sigma[a], sigma[b] = b, a
        theta[a], theta[a + 1] = a + 1, a

    # At an even height, the unit gets a second oppositely ordered lane.
    rim = []
    for j in reversed(range(n)):
        tagged = not j % 2 and j < n - 1
        rim.extend([("B", j), ("b", j)] if tagged else [("B", j)])
        rim.append(("f", j))
        rim.extend([("s", j), ("S", j)] if tagged else [("S", j)])
        rim.append(("g", theta[j]))

    sectors = [rim] + [[("F", j), ("G", j)] for j in range(n)]
    number = {name: i for i, name in enumerate(v for disk in sectors for v in disk)}
    rotation = [0] * len(number)
    for disk in sectors:
        for a, b in zip(disk, disk[1:] + disk[:1]):
            rotation[number[a]] = number[b]
    partner = [None] * len(number)

    def pair(v, w):
        a, b = number[v], number[w]
        assert partner[a] is None and partner[b] is None
        partner[a], partner[b] = b, a

    for j in range(n):
        pair(("S", j), ("B", sigma[j]))
        pair(("f", j), ("F", j))
        pair(("G", j), ("g", j))
        if not j % 2 and j < n - 1:
            pair(("s", j), ("b", j))

    curves = []
    for i, j in enumerate(order):
        e, o = 2 * i, 2 * i + 1
        h, v = 2 * (m + j), 2 * (m + j) + 1
        curves.append([("S", e), ("B", o), ("S", h), ("g", v),
                       ("F", v), ("B", v), ("f", o), ("G", o)])
    curves.extend([[("s", 2 * i)] for i in range(2 * m)])
    signs = tuple(1 if d < t else -1 for d, t in enumerate(partner))
    cut_normal_ribbon(rotation, partner, signs, [
        tuple(number[port] for port in curve) for curve in curves
    ])


if __name__ == "__main__":
    check_sectors()
    runs = 0
    for m in range(1, 8):
        for order in permutations(range(m)):
            check(order)
            runs += 1
    print(f"Checked the native sector return and simultaneous turns for {runs} orders.")
