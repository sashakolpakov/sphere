"""Check five-side common-power sphere lifts and count all roots on a triangle chart."""

from itertools import permutations, product
from math import comb, factorial

from verify_clock_square_pairings import cycles, polygon_table
from verify_cyclic_linear_forest_spheres import modular_rank
from verify_ternary_square_triangle_test import compose, inverse, presentation
from verify_tree_shore_positive_cycles import native_table


def relative(left, right):
    return compose(inverse(left), right)


def connected(*generators):
    reached = {0}
    queue = [0]
    for i in queue:
        for p in generators:
            j = p[i]
            if j not in reached:
                reached.add(j)
                queue.append(j)
    return len(reached) == len(generators[0])


def orbit_names(left, right):
    names = {}
    for start in range(len(left)):
        if start in names:
            continue
        names[start] = start
        stack = [start]
        while stack:
            i = stack.pop()
            for nxt in (left[i], right[i]):
                if nxt not in names:
                    names[nxt] = start
                    stack.append(nxt)
    return names


def boundary_euler(rows):
    j = len(rows[0])
    return (2 - len(rows)) * j + sum(len(cycles(relative(a, b)))
                                     for a, b in zip(rows, rows[1:] + rows[:1]))


def interpolate(left, right, reference):
    """Join cycles of reference^-1 left along faces between left and right."""
    current = list(left)
    while True:
        current_cycles = cycles(relative(reference, current))
        if len(current_cycles) == 1:
            return tuple(current)
        which = {i: k for k, c in enumerate(current_cycles) for i in c}
        faces = cycles(relative(current, right))
        i, j = next((c[0], v) for c in faces for v in c if which[c[0]] != which[v])
        current[i], current[j] = current[j], current[i]


def lift(row, d, shifts=None):
    j = len(row)
    if shifts is None:
        shifts = (0,) * j
    return tuple(j * ((s + shifts[i]) % d) + target
                 for s in range(d) for i, target in enumerate(row))


def power(permutation, exponent):
    out = tuple(range(len(permutation)))
    while exponent:
        if exponent & 1:
            out = compose(permutation, out)
        permutation = compose(permutation, permutation)
        exponent //= 2
    return out


def group(rows, partner, omit=None):
    keep = [i for i in range(len(partner)) if i != omit]
    nums = {i: k for k, i in enumerate(keep)}
    words = [[(nums[i], 1) for i in c]
             for row in rows for c in cycles(relative(partner, row)) if omit not in c]
    result = presentation(len(keep), words)
    result.simplify()
    return result


def common_power_example(a, b, p, d, physical=False):
    j = len(p)
    ident = tuple(range(j))
    c = interpolate(a, b, ident)
    e = interpolate(b, ident, p)
    rows = (ident, a, c, b, e)
    assert boundary_euler(rows) == 2
    assert len(cycles(c)) == len(cycles(relative(e, p))) == 1
    shifts = (1,) + (0,) * (j - 1)
    outside = tuple(lift(r, d, shifts if k == 2 else None) for k, r in enumerate(rows))
    partner = lift(p, d, shifts)
    clock, root = relative(outside[0], outside[2]), relative(outside[4], partner)
    rotation = tuple((i + j) % (j * d) for i in range(j * d))
    assert boundary_euler(outside) == 2
    assert len(cycles(clock)) == len(cycles(root)) == 1
    assert power(clock, j) == power(root, j) == rotation
    original = native_table(a, relative(p, b), p)
    assert original.isValid() and not original.isIdeal()
    old = group(rows, p)
    punctured = group(rows, p, omit=0)
    assert str(old.abelianisation()) == str(punctured.abelianisation())
    upstairs = group(outside, partner)
    if original.isSphere():
        assert old.countGenerators() == punctured.countGenerators() == upstairs.countGenerators() == 0
    if physical:
        actual = polygon_table(partner, outside)
        actual.simplify()
        assert actual.isValid() and not actual.isIdeal()
        assert actual.isSphere() == original.isSphere()
        base_h1 = original.homology()
        target = actual.homology()
        assert target.rank() == d * base_h1.rank()
        for prime in (2, 3, 5):
            assert target.torsionRank(prime) == d * base_h1.torsionRank(prime)


def contracted_cases(j):
    perms = list(permutations(range(j)))
    for a, b, p in product(perms, repeat=3):
        pairs = [(a, b), (a, p), (b, p), (relative(p, a), relative(p, b))]
        if all(connected(u, v) and len(cycles(u)) + len(cycles(v))
               + len(cycles(relative(u, v))) == j + 2 for u, v in pairs):
            yield a, b, p


def edge_paths(rows, partner):
    returns = [relative(partner, row) for row in rows]
    corners = [orbit_names(returns[k - 1], f) for k, f in enumerate(returns)]
    edges, adjacency = [], {}
    for k, f in enumerate(returns):
        nxt = (k + 1) % len(rows)
        for part in cycles(f):
            i = part[0]
            u, v = (k, corners[k][i]), (nxt, corners[nxt][i])
            eid = len(edges)
            edges.append((k, part))
            adjacency.setdefault(u, []).append((v, eid, 1))
            adjacency.setdefault(v, []).append((u, eid, -1))
            if k == 2 and 0 in part:
                start, goal = u, v
    vectors = []
    def visit(at, visited, path):
        if at == goal:
            vectors.append(tuple(path.get(i, 0) for i in range(len(edges))))
            return
        for nxt, edge, sign in adjacency[at]:
            if nxt not in visited:
                visit(nxt, visited | {nxt}, {**path, edge: sign})
    visit(start, {start}, {})
    return edges, vectors


def check_path_test(rows, partner, d, outside):
    j = len(partner)
    edges, paths = edge_paths(rows, partner)
    powers = {2: [(2, 2)], 3: [(3, 3)], 4: [(2, 4)], 6: [(2, 2), (3, 3)]}[d]
    expected = 1
    for _, a in powers:
        expected *= sum(sum(x for x, (k, _) in zip(path, edges) if k == 0) % a == a - 1
                        for path in paths)
    coherent = {tuple(x % d for x in path) for path in paths}
    passed = mixed = 0
    for leading in product(range(d), repeat=j - 1):
        shifts = leading + ((1 - sum(leading)) % d,)
        w = tuple((int(k == 2 and 0 in part) - sum(shifts[i] for i in part)) % d
                  for k, part in edges)
        rank_passes = all(modular_rank([[int(i in part) for i in range(j)]
                                        for value, (_, part) in zip(w, edges) if not value % a],
                                       p) == j for p, a in powers)
        if rank_passes:
            passed += 1
            if w not in coherent:
                mixed += 1
                table = polygon_table(lift(partner, d, shifts), outside)
                assert not table.isSphere()
    assert passed == expected
    return passed, mixed


def reduced_base_group(rows, t):
    ident, a, c, b, e = rows
    j = len(t)
    if any(len(cycles(w)) + len(cycles(relative(t, w))) != j + 1
           for w in (relative(e, ident), relative(e, b))):
        return None
    parts = cycles(b)
    height = {i: k for k, part in enumerate(parts) for i in part}
    partner = compose(e, t)
    words = []
    for row in (a, c):
        for part in cycles(relative(partner, row)):
            word = []
            for i in part:
                for k, sign in ((height[t[i]], -1), (height[i], 1)):
                    if k:
                        word.append((k - 1, sign))
            words.append(word)
    result = presentation(len(parts) - 1, words)
    result.simplify()
    return result


def check_block_order_projection(j, d):
    """Compare the set of passing block orders, including noncanonical roots."""
    ident = tuple(range(j))
    pivot = (1,) + (0,) * (j - 1)
    seen = set()
    trials = successes = rank_passes = mixed = 0
    for a, b, p in contracted_cases(j):
        c, e = interpolate(a, b, ident), interpolate(b, ident, p)
        rows = (ident, a, c, b, e)
        if rows in seen:
            continue
        seen.add(rows)
        outside = tuple(lift(r, d, pivot if k == 2 else None) for k, r in enumerate(rows))
        for t in permutations(range(j)):
            if len(cycles(t)) != 1:
                continue
            base_partner = compose(e, t)
            base_success = polygon_table(base_partner, rows).isSphere()
            reduced = reduced_base_group(rows, t)
            if reduced is None:
                assert not base_success
            else:
                assert reduced.abelianisation() == group(rows, base_partner).abelianisation()
                assert (reduced.countGenerators() == 0) == base_success
            if base_success:
                count, split = check_path_test(rows, base_partner, d, outside)
                rank_passes += count
                mixed += split
            passing = False
            for leading in product(range(d), repeat=j - 1):
                shifts = leading + ((1 - sum(leading)) % d,)
                actual = polygon_table(lift(base_partner, d, shifts), outside).isSphere()
                trials += 1
                successes += actual
                passing |= actual
                if shifts == pivot:
                    assert actual == base_success
            assert passing == base_success
        if len(seen) == 5:
            break
    return len(seen), trials, successes, rank_passes, mixed


def count_triangle(j, d, block=2, physical=False):
    assert j % block == 0
    common = tuple((i + j) % (d * j) for i in range(d * j))
    clock = tuple((i + 1) % (d * j) for i in range(d * j))
    adjacent = lift(tuple(i - i % block + (i + 1) % block for i in range(j)), d)
    hits = roots = 0
    for downstairs in permutations(range(j)):
        if len(cycles(downstairs)) != 1:
            continue
        for leading in product(range(d), repeat=j - 1):
            shifts = leading + ((1 - sum(leading)) % d,)
            root = lift(downstairs, d, shifts)
            assert power(root, j) == common
            partner = compose(adjacent, root)
            roots += 1
            success = len(cycles(partner)) + len(cycles(relative(partner, clock))) == d * j + 1
            if physical:
                table = native_table(clock, relative(partner, adjacent), partner)
                assert table.isSphere() == success
                swap = (1, 0) + tuple(range(2, d * j))
                symmetric_table = native_table(clock, relative(partner, swap), partner)
                assert symmetric_table.isSphere() == success
            if success:
                hits += 1
    n = j // block
    expected = block ** (n - 1) * comb(j, n)
    assert roots == factorial(j - 1) * d ** (j - 1) and hits == expected
    return roots, hits


def check_arbitrary_offsets(j, d):
    """Enumerate partners first, then test every commuting offset separately."""
    base_clock = tuple((i + 1) % j for i in range(j))
    clock = tuple((i + 1) % (j * d) for i in range(j * d))
    rotation = power(clock, j)
    base = list(permutations(range(j)))
    base_counts = [(p, len(cycles(p)), len(cycles(relative(p, base_clock)))) for p in base]
    lifts = [(p, shifts, lift(p, d, shifts))
             for p in base for shifts in product(range(d), repeat=j)]
    successes = [x for _, _, x in lifts
                 if len(cycles(x)) + len(cycles(relative(x, clock))) == j * d + 1]
    assert len(successes) == comb(2 * j, j)
    for e, shifts, offset in lifts:
        hits = 0
        for x in successes:
            root = relative(offset, x)
            if len(cycles(root)) == 1 and power(root, j) == rotation:
                hits += 1
        total = sum(shifts) % d
        expected = sum((left if total == 0 else right if total == d - 1 else 0)
                       for p, left, right in base_counts
                       if left + right == j + 1 and len(cycles(relative(e, p))) == 1)
        assert expected == hits
    return len(lifts), len(successes)


if __name__ == "__main__":
    for j in (1, 2, 3, 4):
        count = 0
        checked_nonsphere = False
        for a, b, p in contracted_cases(j):
            nonsphere = False
            if not checked_nonsphere:
                original = native_table(a, relative(p, b), p)
                nonsphere = not original.isSphere()
            common_power_example(a, b, p, 2, physical=count < 3 or nonsphere)
            checked_nonsphere |= nonsphere
            count += 1
        print(f"j={j}: {count} contracted tables, nonsphere included={checked_nonsphere}", flush=True)
    for j, d, block in ((2, 2, 2), (2, 3, 2), (3, 4, 3), (4, 2, 2), (4, 3, 2),
                        (4, 2, 4), (6, 2, 2), (6, 2, 3), (6, 3, 3), (8, 2, 2)):
        result = count_triangle(j, d, block, physical=j <= 4)
        print(f"j={j}, d={d}, block={block}: candidate and successful full roots {result}", flush=True)
    for j, d in ((2, 5), (3, 4), (4, 3)):
        print(f"j={j}, d={d}: offsets and distinct successes {check_arbitrary_offsets(j, d)}",
              flush=True)
    for j, d in ((3, 2), (3, 3), (3, 4), (3, 6), (4, 2), (4, 6)):
        print(f"j={j}, d={d}: charts, roots, spheres, rank passes, mixed paths "
              f"{check_block_order_projection(j, d)}",
              flush=True)
