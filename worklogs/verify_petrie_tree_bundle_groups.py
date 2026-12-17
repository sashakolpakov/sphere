"""Check local Petrie spheres, the signed bundle formula, and its gluing tree."""

from collections import defaultdict
from itertools import product

from verify_plane_edge_pairing_commutator_transfer import edge_pairings, half_group
from verify_reversing_cycle_registrations import cycles, inverse


def bundle_chart(pairs, widths, orders=None):
    incidence = defaultdict(list)
    for k, (u, v) in enumerate(pairs):
        incidence[u].append(k)
        incidence[v].append(k)
    number, bundle, vertex = {}, [], []
    for j, ((u, v), size) in enumerate(zip(pairs, widths)):
        for i in range(size):
            for w in (u, v):
                number[j, i, w] = len(bundle)
                bundle.append(j)
                vertex.append(w)
    a = list(range(len(bundle)))
    for w, steps in incidence.items():
        if orders and w in orders:
            sites = [number[j, i, w] for j, i in orders[w]]
        else:
            sites = []
            for j in steps:
                copies = list(range(widths[j]))
                if pairs[j][1] == w:
                    copies.reverse()
                sites.extend(number[j, i, w] for i in copies)
        for i, t in enumerate(sites):
            a[t] = sites[(i+1) % len(sites)]
    return tuple(a), tuple(bundle), tuple(vertex)


def components(neighbours):
    owner, parts = {}, []
    for root in neighbours:
        if root in owner:
            continue
        group = [root]
        owner[root] = len(parts)
        for v in group:
            for w in neighbours[v]:
                if w not in owner:
                    owner[w] = len(parts)
                    group.append(w)
        parts.append(group)
    return owner, parts


def check(pairs, a, bundle, vertex, h):
    c = tuple(i ^ 1 for i in range(len(a)))
    actor = {w: set() for w in vertex}
    for i, j in enumerate(h):
        actor[vertex[i]].add(vertex[j])
    host, parts = components(actor)
    shade = {}
    for group in parts:
        shade[group[0]] = 0
        for w in group:
            for v in actor[w]:
                if v in shade and shade[v] == shade[w]:
                    return False, False
                shade[v] = 1-shade[w]
    ai = inverse(a)
    twist = tuple((a if shade[vertex[i]] else ai)[i] for i in range(len(a)))
    face = tuple(twist[h[i]] for i in range(len(a)))
    nfaces = [0]*len(parts)
    for orbit in cycles(face):
        nfaces[host[vertex[orbit[0]]]] += 1
    for s, group in enumerate(parts):
        ndarts = sum(host[w] == s for w in vertex)
        if len(group) - ndarts//2 + nfaces[s] != 2:
            return False, False

    rlinks = {b: [] for b in range(len(pairs))}
    ports = {(b, w): set() for b, pair in enumerate(pairs) for w in pair}
    for i, j in enumerate(h):
        ports[bundle[i], vertex[i]].add((bundle[j], vertex[j]))
        if i < j and i < c[i]:
            b, d = bundle[i], bundle[j]
            sign = 1 if j % 2 == i % 2 else -1
            rlinks[b].append((d, sign))
            rlinks[d].append((b, sign))
    which, rparts = components({b: [d for d, _ in group] for b, group in rlinks.items()})
    balanced = []
    for cut in rparts:
        signs = {cut[0]: 1}
        ok = True
        for b in cut:
            for d, sign in rlinks[b]:
                proposed = sign*signs[b]
                if d in signs and signs[d] != proposed:
                    ok = False
                else:
                    signs[d] = proposed
        balanced.append(ok)
    _, pparts = components(ports)
    for j, good in enumerate(balanced):
        relevant = [group for group in pparts if which[group[0][0]] == j]
        assert len(relevant) == 1+good
        if good:
            assert relevant[0][0][0] in {b for b, _ in relevant[1]}
        for group in relevant:
            assert len({host[w] for _, w in group}) == 1
    free = sum(balanced) - len(parts) + 1
    torsion = len(balanced) - sum(balanced)
    assert free >= 0
    group = half_group(a, c, h)
    homology = group.abelianisation()
    assert homology.rank() == free and homology.countInvariantFactors() == torsion
    assert all(str(homology.invariantFactor(i)) == '2' for i in range(torsion))
    passes = free == 0 and torsion == 1
    if passes:
        assert group.countGenerators() == 1
        tree = {i: [] for i in range(len(parts))}
        for j, good in enumerate(balanced):
            hosts = [host[group[0][1]] for group in pparts if which[group[0][0]] == j]
            if good:
                u, v = hosts
                tree[u].append(v)
                tree[v].append(u)
        assert len(components(tree)[1]) == 1 and sum(map(len, tree.values())) == 2*(len(tree)-1)
    return True, passes


if __name__ == '__main__':
    count = good = total = 0
    trees = [[(0, 1)], [(0, 1), (1, 2)], [(0, 1), (1, 2), (2, 3)],
             [(0, 1), (0, 2), (0, 3)]]
    for pairs in trees:
        for widths in product(range(1, 5), repeat=len(pairs)):
            if sum(widths) > 7 or sum(widths) % 2:
                continue
            choices = [None]
            if widths == (2, 2):
                choices.append({1: ((0, 1), (1, 0), (1, 1), (0, 0))})
            for orders in choices:
                a, bundle, vertex = bundle_chart(pairs, widths, orders)
                c = tuple(i ^ 1 for i in range(len(a)))
                assert len(list(cycles(a))) - len(c)//2 + len(list(cycles(tuple(a[c[i]] for i in range(len(c)))))) == 2
                for h in edge_pairings(c):
                    total += 1
                    ok, passed = check(pairs, a, bundle, vertex, h)
                    count += ok
                    good += passed
    print(f'{count} local-sphere pairings checked among {total}; {good} have target C2.')
