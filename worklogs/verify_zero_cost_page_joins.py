"""Verify both dipoles and the exact common reduction in the native page join."""

from collections import Counter
from functools import cache
from itertools import combinations, permutations, product

from verify_planar_anchor_schreier_lifts import connected_planar, relative, sphere
from verify_two_planar_pages import cycles


@cache
def is_sphere(rows):
    return sphere(rows)


def components(perms):
    """The identity row identifies both shores, so positive row generators suffice."""
    unseen = set(range(len(perms[0])))
    result = []
    while unseen:
        component = set()
        stack = [min(unseen)]
        while stack:
            a = stack.pop()
            if a not in component:
                component.add(a)
                stack.extend(p[a] for p in perms)
        result.append(frozenset(component))
        unseen -= component
    return set(result)


def join_sites(rows, page):
    other = rows[5 - page]  # Page colours are 2 and 3.
    comps = components((rows[1], rows[page]))
    return [u for comp in comps for u in sorted(comp) if other[u] not in comp]


def cancel(rows, u, v):
    """Delete black u, white v and bypass their neighbours by colour."""
    result = []
    for row in rows:
        joined = tuple(row[u] if old == v else old for j, old in enumerate(row) if j != u)
        assert set(joined) == set(range(len(row))) - {v}
        result.append(joined)
    return tuple(result)


def swap_outputs(row, a, b):
    result = list(row)
    result[a], result[b] = result[b], result[a]
    return tuple(result)


@cache
def verify_join(rows, page, u):
    other = 5 - page
    v = rows[other][u]
    a = rows[page]
    p = a.index(v)
    old_comps = components((rows[1], a))
    origin, = (c for c in old_comps if u in c)
    dest, = (c for c in old_comps if v in c)
    assert origin != dest and p in dest
    assert [c for c, row in enumerate(rows) if row[u] == v] == [other]
    new_page = swap_outputs(a, u, p)
    new = tuple(new_page if c == page else row for c, row in enumerate(rows))
    assert {c for c, row in enumerate(new) if row[u] == v} == {page, other}
    assert u != v and rows[1][u] != v  # Distinct complementary (id,J) residues.
    assert components((rows[1], new_page)) == (old_comps - {origin, dest}) | {origin | dest}
    assert len(cycles(new_page)) == len(cycles(a)) - 1

    common = cancel(rows, u, v)
    assert common == cancel(new, u, v)
    # Regina expects the remaining white shore to start at zero again.
    normalized = tuple(tuple(y - (y > v) for y in row) for row in common)
    assert is_sphere(rows) and is_sphere(normalized) and is_sphere(new)
    return new


def check_complete_join(rows, order):
    start = rows
    steps = []
    for page in order:
        count = 0
        while sites := join_sites(rows, page):
            rows = verify_join(rows, page, min(sites))
            count += 1
        steps.append(count)
    for page in order:
        assert connected_planar((rows[0], rows[1], rows[page]))
        # Every inverse page permutation belongs to the indicated noncrossing interval.
        assert (len(cycles(start[page])) + len(cycles(relative(start[page], rows[page])))
                == len(rows[page]) + len(cycles(rows[page])))
    return steps


def run(n, candidates):
    identity = tuple(range(n))
    matching = tuple(i ^ 1 for i in identity)
    counts = Counter()
    for a, d in product(candidates, repeat=2):
        rows = (identity, matching, a, d)
        if not is_sphere(rows):
            continue
        counts["sphere inputs"] += 1
        for page in (2, 3):
            for u in join_sites(rows, page):
                verify_join(rows, page, u)
                counts["eligible first joins"] += 1
        for order in ((2, 3), (3, 2)):
            both = check_complete_join(rows, order)
            if all(both):
                counts["runs changing both pages"] += 1
    return counts


def main():
    totals = Counter()
    for n in (2, 4, 6):
        darts = tuple(range(n))
        candidates = (list(permutations(darts)) if n < 6 else
                      [darts] + [swap_outputs(darts, a, b) for a, b in combinations(darts, 2)])
        counts = run(n, candidates)
        totals.update(counts)
        print(f"{n} darts, {len(candidates)**2} inputs: {dict(counts)}")
    assert totals["eligible first joins"] and totals["runs changing both pages"]
    print(f"{verify_join.cache_info().misses} distinct dipole moves through identical reduced tables")


if __name__ == "__main__":
    main()
