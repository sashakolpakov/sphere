"""Verify every band lane of the insertion ladders in the two actual paired faces."""
from itertools import permutations

from verify_multiband_green_paths import disk_regions
from verify_single_use_donor_prefixes import donor_words
from verify_telescoping_donor_band_lanes import check as telescoping_chart


def check(p):
    n = len(p)
    rotations, strands, chords = telescoping_chart(p)
    regions = [disk_regions(rotations[f], strands, chords[f], f) for f in range(2)]
    _, original, donors, _ = donor_words(n, p)
    active = {w[0]: b for b, w in original.items() if b % 2 and len(w) == 1}
    ladders = 0
    for t in range(1, n):
        a, b = active[donors[t]], active[donors[t] + 1]
        prev = active[donors[t-1] + 1]
        low = sum(s < p[t] for s in p[:t])
        earlier_low = sum(s < p[t-1] for s in p[:t-1])
        first = None
        for j in range(low+1):
            lanes = [(b-1, low-j), (prev, earlier_low+1+j), (a, low-j),
                     (a-1, j), (a+1, low-j), (a, low+1+j),
                     (b, low-j), (b-1, low+1+j)]
            for i, (x, y) in enumerate(zip(lanes, lanes[1:])):
                side = 1 - i % 2
                assert regions[side][x] == regions[side][y]
                if j == low:
                    # The two end gaps lie at a literal consecutive face corner.
                    order = rotations[side] if not side else list(reversed(rotations[side]))
                    previous, following = (x, y) if x[1] == len(strands[x[0]]) and y[1] == 0 else (y, x)
                    assert previous[1] == len(strands[previous[0]]) and following[1] == 0
                    assert order[(order.index(previous[0])+1) % len(order)] == following[0]
            if first is None:
                first = lanes
                left, right = (set(regions[0][q][1]) for q in (lanes[0], lanes[-1]))
                assert len(left ^ right) == 1
            assert tuple(q[0] for q in lanes) == tuple(q[0] for q in first)
            assert sum(q[0] == b-1 for q in lanes) == 2
            ladders += 1

    # The intersection of two dominance vectors is another admissible grid state.
    def vector(t, j):
        return {s for s in range(t) if p[s] > j}

    for t in range(n):
        for u in range(n):
            x, y = vector(t, p[t]), vector(u, p[u])
            assert x & y == vector(min(t, u), max(p[t], p[u]))
            assert len(x ^ y) == len(x) + len(y) - 2*len(x & y)
    return ladders


if __name__ == '__main__':
    cases = lanes = 0
    for n in range(1, 6):
        for p in permutations(range(n)):
            lanes += check(p)
            cases += 1
    print(f'{lanes} physical ladder levels verified across {cases} complete insertion histories')
