"""Short paths between cuffs in the overlay of two selected meridian trees."""

from bisect import bisect_left
from collections import defaultdict, deque
from itertools import pairwise

from rectilinear_donor_cuff_graph import green_tree, strip_variations
from verify_portal_disk_exchanges import Components


def slit_trees(permutation, kept=None):
    """Arc lists are (start cuff, end cuff, ordered crossing vertices)."""
    words = strip_variations(permutation)
    kept = sorted(i for i, w in enumerate(words) if w) if kept is None else sorted(kept)
    retained = set(kept)
    cuff = lambda x: bisect_left(kept, x)
    passages = defaultdict(list)
    for i, word in enumerate(words):
        for z in word:
            passages[abs(z)].append(i)
    chosen = set(green_tree(permutation, kept, words))
    green = []
    for t, a in enumerate(permutation, 1):
        b = permutation[t] if t < len(permutation) else 0
        start = cuff(a)
        hits = []
        for i in sorted(passages[t], reverse=a > b):
            if i in retained:
                hits.append((i, t))
            else:
                end = cuff(i)
                if (len(hits), start, end, t) in chosen:
                    green.append((start, end, hits))
                start, hits = end, []
        if (len(hits), start, cuff(b), t) in chosen:
            green.append((start, cuff(b), hits))
    used = {x for _, _, hits in green for x in hits}
    red = [
        (j, j + 1, [(i, abs(z)) for z in words[i] if (i, abs(z)) in used])
        for j, i in enumerate(kept)
    ]
    assert len(green) == len(red)
    return set(range(len(red) + 1)), red, green


def overlay(colors):
    neighbors = defaultdict(list)
    for arcs in colors:
        for a, b, hits in arcs:
            for u, v in pairwise([a, *hits, b]):
                neighbors[u].append(v)
                neighbors[v].append(u)
    return neighbors


def short_forest(cuffs, neighbors, limit):
    """Return the actually occupied forest vertices, edge count, and cuff mergers."""
    queue = deque(sorted(cuffs))
    previous = {}
    owner = {a: a for a in cuffs}
    distance = dict.fromkeys(cuffs, 0)
    bridges = []
    while queue:
        u = queue.popleft()
        for v in neighbors[u]:
            if v not in owner:
                owner[v] = owner[u]
                previous[v] = u
                distance[v] = distance[u] + 1
                queue.append(v)
            elif owner[v] != owner[u]:
                length = distance[v] + 1 + distance[u]
                if length <= limit:
                    bridges.append((length, u, v))
    merged = Components(cuffs)
    occupied = set(cuffs)
    edges = 0
    for _, u, v in sorted(bridges, key=lambda entry: entry[0]):
        if not merged.join(owner[u], owner[v]):
            continue
        edges += 1
        for end in (u, v):
            while end not in occupied:
                occupied.add(end)
                edges += 1
                end = previous[end]
    contacts = {v: merged.root(owner[v]) for v in occupied}
    assert edges == len(occupied) - len(set(contacts.values()))
    return contacts, edges


def fragment_tree(arcs, contacts, cuffs):
    candidates = []
    for a, b, hits in arcs:
        start = contacts[a]
        run = []
        for v in [*hits, b]:
            if v in contacts:
                end = contacts[v]
                if start != end:
                    candidates.append((start, end, run))
                start, run = end, []
            else:
                run.append(v)
    components = Components(cuffs)
    tree = [
        arc
        for arc in sorted(candidates, key=lambda a: len(a[2]))
        if components.join(arc[0], arc[1])
    ]
    assert len(tree) == len(cuffs) - 1
    return tree


def contract(cuffs, red, green, limit):
    neighbors = overlay((red, green))
    contacts, cost = short_forest(cuffs, neighbors, limit)
    new_cuffs = set(contacts.values())
    trees = [fragment_tree(arcs, contacts, new_cuffs) for arcs in (red, green)]
    hits = [{v for _, _, run in tree for v in run} for tree in trees]
    common = hits[0] & hits[1]
    red, green = [
        [(a, b, [v for v in run if v in common]) for a, b, run in tree]
        for tree in trees
    ]
    return new_cuffs, red, green, cost
