"""Relative binary rows for two matched stations of the triangular height table."""

from collections import Counter
from itertools import permutations, product


def opposite_ports(station_matching):
    """Three signed slots per row and one matching of consecutive row corners."""
    size = 3 * len(station_matching)
    partner = [-1] * (6 * size)
    for letter in range(size):
        station, role = divmod(letter, 3)
        b = 3 * station_matching[station] + 1 - role if role < 2 else letter
        row = ((letter, 0), ((letter + 1) % size, 1), ((b + 1) % size, 0))
        for slot, (old, sign) in enumerate(row):
            nxt = (slot + 1) % 3
            new, new_sign = row[nxt]
            a = 6 * old + 3 * (1 - sign) + slot
            c = 6 * new + 3 * new_sign + nxt
            assert a != c and partner[a] == partner[c] == -1
            partner[a], partner[c] = c, a
    return partner


def pair_with_exposed_transitions():
    # The layout 0,1,2,3 pairs 0 with 2. All four chronological transitions
    # incident with those two stations leave the pair, exposing its eight ends.
    partner = opposite_ports([2, 3, 0, 1])
    selected = [6 * i + k for i in (0, 1, 2, 6, 7, 8) for k in range(6)]
    rename = {dart: j for j, dart in enumerate(selected)}
    return [rename.get(partner[dart], -1) for dart in selected]


def relative_rows(partner, gluings):
    seam = [-1] * len(partner)
    for i, ports in enumerate(gluings):
        for slot, other in enumerate(ports):
            a, b = 6 * i + slot, 6 * i + 3 + other
            seam[a], seam[b] = b, a
    ends = [a for a, b in enumerate(partner) if b == -1]
    seen = set()

    def paths(starts):
        result = []
        for a in starts:
            if a in seen:
                continue
            value = 0
            while a != -1 and a not in seen:
                value ^= 1 << (a // 6)
                seen.update((a, seam[a]))
                a = partner[seam[a]]
            result.append(value)
        return result

    open_paths = paths(ends)
    circuits = paths(range(len(partner)))
    assert len(seen) == len(partner) and len(open_paths) == 4
    return circuits, open_paths


def rank(rows):
    pivots = {}
    for word in rows:
        while word:
            highest = word.bit_length() - 1
            if highest not in pivots:
                pivots[highest] = word
                break
            word ^= pivots[highest]
    return len(pivots)


def main():
    partner = pair_with_exposed_transitions()
    histogram = Counter()
    for gluings in product(permutations(range(3)), repeat=6):
        internal, paths = relative_rows(partner, gluings)
        layer = rank(internal + paths)
        if layer < 6:
            histogram[('miss', 6 - layer)] += 1
            continue
        base = rank(internal)
        live = [path for path in paths if rank(internal + [path]) > base]
        assert base + len(live) == rank(internal + live) == 6
        histogram[('pass', base, len(live))] += 1
    assert histogram == {('miss', 1): 7392, ('miss', 2): 23568,
                         ('miss', 3): 13392, ('miss', 4): 1856,
                         ('pass', 2, 4): 320, ('pass', 3, 3): 128}
    print(dict(sorted(histogram.items())))


if __name__ == '__main__':
    main()
