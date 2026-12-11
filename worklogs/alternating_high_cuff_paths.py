"""Two oriented physical spanning paths of the alternating high/low donor portal."""


def cuff_trees(permutation):
    """Return cuffs, temporal red arcs, spatial green arcs; input ranks run from 1 to m."""
    p = tuple(permutation)
    m = len(p)
    if not m or sorted(p) != list(range(1, m + 1)):
        raise ValueError('expected a permutation of 1 through m')
    times = {rank: time for time, rank in enumerate(p, 1)}
    green_hits = {rank: [] for rank in p}
    red = [(0, 1, [])]
    visited = 1 << p[0]
    for time in range(2, m + 1):
        previous, current = p[time - 2 : time]
        lo, hi = sorted((previous, current))
        interval = ((1 << (hi + 1)) - 1) ^ ((1 << (lo + 1)) - 1)
        changed = visited & interval
        boundary = (changed ^ (changed >> 1)) & ~1
        labels = []
        while boundary:
            bit = boundary & -boundary
            labels.append(bit.bit_length() - 1)
            boundary ^= bit
        if previous > current:
            labels.reverse()
        crossings = [(time, rank) for rank in labels]
        red.append((time - 1, time, crossings))
        for crossing in crossings:
            green_hits[crossing[1]].append(crossing)
        visited |= 1 << current
    green = []
    for rank in range(1, m + 1):
        hits = green_hits[rank]
        if rank < m and times[rank] > times[rank + 1]:
            hits.reverse()
        green.append((times[rank], times.get(rank + 1, 0), hits))
    return set(range(m + 1)), red, green
