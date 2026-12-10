"""Independent finite regression for sparse return packets (standard library).

Checks actual slot permutations and conjugate partitions, not tetrahedra or
sphere recognition.  Noncrossing preservation is checked only when the supplied
old circle really has both oriented noncrossing partitions.  The general tests
do not assume that arbitrary probe permutations have such a seed chart.

Run: python3 -B worklogs/verify_sparse_return_packets.py
Optional larger tree check: --tree-max 5
"""

import argparse
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import permutations, product
from math import factorial
from random import Random


A, B = -2, -1


def inverse(p):
    return {v: u for u, v in p.items()}


def cycles(p):
    seen, result = set(), []
    for start in p:
        if start in seen:
            continue
        word, x = [], start
        while x not in seen:
            seen.add(x)
            word.append(x)
            x = p[x]
        assert x == start
        result.append(tuple(word))
    return result


def cycle_map(words):
    out = {}
    for word in words:
        for x, y in zip(word, word[1:] + word[:1]):
            assert x not in out
            out[x] = y
    assert set(out) == set(out.values())
    return out


def canonical(word):
    return min(word[i:] + word[:i] for i in range(len(word)))


def conjugate(p, sigma):
    si = inverse(sigma)
    return {x: si[p[sigma[x]]] for x in sigma}


def noncrossing(p, circle):
    """Oriented polygon partitions, tested by orientation and alternating ends."""
    pos = {x: i for i, x in enumerate(circle)}
    blocks = cycles(p)
    for block in blocks:
        ranks = tuple(pos[x] for x in block)
        if len(ranks) > 2:
            if sum(ranks[i] > ranks[(i + 1) % len(ranks)]
                   for i in range(len(ranks))) != 1:
                return False
    chords = []
    for block in blocks:
        for x, y in zip(block, block[1:] + block[:1]):
            if x != y:
                chords.append(tuple(sorted((pos[x], pos[y]))))
    return not any(a < c < b < d or c < a < d < b
                   for a, b in chords for c, d in chords)


def packet_case(lam, omegas, circle=None, details=None):
    """Build dense seed, literally delete fixed slots, then rewrite its arrows."""
    m, k = len(lam), len(omegas)
    lam = dict(enumerate(lam))
    rho = inverse(lam)
    omegas = [dict(enumerate(p)) for p in omegas]
    sets = []
    for omega in omegas:
        support = {i for i in range(m) if omega[i] != i}
        kept = set(support)
        while kept != kept | {lam[i] for i in kept}:
            kept |= {lam[i] for i in kept}
        assert {omega[i] for i in kept} == kept
        assert {lam[i] for i in kept} == kept
        if all(lam[lam[i]] == i for i in lam):
            assert len(kept) <= 2 * len(support)
        sets.append(kept)

    dense_words = [tuple((0, i, j) for j in (A, B, *range(k + 1)))
                   for i in range(m)]
    dense_p = cycle_map(dense_words)
    sigma0 = {x: x for x in dense_p}
    for j, omega in enumerate(omegas, 1):
        for i in range(m):
            sigma0[0, i, j] = (0, omega[i], j)
    dense_a = conjugate(dense_p, sigma0)
    keep = {x for x in dense_p if x[2] <= 0 or x[1] in sets[x[2] - 1]}
    assert all(sigma0[x] == x for x in dense_p.keys() - keep)
    p = cycle_map([tuple(x for x in c if x in keep) for c in cycles(dense_p)])
    a = cycle_map([tuple(x for x in c if x in keep) for c in cycles(dense_a)])
    sigma0 = {x: y for x, y in sigma0.items() if x in keep}
    assert a == conjugate(p, sigma0)
    if circle is None:
        circle = tuple(x for word in dense_words for x in word)
    assert set(circle) == set(dense_p) and len(circle) == len(dense_p)
    circle = tuple(x for x in circle if x in keep)
    old_nc = noncrossing(p, circle) and noncrossing(a, circle)

    # The packet indexed rho(i) is put before the actual old incoming zero slot.
    sigma0i = inverse(sigma0)
    packets, packet_at = {}, {}
    for i in range(m):
        js = [j for j in range(1, k + 1) if i in sets[j - 1]]
        assert js == [j for j in range(1, k + 1) if rho[i] in sets[j - 1]]
        packet = tuple((1, rho[i], j) for j in (0, *js, A, B))
        packets[rho[i]] = packet
        packet_at[sigma0i[0, i, 0]] = packet
    new_circle = tuple(y for x in circle for y in (*packet_at.get(x, ()), x))
    new_p = cycle_map(cycles(p) + list(packets.values()))
    sigma = dict(sigma0)
    for i in range(m):
        for j in (A, B):
            gamma = sigma0i[0, i, j]
            sigma[gamma] = (1, i, j)
            sigma[1, i, j] = (0, i, j)
        for j in (0, *(j for j in range(1, k + 1) if i in sets[j - 1])):
            gamma = sigma0i[0, i, j]
            sigma[gamma] = (0, rho[i], j)
            sigma[1, rho[i], j] = (1, i, j)
    assert set(sigma) == set(new_p) == set(sigma.values())
    new_a = conjugate(new_p, sigma)

    # Compute the claimed local refinement independently from the actual inverse.
    local_words = []
    for i in range(m):
        keys = (0, *(j for j in range(1, k + 1) if i in sets[j - 1]))
        gamma = lambda j: sigma0i[0, i, j]
        local_words.append((gamma(A), gamma(B),
                            *((1, rho[i], j) for j in keys)))
        local_words.append(((1, rho[i], A), (1, rho[i], B),
                            *(gamma(j) for j in keys)))
    assert new_a == cycle_map(local_words)
    if old_nc:
        assert noncrossing(new_p, new_circle)
        assert noncrossing(new_a, new_circle)
    assert len(new_p) == len(new_circle) == 6 * m + 2 * sum(map(len, sets))

    # Native arrow cycles, followed by the literal substitutions x_i=E_i^{-1}.
    selected, raw, actual = 0, [], set()
    for c in cycles(sigma):
        if c[0][2] in (A, B):
            assert len(c) == 2 and c[0][1:] == c[1][1:]
            assert {x[0] for x in c} == {0, 1}
            selected += 1
            continue
        word = tuple((i + 1) * (1 if role else -1) for role, i, _ in c)
        raw.append(word)
        assert all(x > 0 for x in word) or all(x < 0 for x in word)
        if word[0] < 0:
            word = tuple(-x for x in reversed(word))
        actual.add(canonical(word))
    assert selected == 2 * m
    expected = set()
    for ret in [lam] + [{i: inverse(om)[lam[i]] for i in range(m)} for om in omegas]:
        expected.update(canonical(tuple(i + 1 for i in c)) for c in cycles(ret))
    assert actual == expected
    assert sum(map(len, raw)) == 2 * m + 2 * sum(map(len, sets))

    # The marked zero row alone recovers lambda, including all fixed points.
    recovered = tuple(sigma[1, i, 0][1] for i in range(m))
    assert recovered == tuple(lam.values())
    assert all(sigma[1, i, 0][::2] == (1, 0) for i in range(m))
    if details is not None:
        details.update(circle=new_circle, sigma=sigma, p=new_p, a=new_a)
    return raw, old_nc


def rational_rank(rows, m):
    a = [[Fraction(sum(1 if x == j + 1 else -1 if x == -j - 1 else 0
                       for x in word)) for j in range(m)] for word in rows]
    rank = 0
    for j in range(m):
        pivot = next((i for i in range(rank, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        z = a[rank][j]
        a[rank] = [x / z for x in a[rank]]
        for i in range(rank + 1, len(a)):
            z = a[i][j]
            if z:
                a[i] = [x - z * y for x, y in zip(a[i], a[rank])]
        rank += 1
    return rank


def labelled_trees(m):
    if m == 1:
        yield ()
        return
    for code in product(range(m), repeat=m - 2):
        degree = [1 + code.count(i) for i in range(m)]
        edges = []
        for x in code:
            leaf = next(i for i, d in enumerate(degree) if d == 1)
            edges.append(tuple(sorted((leaf, x))))
            degree[leaf] -= 1
            degree[x] -= 1
        edges.append(tuple(i for i, d in enumerate(degree) if d == 1))
        yield tuple(edges)


def tree_tests(max_m):
    checked, counts = 0, {}
    for m in range(1, max_m + 1):
        tree_count, zero_counts = 0, Counter()
        for edges in labelled_trees(m):
            tree_count += 1
            probes = []
            for u, v in edges:
                p = list(range(m))
                p[u], p[v] = v, u
                probes.append(p)

            @lru_cache(None)
            def connected_block_count(mask):
                if not mask:
                    return 1
                first = mask & -mask
                answer, block = 0, mask
                while block:
                    if block & first:
                        size = block.bit_count()
                        inside = sum(bool(block & (1 << u) and block & (1 << v))
                                     for u, v in edges)
                        if inside == size - 1:
                            answer += factorial(size - 1) * connected_block_count(mask ^ block)
                    block = (block - 1) & mask
                return answer

            zeros = 0
            for lam in permutations(range(m)):
                raw, _ = packet_case(lam, probes)
                blocks = list(map(set, cycles(dict(enumerate(lam)))))
                predicted = sum(len(c) - 1 - sum(u in c and v in c for u, v in edges)
                                for c in blocks)
                actual = m - rational_rank(raw, m)
                assert actual == predicted
                if len(blocks) == 1:
                    assert actual == 0
                zeros += actual == 0
                checked += 1
            assert zeros == connected_block_count((1 << m) - 1)
            zero_counts[zeros] += 1
        assert tree_count == (1 if m == 1 else m ** (m - 2))
        counts[m] = dict(sorted(zero_counts.items()))
    return checked, counts


def binary_rank(rows):
    basis = {}
    for row in rows:
        while row:
            j = row.bit_length() - 1
            if j in basis:
                row ^= basis[j]
            else:
                basis[j] = row
                break
    return len(basis)


def nested_sphere_tests(max_m):
    """Lens/intersection and cut-region graph checks; not sphere recognition."""
    checked, full_cycles = 0, 0
    for m in range(1, max_m + 1):
        old_circle = tuple([(0, i, A) for i in range(m)]
                           + [(0, i, j) for i in reversed(range(m)) for j in (B, 0)])
        for lam in permutations(range(m)):
            table = {}
            _, nc = packet_case(lam, [], old_circle, table)
            assert nc
            circle, sigma = table["circle"], table["sigma"]
            si, pos = inverse(sigma), {x: i for i, x in enumerate(circle)}
            size = len(circle)
            # A gap is named by its preceding slot.  A lens contains all gaps
            # from its a endpoint up to, but not including, its b endpoint.
            gap_masks, slot_masks = [], []
            for role in (0, 1):
                for i in range(m):
                    lo, hi = pos[role, i, A], pos[role, i, B]
                    span = (hi - lo) % size
                    gap_masks.append({(lo + j) % size for j in range(span)})
                    slot_masks.append({(lo + j) % size for j in range(1, span)})
            assert all(not mask for mask in slot_masks[m:])
            rows = []
            for i in range(m):
                lens = slot_masks[i] | slot_masks[m + i]
                row = 0
                for j in range(m):
                    target = (1, j, 0)
                    source = si[target]
                    assert sigma[source] == target
                    bit = (pos[source] in lens) ^ (pos[target] in lens)
                    assert bit == ((j > i) ^ (lam[j] > i))
                    row |= int(bit) << j
                rows.append(row)
            count_cycles = len(cycles(dict(enumerate(lam))))
            assert binary_rank(rows) == m - count_cycles
            assert rows[-1] == 0
            if count_cycles == 1:
                assert binary_rank(rows[:-1]) == m - 1
                full_cycles += 1

            def region(slot):
                gap = pos[slot]
                return tuple(j for j, mask in enumerate(gap_masks) if gap in mask)

            # Read each actual tube's two sectors from its target foot and the
            # sigma-preimage source foot, using the omitted strip as outer side.
            actual_edges = Counter()
            for role in (0, 1):
                for i in range(m):
                    for key in (A, 0):
                        foot = (role, i, key)
                        edge = tuple(sorted((region(foot), region(si[foot]))))
                        actual_edges[edge] += 1
            old_regions = [tuple(range(i)) for i in range(m + 1)]
            private_regions = [tuple(range(lam[i])) + (m + i,) for i in range(m)]
            expected_edges = Counter()
            for i in range(m):
                expected_edges[tuple(sorted((old_regions[i], old_regions[lam[i]])))] += 2
                expected_edges[tuple(sorted((old_regions[i + 1], private_regions[i])))] += 2
            assert actual_edges == expected_edges
            adjacency = {x: set() for x in old_regions + private_regions}
            for u, v in actual_edges:
                adjacency[u].add(v)
                adjacency[v].add(u)
            unseen, components = set(adjacency), 0
            while unseen:
                todo = [unseen.pop()]
                components += 1
                while todo:
                    for y in adjacency[todo.pop()]:
                        if y in unseen:
                            unseen.remove(y)
                            todo.append(y)
            assert components == count_cycles + 1
            checked += 1
    return checked, full_cycles


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tree-max", type=int, default=4, choices=range(1, 6))
    parser.add_argument("--nested-max", type=int, default=6, choices=range(1, 8))
    args = parser.parse_args()
    total, plane = 0, 0
    for m in range(1, 5):
        ps = list(permutations(range(m)))
        for lam in ps:
            for om in ps:
                _, nc = packet_case(lam, [om])
                total += 1
                plane += nc
    rng = Random(271)
    for m in range(1, 10):
        for _ in range(30):
            lam = list(range(m))
            rng.shuffle(lam)
            probes = []
            for _ in range(rng.randrange(7)):
                p = list(range(m))
                rng.shuffle(p)
                probes.append(p)
            _, nc = packet_case(lam, probes)
            total += 1
            plane += nc
    # Nonconstant valences, identity rows, repeated rows, and partial supports.
    for m in range(1, 7):
        for lam in permutations(range(m)):
            if any(lam[lam[i]] != i for i in range(m)):
                continue
            probes = [list(range(m))]
            for i in range(m - 1):
                p = list(range(m))
                p[i], p[i + 1] = i + 1, i
                probes.append(p)
            if m > 1:
                probes.append(probes[-1])
            _, nc = packet_case(lam, probes)
            total += 1
            plane += nc
    # A genuinely planar nonidentity seed, searched only on its small circle.
    m, om = 2, (1, 0)
    slots = [(0, i, j) for i in range(m) for j in (A, B, 0, 1)]
    found = False
    for tail in permutations(slots[1:]):
        _, nc = packet_case((1, 0), [om], (slots[0], *tail))
        if nc:
            found = True
            plane += 1
            total += 1
            break
    assert found
    tree_cases, profiles = tree_tests(args.tree_max)
    nested_cases, nested_full = nested_sphere_tests(args.nested_max)
    print(f"PASS packet cases={total}; planar-seed refinements={plane}; "
          f"tree/permutation cases={tree_cases}")
    print(f"Connected-block permutation counts (count: number of labelled trees): {profiles}")
    print(f"Nested-lens cases={nested_cases}; full cycles={nested_full}; "
          "intersection rank m-c(lambda) and literal half-tube region graph verified.")
    print("Checked slot arrows, conjugate partitions, signed relators, lengths, lambda inverse, "
          "and exact rational ranks; no tetrahedron or sphere-recognition claim.")


if __name__ == "__main__":
    main()
