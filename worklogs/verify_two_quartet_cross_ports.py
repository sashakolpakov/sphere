"""Verify component inflow and suffix loss after two disjoint quartet switches."""

from itertools import permutations, product

from verify_fixed_paired_prefix_transfer import fixed_prefixes
from verify_fixed_quartet_factorization import native_passes
from verify_tree_shore_positive_cycles import compose, inverse


def left_swap(row, i, j):
    return tuple(j if x == i else i if x == j else x for x in row)


def cycle(row, root):
    result = [root]
    while row[result[-1]] != root:
        result.append(row[result[-1]])
    return result


def orbit(rows, root):
    found = {root}
    queue = [root]
    while queue:
        site = queue.pop()
        for row in rows:
            target = row[site]
            if target not in found:
                found.add(target)
                queue.append(target)
    return found


def passing_moves(old, fresh, counts):
    n = len(old)
    i, j = n-1, n+3
    r0, t0 = fixed_prefixes(n//4)
    r, t = fixed_prefixes(n//4+1)
    q1 = left_swap(old + tuple(n+x for x in fresh), i, j)
    u0 = compose(t0, old)
    u1 = compose(t, q1)
    assert u1[:n] == u0
    outcomes = []
    for x in range(i):
        for y in range(n, j):
            q2 = left_swap(q1, x, y)
            if not native_passes(q2):
                continue
            s1, s2 = inverse(q1)[x], inverse(q1)[y]
            u2 = compose(t, q2)
            split = []
            for side in range(2):
                p0, p1, p2 = (compose(f, q) if side else q for f, q in ((r0, old), (r, q1), (r, q2)))
                start, end = (r[i], r[j]) if side else (i, j)
                entered = r[x] if side else x
                initial = cycle(p0, start)
                new = set(cycle(p2, end))
                g0 = orbit((p0, u0), start)
                g1 = orbit((p1, u1), end)
                g2 = orbit((p2, u2), end)
                assert g1 & set(range(n)) == g0 and g1 <= g2
                divided = s2 in cycle(p1, s1)
                split.append(divided)
                if divided:
                    assert new & set(range(n)) == set(initial[initial.index(entered):])
                else:
                    assert s1 not in orbit((p1, u1), s2)
                    assert ((new - set(initial)) & set(range(n))).isdisjoint(g0)
            assert any(split)
            counts[tuple(split)] = counts.get(tuple(split), 0) + 1
            outcomes.append(q2)
    return outcomes


if __name__ == "__main__":
    fixtures = [q for q in permutations(range(4)) if native_passes(q)]
    counts = {}
    next_rows = set()
    for a, b in product(fixtures, repeat=2):
        next_rows.update(passing_moves(a, b, counts))
    for old in sorted(next_rows)[::max(1, len(next_rows)//12)]:
        for fresh in fixtures[::4]:
            passing_moves(old, fresh, counts)
    assert set(counts) == {(True, True), (False, True), (True, False)}
    print(f"Certified rooted changes in the two-split and one-split cases: {counts}")
