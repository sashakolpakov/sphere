"""Check physical crossing orders, cutoff distances, and the trees after each cut."""

from bisect import bisect_left
from collections import deque
from itertools import combinations, permutations

from mixed_meridian_product_forest import contract, overlay, short_forest, slit_trees
from rectilinear_donor_cuff_graph import green_tree, strip_variations
from verify_native_rectilinear_slit import neutral_slit
from verify_portal_disk_exchanges import Components


def physical_orders(p, kept, diagram, words):
    boundary, matching, upper, lower, start, _ = diagram
    ring = Components(range(len(boundary)))
    slot = {}
    for i in kept:
        top = sorted(j for (s, _), j in upper.items() if s == i)
        bottom = sorted((j for (s, _), j in lower.items() if s == i), reverse=True)
        for a, b in zip(top, bottom, strict=True):
            slot[a], slot[b] = (b, i), (a, i)
        ring.join(top[0], (bottom[0] + 1) % len(boundary))
        ring.join((top[-1] + 1) % len(boundary), bottom[-1])
    for j in range(len(boundary)):
        if j not in slot:
            ring.join(j, (j + 1) % len(boundary))
    name = {ring.root(start[t]): bisect_left(kept, a) for t, a in enumerate(p, 1)}
    selected = set(green_tree(p, kept, words))
    green = []
    for j, z in enumerate(boundary):
        if z >= 0 or j in slot:
            continue
        k = matching[j]
        hits = []
        while k in slot:
            other, i = slot[k]
            hits.append((i, -z))
            k = matching[other]
        a, b = name[ring.root(j)], name[ring.root(k)]
        if (len(hits), a, b, -z) in selected:
            green.append((a, b, hits))
    used = {v for _, _, hits in green for v in hits}
    red = [
        (j, j + 1, sorted((v for v in used if v[0] == i), key=upper.__getitem__))
        for j, i in enumerate(kept)
    ]
    return red, green


def verify_tree(cuffs, arcs):
    components = Components(cuffs)
    hits = []
    for a, b, run in arcs:
        assert components.join(a, b)
        hits.extend(run)
    assert len(arcs) == len(cuffs) - 1
    assert len(hits) == len(set(hits))
    return set(hits)


def verify_round(cuffs, red, green, limit):
    neighbors = overlay((red, green))
    contacts, cost = short_forest(cuffs, neighbors, limit)
    independent = Components(cuffs)
    for a in cuffs:
        queue = deque([(a, 0)])
        seen = {a}
        while queue:
            v, depth = queue.popleft()
            if v in cuffs:
                independent.join(a, v)
            if depth < limit:
                for w in neighbors[v]:
                    if w not in seen:
                        seen.add(w)
                        queue.append((w, depth + 1))
    for a, b in combinations(cuffs, 2):
        assert (contacts[a] == contacts[b]) == (
            independent.root(a) == independent.root(b)
        )
    new, r, g, paid = contract(cuffs, red, green, limit)
    assert cost == paid <= limit * (len(cuffs) - len(new))
    assert verify_tree(new, r) == verify_tree(new, g)
    return new, r, g


def main():
    tested = rounds = 0
    for n in range(1, 6):
        for p in permutations(range(n)):
            diagram = neutral_slit(p)
            words = strip_variations(p)
            candidates = [i for i, w in enumerate(words) if w]
            for size in range(len(candidates) + 1):
                for kept in combinations(candidates, size):
                    cuffs, red, green = slit_trees(p, kept)
                    native_red, native_green = physical_orders(p, kept, diagram, words)
                    assert red == native_red and sorted(green) == sorted(native_green)
                    for limit in (1, 2, 3):
                        c, r, g = cuffs, red, green
                        while len(c) > 1:
                            new, nr, ng = verify_round(c, r, g, limit)
                            rounds += 1
                            if len(new) == len(c):
                                break
                            c, r, g = new, nr, ng
                    tested += 1
    print(f"{tested} native two-tree orders and {rounds} forest contractions checked")


if __name__ == "__main__":
    main()
