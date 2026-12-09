"""Check the symmetric face test and the two-pole partition inverse with Regina."""

import argparse
from collections import Counter
from itertools import combinations, permutations, product

from verify_planar_anchor_schreier_lifts import extend, orbit, relative, sphere


def residues(rows, colours):
    root, *rest = colours
    generators = [relative(rows[root], rows[c]) for c in rest]
    remaining = set(range(len(rows[root])))
    result = []
    while remaining:
        component = orbit(min(remaining), generators)
        result.append(component)
        remaining -= component
    return result


def classify(rows, k, sources):
    external = sorted(sources)
    shared = []
    for i, j in combinations(external, 2):
        sites = orbit(sources[i], [relative(rows[i], rows[j])])
        if sources[j] in sites:
            shared.append({i, j})
    if len(shared) == 3:
        return "triangle", None
    if len(shared) < 2:
        return "disconnected", None
    middle, = set.intersection(*shared)
    j, l = [c for c in external if c != middle]
    vertices = residues(rows, (j, l, k))
    allowed = not any({sources[j], sources[l]} <= vertex for vertex in vertices)
    return ("slit" if allowed else "repeated endpoint"), middle


def enlarge(rows, sources):
    return [extend(row, sources.get(c)) for c, row in enumerate(rows)]


def exhaustive(n):
    perms = list(permutations(range(n)))
    counts = Counter()
    for other in product(perms, repeat=3):
        rows = [perms[0], *other]
        if not sphere(rows):
            continue
        counts["parents"] += 1
        for k in range(4):
            external = [c for c in range(4) if c != k]
            for sites in product(range(n), repeat=3):
                sources = dict(zip(external, sites))
                kind, _ = classify(rows, k, sources)
                result = enlarge(rows, sources)
                assert sphere(result) == (kind in {"triangle", "slit"}), (rows, k, sites)
                if kind == "slit":
                    assert any({n, sites[0]} <= comp for comp in residues(result, external))
                counts[kind] += 1
    return counts


def suspension():
    # The dual of the octahedral link is the cube. Bits name the three colours.
    even = [v for v in range(8) if v.bit_count() % 2 == 0]
    odd = [v for v in range(8) if v not in even]
    r = len(even)
    rows = []
    for c in range(3):
        plus = [odd.index(v ^ (1 << c)) for v in even]
        rows.append(tuple(plus + [r + plus.index(v) for v in range(r)]))
    rows.append(tuple(range(r, 2 * r)) + tuple(range(r)))
    return rows, set(range(r)), set(range(r, 2 * r))


def partition(rows, colours, sites):
    return {frozenset(block & sites) for block in residues(rows, colours) if block & sites}


def pole_sequences():
    rows, working, original = suspension()
    assert sphere(rows)
    paths = Counter()
    # Keep all allowed first moves, then check a path with each possible
    # endpoint colour in each child. The mathematical count uses no sampling.
    def recurse(table, active, depth):
        if depth == 3:
            return
        seen = set()
        for sites in product(sorted(active), repeat=3):
            sources = dict(enumerate(sites))
            kind, middle = classify(table, 3, sources)
            if kind != "slit" or (depth and middle in seen):
                continue
            seen.add(middle)
            next_rows = enlarge(table, sources)
            assert sphere(next_rows)
            new_site = len(table[0])
            assert residues(next_rows, (0, 1, 2)) == [active | {new_site}, original]
            assert all(next_rows[c][u] == rows[c][u] for c in range(3) for u in original)
            for c in range(3):
                colours = tuple(d for d in range(4) if d != c)
                expected = partition(table, colours, original)
                if c == middle:
                    ends = [sources[d] for d in range(3) if d != c]
                    involved = [block & original for block in residues(table, colours)
                                if any(end in block for end in ends)]
                    assert len(involved) == 2 and all(involved)
                    left, right = map(frozenset, involved)
                    expected = (expected - {left, right}) | {left | right}
                assert partition(next_rows, colours, original) == expected
            paths[depth + 1] += 1
            recurse(next_rows, active | {new_site}, depth + 1)
    recurse(rows, working, 0)
    return paths


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--size", type=int, default=3)
    args = parser.parse_args()
    if args.size < 1:
        parser.error("size must be positive")
    print("Three-face cuts", exhaustive(args.size))
    print("Opposite-pole inverse by depth", pole_sequences())
