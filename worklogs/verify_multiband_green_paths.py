"""Verify two-page green paths and run the actual weighted portal insertion."""

from collections import defaultdict
from functools import lru_cache
from heapq import heappop, heappush
from itertools import permutations
from math import comb


@lru_cache(None)
def matchings(lo, hi):
    if lo == hi:
        return ((),)
    return tuple(
        ((lo, j),) + a + b
        for j in range(lo + 1, hi, 2)
        for a in matchings(lo + 1, j)
        for b in matchings(j + 1, hi)
    )


def catalan_paths(n):
    h = 2 * n
    found = set()
    for pairs in matchings(0, h):
        top = {u: v for a, b in pairs for u, v in ((a, b), (b, a))}
        bot = {(u + 1) % h: (v + 1) % h for u, v in top.items()}
        p = [0]
        for j in range(h - 1):
            p.append((top, bot)[j % 2][p[-1]])
        assert len(set(p)) == h and bot[p[-1]] == 0
        assert {tuple(sorted(p[i : i + 2])) for i in range(0, h, 2)} == set(pairs)
        found.add(tuple(p))
    assert len(found) == comb(h, n) // (n + 1)
    return len(found)


def ordered_slots(ids, perm):
    neutral = [2 * i for i in ids]
    first = [0, *neutral, *(2 * i - 1 for i in perm)]
    second = [0, *(x for i in reversed(ids) for x in (2 * i, 2 * i - 1))]
    return first, second


def disk_regions(order, strands, chords, side):
    """Read the incident region of each lane in the physical disk rotation."""
    lane_position, end_position = {}, {}
    clock = 0
    for band in order:
        row = strands.get(band, [])
        for i in range(len(row) + 1):
            lane = i if not side else len(row) - i
            lane_position[band, lane] = clock
            clock += 1
            if i < len(row):
                end_position[row[i] if not side else row[-1 - i]] = clock
                clock += 1
    intervals = [sorted((end_position[x], end_position[y])) for x, y in chords]
    assert len(end_position) == 2 * len(intervals)
    for j, (a, b) in enumerate(intervals):
        assert not any((a < x < b) != (a < y < b) for x, y in intervals[:j])
    return {
        lane: (side, tuple(i for i, (a, b) in enumerate(intervals) if a < t < b))
        for lane, t in lane_position.items()
    }


def shortest(graph, start, end):
    queue = [(0, start)]
    best = {start: 0}
    prev = {}
    while queue:
        d, u = heappop(queue)
        if d != best[u]:
            continue
        if u == end:
            steps = []
            while u != start:
                u, lane = prev[u]
                steps.append(lane)
            return d, list(reversed(steps))
        for v, lane in graph[u]:
            trial = d + 1 + lane[0] % 2
            if trial < best.get(v, float("inf")):
                best[v] = trial
                prev[v] = u, lane
                heappush(queue, (trial, v))
    raise AssertionError("the old cut surface disconnected")


def build_insertions(perm, when=None):
    """Maintain actual disk chord matchings, and price fresh paths before insertion."""
    strands = {0: []}
    chords = [[], []]
    counter = total = longest = 0
    chosen = set()
    words = []
    for fresh in when or sorted(perm):
        chosen.add(fresh)
        induced = [i for i in perm if i in chosen]
        rotations = ordered_slots(sorted(chosen), induced)
        regions = [disk_regions(rotations[s], strands, chords[s], s) for s in (0, 1)]
        a, b = 2 * fresh - 1, 2 * fresh
        graph = defaultdict(list)
        for lane, u in regions[0].items():
            if lane[0] not in (a, b):
                v = regions[1][lane]
                graph[u].append((v, lane))
                graph[v].append((u, lane))
        distance, path = shortest(graph, regions[1][a, 0], regions[0][a, 0])
        assert distance == sum(1 + e % 2 for e, _ in path)
        starts = old_port = counter
        counter += 1
        fresh_ports = defaultdict(dict)
        word = [fresh]
        side = 1
        for band, lane in path:
            new_port = counter
            counter += 1
            chords[side].append((old_port, new_port))
            old_port = new_port
            assert lane not in fresh_ports[band]
            fresh_ports[band][lane] = new_port
            if band % 2:
                word.append((1 - 2 * side) * ((band + 1) // 2))
            side = 1 - side
        assert side == 0
        chords[0].append((old_port, starts))
        strands[a] = [starts]
        strands[b] = []
        for band, ports in fresh_ports.items():
            old = strands[band]
            row = []
            for i in range(len(old) + 1):
                if i in ports:
                    row.append(ports[i])
                if i < len(old):
                    row.append(old[i])
            strands[band] = row
        for s in (0, 1):
            disk_regions(rotations[s], strands, chords[s], s)
        assert all(abs(i) in chosen - {fresh} for i in word[1:])
        total += distance + 2
        longest = max(longest, len(word))
        words.append(word)
    assert total == sum(len(row) * (1 + b % 2) for b, row in strands.items())
    # Read the curves back from the two actual physical disk matchings.
    partners = [
        {x: y for u, v in table for x, y in ((u, v), (v, u))} for table in chords
    ]
    band_by_port = {p: e for e, row in strands.items() for p in row}
    unseen = set(band_by_port)
    for word in words:
        pivot = min(unseen)
        cur, s = pivot, 0
        read = []
        while cur in unseen:
            unseen.remove(cur)
            band = band_by_port[cur]
            if band % 2:
                read.append((1 - 2 * s) * ((band + 1) // 2))
            s = 1 - s
            cur = partners[s][cur]
        assert (cur, s, read) == (pivot, 0, word)
    assert not unseen
    return strands, chords, total, longest


def insert_history(perm, when=None):
    _, _, total, longest = build_insertions(perm, when)
    return total, longest


if __name__ == "__main__":
    print(
        "Catalan meanders through 16 sites:", sum(catalan_paths(n) for n in range(1, 9))
    )
    tested = maximum_word = 0
    for h in range(1, 7):
        for p in permutations(range(1, h + 1)):
            for when in (None, p[::-1]):
                _, word = insert_history(p, when)
                maximum_word = max(maximum_word, word)
                tested += 1
    assert maximum_word >= 3
    print(
        "triangular insertion histories, largest multiband word:", tested, maximum_word
    )
    for h in (21, 41, 81):
        p = [0]
        for j in range(1, (h + 1) // 2):
            p.extend((2 * j, h - 2 * j))
        pos = {i: j for j, i in enumerate(p)}
        k = sum(
            min(pos[i], pos[i + 1]) < pos[j] < max(pos[i], pos[i + 1])
            for i in range(h - 1)
            for j in range(i + 2, h)
        )
        print("two-reflection sites, single-spoke digit sum:", h, k)
