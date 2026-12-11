"""Track actual split arc itineraries and cuff identifications in planar products."""

from itertools import combinations, pairwise, permutations
from random import Random

from verify_portal_disk_exchanges import Components


def signed_area(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def input_paths(order):
    # Two plane spanning paths on the same punctures: first by x, then by y.
    # The small parabola term makes every triple noncollinear.
    n = len(order)
    points = [(i, (4 * n**3 + 1) * v + i * i) for i, v in enumerate(order)]
    red = {i: (i, i + 1) for i in range(n - 1)}
    rank = sorted(range(n), key=order.__getitem__)
    green = []
    for a, b in pairwise(rank):
        direction = 1 if a < b else -1
        path = []
        for i in range(min(a, b) + 1, max(a, b) - 1):
            # A red edge must lie strictly between these x endpoints.
            side1 = signed_area(points[a], points[b], points[i])
            side2 = signed_area(points[a], points[b], points[i + 1])
            if side1 * side2 < 0:
                path.append(i)
        green.append((a, b, path[::direction]))
    return set(rank), red, green


def cut_and_retain(cuffs, red, green, sample):
    joined = Components(cuffs)
    for e in sample:
        assert joined.join(*red[e])
    new_cuffs = {joined.root(v) for v in cuffs}
    new_red = {
        e: (joined.root(a), joined.root(b))
        for e, (a, b) in red.items()
        if e not in sample
    }
    assert len(new_red) + len(sample) == len(red)
    assert len(new_red) == len(new_cuffs) - 1
    fragments = []
    hits = 0
    for a, b, word in green:
        start = joined.root(a)
        run = []
        for e in word:
            if e in sample:
                end = joined.root(red[e][0])
                fragments.append((start, end, run))
                start, run = end, []
                hits += 1
            else:
                run.append(e)
        fragments.append((start, joined.root(b), run))
    assert sum(len(w) for _, _, w in fragments) + hits == sum(
        len(w) for _, _, w in green
    )
    tree = Components(new_cuffs)
    kept = [
        edge
        for edge in sorted(fragments, key=lambda e: len(e[2]))
        if tree.join(edge[0], edge[1])
    ]
    assert len(kept) == len(new_cuffs) - 1
    return new_cuffs, new_red, kept, hits, fragments


def run(order, rng):
    cuffs, red, green = input_paths(order)
    r = len(red)
    counts = [sum(len(w) for _, _, w in green)]
    sampled_hits = []
    while counts[-1] > 24 * r:
        q = counts[-1]
        for _attempt in range(100):
            sample = {e for e in red if rng.random() < 24 * r / q}
            vertices, edges, kept, hits, fragments = cut_and_retain(
                cuffs, red, green, sample
            )
            remaining = sum(len(w) for _, _, w in kept)
            cutoff = q // (6 * r)
            assert remaining <= r * cutoff + sum(
                max(0, len(w) - cutoff) for _, _, w in fragments
            )
            if hits <= 96 * r and 2 * remaining <= q:
                break
        else:
            raise AssertionError("no halving sample in 100 trials")
        sampled_hits.append(hits)
        counts.append(remaining)
        cuffs, red, green = vertices, edges, kept
    return counts, sampled_hits


def main():
    rng = Random(20261211)
    checked = 0
    for p in permutations(range(5)):
        cuffs, red, green = input_paths(p)
        for size in range(len(red) + 1):
            for sample in combinations(red, size):
                cut_and_retain(cuffs, red, green, set(sample))
                checked += 1
    print(f"{checked} simultaneous arc cuts exhaustively checked")
    for n in (256, 512, 1024):
        counts, hits = run(rng.sample(range(n), n), rng)
        print(f"{n} cuffs: intersections {counts}, sampled hits {hits}")


if __name__ == "__main__":
    main()
