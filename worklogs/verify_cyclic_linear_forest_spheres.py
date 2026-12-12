"""Exact small checks for the cyclic row construction. Run with Python 3.10+."""

from itertools import combinations, pairwise, permutations, product


def check(condition, reason):
    if not condition:
        raise ArithmeticError(reason)


def binary_rank(vectors):
    pivots = {}
    for x in vectors:
        while x:
            j = x.bit_length() - 1
            if j not in pivots:
                pivots[j] = x
                break
            x ^= pivots[j]
    return len(pivots)


def modular_rank(vectors, p):
    pivots = {}
    for vec in vectors:
        v = [x % p for x in vec]
        for j in range(len(v)):
            if v[j] == 0:
                continue
            if j not in pivots:
                scale = pow(v[j], -1, p)
                pivots[j] = [(scale * x) % p for x in v]
                break
            v = [(x - v[j] * y) % p for x, y in zip(v, pivots[j])]
    return len(pivots)


def cycle_basis(n, ends):
    """Root paths and each non-tree edge give a simple circuit, also for digons."""
    adjacency = [[] for _ in range(n)]
    for e, (u, v) in enumerate(ends):
        adjacency[u].append((e, v))
        adjacency[v].append((e, u))
    paths = {}
    tree = set()
    component = {}
    for root in range(n):
        if root in paths:
            continue
        stack = [root]
        paths[root] = 0
        component[root] = root
        while stack:
            u = stack.pop()
            for e, v in adjacency[u]:
                if v not in paths:
                    paths[v] = paths[u] ^ (1 << e)
                    component[v] = root
                    tree.add(e)
                    stack.append(v)
    basis = [paths[u] ^ paths[v] ^ (1 << e)
             for e, (u, v) in enumerate(ends) if e not in tree]
    return basis, [component[u] for u in range(n)]


def doubled_genus(ends, stars, component_count):
    """Count boundary cycles of the orientable ribbon graph on actual darts."""
    successor = {}
    for u, star in enumerate(stars):
        darts = [2 * e + (ends[e][1] == u) for e in star]
        check(len(darts) > 0, "isolated vertex in rotation")
        successor.update(zip(darts, darts[1:] + darts[:1]))
    unseen = set(range(2 * len(ends)))
    faces = 0
    while unseen:
        dart = next(iter(unseen))
        faces += 1
        while dart in unseen:
            unseen.remove(dart)
            dart = successor[dart ^ 1]
    return 2 * component_count - len(stars) + len(ends) - faces


def intersection(a, b, ends, stars):
    parity = 0
    for u, star in enumerate(stars):
        lanes = []
        for e in star:
            order = (0, 1) if ends[e][0] == u else (1, 0)
            for lane in order:
                if (a, b)[lane] & (1 << e):
                    lanes.append(lane)
        if len(lanes) == 4:
            parity ^= lanes[0] != lanes[1] and lanes[0] == lanes[2]
    return parity


def order(block, bit, assignment):
    return block[::-1] if bit & assignment else block


class Row:
    def __init__(self, n, forests, i, bits):
        previous = (i - 1) % len(forests)
        self.ends = forests[previous] + forests[i]
        self.basis, components = cycle_basis(n, self.ends)
        self.components = len(set(components))
        self.blocks = []
        self.swaps = []
        for v in range(n):
            left = [j for j, uv in enumerate(forests[previous]) if v in uv]
            right = [j + len(forests[previous]) for j, uv in enumerate(forests[i]) if v in uv]
            first, second = bits.get((previous, v), 0), bits.get((i, v), 0)
            self.blocks.append((left[::-1], right, first, second))
            for block, bit in ((left, first), (right, second)):
                if bit:
                    self.swaps.append((bit, *block))
        self.equations = []
        zero = self.stars(0)
        for j, k in combinations(range(len(self.basis)), 2):
            a, b = self.basis[j], self.basis[k]
            mask = 0
            for bit, e, f in self.swaps:
                if (((a >> e) & (b >> f)) ^ ((a >> f) & (b >> e))) & 1:
                    mask ^= bit
            self.equations.append((j, k, mask, intersection(a, b, self.ends, zero)))

    def stars(self, assignment):
        return [order(left, first, assignment) + order(right, second, assignment)
                for left, right, first, second in self.blocks]

    def check_rotation(self, assignment):
        stars = self.stars(assignment)
        form = [0] * len(self.basis)
        for j, k, mask, constant in self.equations:
            predicted = constant ^ ((mask & assignment).bit_count() % 2)
            measured = intersection(self.basis[j], self.basis[k], self.ends, stars)
            check(predicted == measured, "affine toggle disagrees with crossing lanes")
            if predicted:
                form[j] |= 1 << k
                form[k] |= 1 << j
        genus2 = doubled_genus(self.ends, stars, self.components)
        check(binary_rank(form) == genus2, "affine rank disagrees with face tracing")
        return genus2 == 0


def check_columns(forests, n, bits, assignment):
    r = len(forests)
    for v in range(n):
        ends, bundles = [], []
        for i, forest in enumerate(forests):
            block = []
            for uv in forest:
                if v in uv:
                    block.append(len(ends))
                    ends.append((i, (i + 1) % r))
            bundles.append(order(block, bits.get((i, v), 0), assignment))
        # These are the reverses of all column stars in the ambient convention.
        stars = [bundles[i - 1][::-1] + bundles[i] for i in range(r)]
        check(doubled_genus(ends, stars, 1) == 0, "column link has positive genus")


def check_column_characterization(r):
    """Enumerate every rotation, including rotations outside the prescribed form."""
    def canon(star):
        j = star.index(min(star))
        return tuple(star[j:] + star[:j])

    tested = 0
    for sizes in product((1, 2), repeat=r):
        bundles, ends = [], []
        for i, size in enumerate(sizes):
            bundles.append(tuple(range(len(ends), len(ends)+size)))
            ends.extend([(i, (i+1) % r)]*size)
        allowed = {
            tuple(canon(linear[i-1][::-1] + linear[i]) for i in range(r))
            for linear in product(*(permutations(block) for block in bundles))
        }
        rotations = []
        for i in range(r):
            star = sorted(bundles[i-1] + bundles[i])
            rotations.append([(star[0], *tail) for tail in permutations(star[1:])])
        for rotation in product(*rotations):
            planar = doubled_genus(ends, rotation, 1) == 0
            check(planar == (rotation in allowed), "column characterization failed")
            tested += 1
    return tested


def check_homology(n, forests, labels):
    r = len(forests)
    parts = [(i, c) for i, row in enumerate(labels) for c in sorted(set(row))]
    label_rows = [[int(labels[i][v] == c) for i, c in parts] for v in range(n)]
    square_boundaries = []
    for i, forest in enumerate(forests):
        j = (i + 1) % r
        for u, v in forest:
            vector = [0] * (n * r)
            vector[i*n+u], vector[j*n+u] = 1, -1
            vector[j*n+v], vector[i*n+v] = 1, -1
            square_boundaries.append(vector)
    result = {}
    for p in (2, 3, 5):
        rank = modular_rank(square_boundaries, p)
        actual = ((r-1)*(n-1) - rank, len(square_boundaries) - rank)
        t = modular_rank(label_rows, p)
        check(actual == (len(parts)-t-r+1, n-t), "component-label homology disagrees")
        result[p] = actual
    return result


def paths(*components):
    return [tuple(sorted(edge)) for path in components for edge in pairwise(path)]


def verify(name, n, forests):
    r = len(forests)
    bits, labels = {}, []
    check(r >= 3, "too few rows")
    for i, forest in enumerate(forests):
        for u, v in forest:
            check(0 <= u < v < n, "bad column pair")
        cycles, components = cycle_basis(n, forest)
        check(not cycles, "input contains a cycle")
        labels.append(components)
        for v in range(n):
            deg = sum(v in uv for uv in forest)
            check(deg in (1, 2), "not an isolate-free linear forest")
            if deg == 2:
                bits[i, v] = 1 << len(bits)
    homology = check_homology(n, forests, labels)
    rows = [Row(n, forests, i, bits) for i in range(r)]
    rowwise, planar = [0]*r, 0
    for assignment in range(1 << len(bits)):
        check_columns(forests, n, bits, assignment)
        passes = [row.check_rotation(assignment) for row in rows]
        rowwise = [total + flag for total, flag in zip(rowwise, passes)]
        planar += all(passes)
    equations = [(mask, constant) for row in rows for _, _, mask, constant in row.equations]
    rank = binary_rank(mask for mask, _ in equations)
    augmented = binary_rank((mask << 1) | c for mask, c in equations)
    expect = 0 if rank < augmented else 1 << (len(bits) - rank)
    check(planar == expect, "affine solution count disagrees")
    print(f"{name}: {planar}/{1 << len(bits)} jointly planar; rowwise {rowwise}; "
          f"(b1,b2) over F2,F3,F5 {list(homology.values())}")
    return planar, rowwise, homology


def main():
    print(f"column stars: {check_column_characterization(3)} full rotation systems")
    matching = paths((0, 1), (2, 3))
    check(verify("parallel digons", 4, [matching]*3)[0] == 1, "digon case")
    triple = [paths((0, 1, 2, 3)), paths((0, 2, 3, 1)), paths((3, 0, 1, 2))]
    count, rowwise, _ = verify("incompatible overlapping paths", 4, triple)
    check(count == 0 and rowwise == [8]*3, "joint incompatibility")
    check(verify("three identical paths", 4, [triple[0]]*3)[0] == 4, "parallel paths")
    matchings = [matching, paths((0, 2), (1, 3)), paths((0, 3), (1, 2))]
    _, _, h = verify("three perfect matchings", 4, matchings)
    check(h == {2: (1, 1), 3: (0, 0), 5: (0, 0)}, "characteristic-two defect")
    four_rows = [paths((i, i+1), tuple(j for j in range(5) if j not in (i, i+1)))
                 for i in range(4)]
    count, _, h = verify("acyclic four-row example", 5, four_rows)
    check(count == 2 and set(h.values()) == {(0, 0)}, "acyclic planar case")
    # The first two forests partition all nine edges of K_{3,3}.
    kuratowski = [paths((0, 3, 1, 4, 2, 5)), paths((4, 0, 5, 1), (2, 3)),
                  paths((0, 1), (2, 4), (3, 5))]
    count, rowwise, _ = verify("K3,3 row", 6, kuratowski)
    check(count == 0 and rowwise[1] == 0, "nonplanar K3,3 case")


if __name__ == "__main__":
    main()
