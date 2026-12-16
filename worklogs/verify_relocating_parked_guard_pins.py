"""Verify pin relocations and both-sided guard erasures on native occurrence arrays."""

from collections import defaultdict
from functools import partial
from itertools import permutations
from random import Random

from verify_guarded_one_lap_returns import erase_copy
from verify_parked_two_visit_packets import check


def separate_after_deleting(data, deleted):
    """Check whether the endpoints of one turn lie in different components."""
    adjacency = defaultdict(set)
    endpoints = None
    for word in data.rows:
        for s, t in zip(word, word[1:] + word[:1]):
            a, b = (data.names[s], 1), (data.names[t], 0)
            if s == deleted:
                endpoints = a, b
            else:
                adjacency[a].add(b)
                adjacency[b].add(a)
    start, goal = endpoints
    reached, todo = {start}, [start]
    while todo:
        more = adjacency[todo.pop()] - reached
        reached.update(more)
        todo.extend(more)
    return goal not in reached


def relocate(data, sites, anchors, offset):
    for site, anchor in zip(sites, anchors, strict=True):
        name = data.names[site]
        assert data.names[anchor] == name and site != anchor
        ring = data.orders[name]
        ring.remove(site)
        ring.insert(ring.index(anchor) + offset, site)


def clear(data, rows, slots, active, f, delta, g, *, totals):
    for t in active:
        unary = data.rows[rows['post', t, 0]]
        pair = data.rows[rows['park', t]]
        assert [data.names[s] for s in unary] == [f[t]]
        assert [data.names[s] for s in pair] == [delta[t], f[t]]
        # Put the true f singleton just after the stored pair in its f rotation.
        relocate(data, unary, pair[1:], 1)
        totals['unary relocations'] += 1
    data.permutations()

    for t, (a, b) in active.items():
        pin = rows['pre', t, 1]
        template = data.rows[pin]
        cut = next(i for i, s in enumerate(template) if data.names[s] == delta[t])
        template[:] = template[cut:] + template[:cut]
        assert [data.names[s] for s in template] == [delta[t], f[t], g[t]]
        for direction, ranks in ((1, range(a)), (-1, range(len(slots)-1, b, -1))):
            for rank in ranks:
                h = rows['Q', rank]
                word = data.rows[h]
                starts = [i for i, s in enumerate(word) if data.names[s] == delta[t]]
                if starts:
                    pos, = starts
                    sites = (word[pos:] + word[:pos])[:3]
                    erase_copy(data, pin, h, sites, direction)
                    totals['exterior triples'] += 1
    data.permutations()

    pending = set(active)
    while pending:
        t = next((t for t in sorted(pending) if separate_after_deleting(
            data, data.rows[rows['park', t]][1])), None)
        if t is None:
            break
        pair_id, outer_id = rows['park', t], rows['pre', t, 1]
        pair, outer = data.rows[pair_id], data.rows[outer_id]
        relocate(data, pair, outer[:2], 0)
        data.permutations()
        erase_copy(data, pair_id, outer_id, outer[:2], 1)
        pin, = outer
        ring = data.orders[g[t]]
        assert data.names[pin] == g[t]
        # Clear successive singleton neighbours, keeping the template itself.
        by_site = {s: word for word in data.rows for s in word if data.names[s] == g[t]}
        while len(ring) > 1:
            site = ring[(ring.index(pin) + 1) % len(ring)]
            by_site[site].remove(site)
            ring.remove(site)
        data.permutations()
        pending.remove(t)
        totals['closing-edge relocations'] += 1
    totals['remaining pairs'] += len(pending)


if __name__ == '__main__':
    totals = defaultdict(int)
    for m in (2, 4):
        for lap in permutations(range(m)):
            check(lap, inspect=partial(clear, totals=totals))
    rng = Random(1935)
    for m in (6, 8, 12):
        for _ in range(4):
            lap = list(range(m))
            rng.shuffle(lap)
            check(lap, inspect=partial(clear, totals=totals))
    print(dict(totals))
