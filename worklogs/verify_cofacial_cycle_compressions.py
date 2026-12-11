"""Check cofacial successor swaps, noncrossing green nooses, and the first dual."""

from collections import defaultdict, deque
from itertools import combinations, permutations
from random import Random

from verify_paired_edge_subdivisions import erase, subdivide
from verify_telescopic_sphere_subgroups import (
    compose,
    cycles,
    disk_group,
    inverse,
    return_curves,
)


def mixed(r, g):
    return [cycles(compose(h, r)) for h in (g, inverse(g))]


def labels(parts):
    return [{v: i for i, c in enumerate(side) for v in c} for side in parts]


def find_pair(parts, free):
    positive, negative = labels(parts)
    seen = {}
    for u in sorted(free):
        key = positive[u], negative[u]
        if key in seen:
            return seen[key], u
        seen[key] = u
    return None


def signed_rank(r, g):
    words = return_curves(r, g)
    group = disk_group(r, g, [w + w if len(w) % 2 else w for w in words])
    ab = group.abelianisation()
    return ab.rank() + ab.torsionRank(2)


def first_dual(r, g, u, v):
    n = len(r)
    # Each red side is traversed forward. Delete the red axis to get F_R;
    # only the green sides glue its polygons together.
    unoriented = [
        w
        for w in return_curves(r, g)
        if any(abs(x) > n for x in w) and any(abs(x) <= n for x in w)
    ]
    cells, chord_banks = [], []
    for word in unoriented:
        if u + 1 in word and v + 1 in word:
            a, b = sorted((word.index(u + 1), word.index(v + 1)))
            chord_banks.append((len(cells), len(cells) + 1))
            parts = (word[a + 1 : b], word[b + 1 :] + word[:a])
        else:
            parts = (word,)
        cells.extend([abs(x) for x in p if abs(x) > n] for p in parts)
    assert len(chord_banks) == 2 and len(cells) == len(unoriented) + 2
    sides = defaultdict(list)
    for i, cell in enumerate(cells):
        for e in cell:
            sides[e].append(i)
    adjacency = [[] for _ in cells]
    for pair in sides.values():
        i, j = pair
        adjacency[i].append(j)
        adjacency[j].append(i)
    for a, b in chord_banks:
        seen, queue = {a: 0}, deque([a])
        while queue:
            i = queue.popleft()
            if i == b:
                assert seen[i] <= len(unoriented) + 1
                return seen[i]
            for j in adjacency[i]:
                if j not in seen:
                    seen[j] = seen[i] + 1
                    queue.append(j)
    raise AssertionError("neither seam has connected banks")


def check(r, g, group_check=True):
    s = len(r)
    current, free, chosen = list(r), set(range(s)), []
    original = mixed(r, g)
    F, first_length = sum(map(len, original)), 0
    while True:
        faces = mixed(current, g)
        pair = find_pair(faces, free)
        if pair is None:
            assert len(free) <= len(faces[0]) * len(faces[1])
            break
        u, v = pair
        if not chosen:
            first_length = first_dual(r, g, u, v)
        chosen.append(pair)
        free.difference_update(pair)
        current[u], current[v] = current[v], current[u]
        assert [len(p) for p in mixed(current, g)] == [
            len(p) + len(chosen) for p in original
        ]
    # Each chord system lies in original disks, and none interleave there.
    for part in original:
        for c in part:
            index = {v: i for i, v in enumerate(c)}
            chords = [
                tuple(sorted((index[u], index[v]))) for u, v in chosen if u in index
            ]
            for (a, b), (e, f) in combinations(chords, 2):
                assert (a < e < b) == (a < f < b)
    pairs = [(0, u, v) for u, v in chosen]
    rows = subdivide(r, g, pairs)
    (green_old,) = [c for c in cycles(rows[1]) if len(c) > 2]
    old, recovered = erase(rows, green_old)
    assert old == tuple(dict(enumerate(p)) for p in (r, g)) and recovered == sorted(
        pairs
    )
    if group_check:
        assert signed_rank(r, g) == s + 2 - F
        assert signed_rank(*rows) == s + 2 - F - len(chosen)
    return len(chosen), first_length


def main():
    total = nooses = duals = longest = 0
    for s in (3, 5, 7):
        r = tuple((i + 1) % s for i in range(s))
        for tail in permutations(range(1, s)):
            order = (0,) + tail
            g = [0] * s
            for a, b in zip(order, order[1:] + order[:1], strict=True):
                g[a] = b
            j, length = check(r, g)
            total += 1
            nooses += j
            duals += j > 0
            longest = max(longest, length)
    print(
        f"{total} full-cycle pairs: {nooses} independent nooses, {duals} first dual curves; longest used {longest} green crossings."
    )
    rng = Random(7435)
    for s in (51, 101, 501):
        r = tuple((i + 1) % s for i in range(s))
        order = list(range(1, s))
        rng.shuffle(order)
        order = [0, *order]
        g = [0] * s
        for a, b in zip(order, order[1:] + order[:1], strict=True):
            g[a] = b
        j, length = check(r, g, False)
        print(
            f"{s} stations: {j} simultaneous nooses, first dual crosses {length} green sides."
        )


if __name__ == "__main__":
    main()
