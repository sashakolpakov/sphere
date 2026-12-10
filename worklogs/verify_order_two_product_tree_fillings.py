"""Exact order-two meridian transport on mirrored product trees.

Every piece has one pre-existing order-two exceptional fibre. Internal
interfaces are annular and exchange the two mirror eigenaxes. Each piece
has an odd number of external Mobius cuffs. The checker constructs both
output meridians, tests actual integral gluing matrices in different
section gauges, and independently computes the full closed H1 matrix.

Negative controls use odd or fibre-preserving interfaces. Exhausting the
three nonzero slope classes modulo two covers ALL primitive Dehn slopes
for their mod-two homology test, not just the constructive slope palette.

  python3 -B worklogs/verify_order_two_product_tree_fillings.py
  PYTHONPATH=/tmp/tetra-regina-runtime /opt/homebrew/bin/python3.14 -B \
    worklogs/verify_order_two_product_tree_fillings.py --regina

Standard-library checks do not recognize whole-tree manifolds. Optional
Regina recognizes actual CLOSED LOCAL Seifert fixtures as spheres. No
files are generated. Doubled centres below are integers, not slopes.
"""

import argparse
from fractions import Fraction
from itertools import combinations, product
from math import gcd


def determinant(matrix):
    """Exact Bareiss elimination, with row swaps."""
    a = [list(row) for row in matrix]
    n, previous, sign = len(a), 1, 1
    assert all(len(row) == n for row in a)
    if not n:
        return 1
    for i in range(n - 1):
        pivot = next((j for j in range(i, n) if a[j][i]), None)
        if pivot is None:
            return 0
        if pivot != i:
            a[i], a[pivot] = a[pivot], a[i]
            sign = -sign
        value = a[i][i]
        for j in range(i + 1, n):
            for k in range(i + 1, n):
                numerator = value * a[j][k] - a[j][i] * a[i][k]
                assert numerator % previous == 0
                a[j][k] = numerator // previous
            a[j][i] = 0
        previous = value
    return sign * a[-1][-1]


def rank_mod_two(matrix):
    rows = [sum((value % 2) << j for j, value in enumerate(row)) for row in matrix]
    pivots = {}
    for row in rows:
        while row:
            j = row.bit_length() - 1
            if j in pivots:
                row ^= pivots[j]
            else:
                pivots[j] = row
                break
    return len(pivots)


def normalized(v):
    divisor = gcd(*v)
    assert divisor
    result = tuple(x // divisor for x in v)
    return result if next(x for x in result if x) > 0 else tuple(-x for x in result)


def centres(types, gauge):
    """Return (exceptional beta, actual doubled centres), with sum zero."""
    assert sum(types) % 2 == 1
    shifts = (
        [0] * len(types),
        [(-1) ** i for i in range(len(types))],
        [2 - i for i in range(len(types))],
        [i - 3 for i in range(len(types))],
    )[gauge % 4]
    actual = [odd + 2 * shift for odd, shift in zip(types, shifts)]
    beta = -sum(actual)
    assert beta % 2 and beta + sum(actual) == 0
    return beta, actual


def section(twice_centre, twice_shift):
    assert (twice_centre + twice_shift) % 2 == 0
    return 1, (twice_centre + twice_shift) // 2


def interface(source, target, swap=True):
    """Integral mirror map in (section,fibre) coordinates; determinant -1."""
    assert source % 2 == target % 2
    a = 2 if source % 2 else 1
    left, right = Fraction(source, 2), Fraction(target, 2)
    if swap:
        raw = ((-a * left, Fraction(a)), (Fraction(1, a) - a * left * right, a * right))
    else:
        raw = ((Fraction(1), Fraction(0)), (left + right, Fraction(-1)))
    assert all(x.denominator == 1 for row in raw for x in row)
    matrix = tuple(tuple(int(x) for x in row) for row in raw)
    assert determinant(matrix) == -1
    return matrix


def apply(matrix, vector):
    return normalized(tuple(sum(a * b for a, b in zip(row, vector)) for row in matrix))


def shifts(children, odd_external, even_external, target):
    """Double every deviation. Their sum is target, which is +/-1."""
    assert target in (-1, 1) and odd_external % 2 == 1
    signs = [1] * (children // 2) + [-1] * (children // 2)
    if children % 2:
        signs.append(target)
    child_shifts = [4 * sign for sign in signs]
    special = -3 * target if children % 2 else target
    odd_shifts = [special] + [1, -1] * ((odd_external - 1) // 2)
    result = child_shifts + odd_shifts + [0] * even_external
    assert sum(result) == target
    assert all(abs(x) == 4 for x in child_shifts)
    assert sum(abs(x) == 3 for x in odd_shifts) <= 1
    return result


def local_relations(beta, actual, fillings):
    """Columns f, exceptional section, actual sections. None leaves an output."""
    width = len(actual) + 2
    rows = [[0] + [1] * (width - 1), [beta, 2] + [0] * len(actual)]
    for i, slope in enumerate(fillings):
        if slope is not None:
            row = [0] * width
            row[0], row[i + 2] = slope[1], slope[0]
            rows.append(row)
    return rows


def output_meridian(rows, port):
    width = len(rows[0])
    assert len(rows) == width - 1
    kernel = [
        (-1) ** j * determinant([row[:j] + row[j + 1 :] for row in rows])
        for j in range(width)
    ]
    assert gcd(*kernel) == 1  # H1 is Z with no finite summand.
    assert all(sum(a * b for a, b in zip(row, kernel)) == 0 for row in rows)
    return normalized((kernel[0], -kernel[port + 2]))


def local_checks(native):
    regina = None
    if native:
        try:
            from regina import engine as regina
        except ImportError:
            import regina
    count, native_keys = 0, set()
    for children, odd, even, gauge, epsilon in product(
        range(6), (1, 3, 5), range(3), range(4), (-1, 1)
    ):
        types = [0] * (children + 1) + [1] * odd + [0] * even
        beta, actual = centres(types, gauge)
        deviations = shifts(children, odd, even, -epsilon)
        fillings = [None] + [section(c, d) for c, d in zip(actual[1:], deviations)]
        got = output_meridian(local_relations(beta, actual, fillings), 0)
        assert got == (2, actual[0] + epsilon)
        for target in range(-4, 5, 2):
            matrix = interface(actual[0], target)
            assert apply(matrix, got) == section(target, 4 * epsilon)
        # The invariant annular section at the output meets its meridian once.
        closing = section(actual[0], 0)
        assert abs(got[0] * closing[1] - got[1] * closing[0]) == 1
        fillings[0] = closing
        assert abs(determinant(local_relations(beta, actual, fillings))) == 1
        count += 1
        key = beta, sum(slope[1] for slope in fillings)
        if regina is not None and key not in native_keys:
            space = regina.SFSpace()
            space.insertFibre(2, beta)
            space.insertFibre(1, key[1])
            tri = space.construct()
            tri.simplify()
            assert tri.isValid() and tri.isClosed() and tri.isSphere()
            native_keys.add(key)
    return count, len(native_keys)


def global_relations(pieces, edges, external, closed=True):
    """Assemble original piece relations and actual interface maps directly."""
    offsets, width = [], 0
    for _beta, actual in pieces:
        offsets.append(width)
        width += len(actual) + 2
    rows = []
    for v, (beta, actual) in enumerate(pieces):
        local = local_relations(beta, actual, [None] * len(actual))
        for relation in local:
            row = [0] * width
            row[offsets[v] : offsets[v] + len(relation)] = relation
            rows.append(row)
    for a, pa, b, pb, swap in edges:
        matrix = interface(pieces[a][1][pa], pieces[b][1][pb], swap)
        fa, sa = offsets[a], offsets[a] + pa + 2
        fb, sb = offsets[b], offsets[b] + pb + 2
        for source, col in ((sa, 0), (fa, 1)):
            row = [0] * width
            row[source] = 1
            row[sb] -= matrix[0][col]
            row[fb] -= matrix[1][col]
            rows.append(row)
    for (v, p), (a, b) in external.items():
        row = [0] * width
        row[offsets[v]], row[offsets[v] + p + 2] = b, a
        rows.append(row)
    assert len(rows) == width if closed else len(rows) <= width
    return rows


def tree_check(tree, odd, even, gauge, target):
    n = len(tree) + 1
    ports = [[] for _ in range(n)]
    edges = []
    for a, b in tree:
        pa, pb = len(ports[a]), len(ports[b])
        ports[a].append((b, pb))
        ports[b].append((a, pa))
        edges.append((a, pa, b, pb, True))
    pieces = [
        centres([0] * len(row) + [1] * odd[v] + [0] * even[v], gauge + v)
        for v, row in enumerate(ports)
    ]
    assert all(len(actual) >= 2 for _beta, actual in pieces)
    external, seen, larger_shifts = {}, set(), 0

    def visit(v, parent_port, required):
        nonlocal larger_shifts
        assert v not in seen
        seen.add(v)
        children = [p for p in range(len(ports[v])) if p != parent_port]
        # Nonroot required is its output epsilon; root required is total deviation.
        desired_sum = required if parent_port is None else -required
        deviations = shifts(len(children), odd[v], even[v], desired_sum)
        larger_shifts += sum(abs(d) == 3 for d in deviations)
        order = children + list(range(len(ports[v]), len(pieces[v][1])))
        fillings = [None] * len(pieces[v][1])
        for p, deviation in zip(order, deviations):
            slope = section(pieces[v][1][p], deviation)
            fillings[p] = slope
            if p < len(ports[v]):
                other, other_port = ports[v][p]
                epsilon = deviation // 4
                child_meridian = (2, pieces[other][1][other_port] + epsilon)
                matrix = interface(pieces[other][1][other_port], pieces[v][1][p])
                assert apply(matrix, child_meridian) == slope
                visit(other, other_port, epsilon)
            else:
                external[v, p] = slope
        beta, actual = pieces[v]
        rows = local_relations(beta, actual, fillings)
        if parent_port is None:
            assert abs(determinant(rows)) == 1
        else:
            assert output_meridian(rows, parent_port) == (
                2,
                actual[parent_port] + required,
            )

    visit(0, None, target)
    assert len(seen) == n
    rows = global_relations(pieces, edges, external)
    assert abs(determinant(rows)) == 1
    assert rank_mod_two(rows) == len(rows)
    return larger_shifts


def tree_checks():
    shapes = [
        [],
        [(0, 1)],
        [(0, 1), (1, 2)],
        [(0, i) for i in range(1, 4)],
        [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)],
        [(i, i + 1) for i in range(7)],
    ]
    count, maximum = 0, 0
    for tree in shapes:
        n = len(tree) + 1
        for pattern, gauge, target in product(range(3), range(4), (-1, 1)):
            odd = [1 if pattern == 0 else 1 + 2 * ((v + pattern) % 3) for v in range(n)]
            even = [int(pattern == 2 or n == 1) for _ in range(n)]
            maximum = max(maximum, tree_check(tree, odd, even, gauge, target))
            count += 1
    assert maximum > 0
    return count, maximum


def negative_controls():
    count, unfilled, by_case = 0, 0, {}
    # These are all possible nonzero mod-two reductions of primitive slopes.
    palette = ((1, 0), (0, 1), (1, 1))
    for odd_interface, swap in ((0, False), (1, True), (1, False)):
        key = ("Mobius" if odd_interface else "annular", "swap" if swap else "same")
        minimum = None
        for actual_cuffs, g0, g1 in product((2, 3), range(4), range(4)):
            types = [odd_interface, 1 - odd_interface] + [0] * (actual_cuffs - 2)
            pieces = [centres(types, g0), centres(types, g1)]
            original = global_relations(pieces, [(0, 0, 1, 0, swap)], {}, closed=False)
            assert rank_mod_two(original) == len(original) - 1
            # All maximal minors are even by the preceding rank test. Finding
            # their gcd equal to two proves full rational row rank and exactly
            # C2 torsion (free rank is number of columns minus rows).
            divisor = 0
            for columns in combinations(range(len(original[0])), len(original)):
                minor = [[row[j] for j in columns] for row in original]
                divisor = gcd(divisor, determinant(minor))
                if divisor == 2:
                    break
            assert divisor == 2
            unfilled += 1
            locations = [(v, p) for v in range(2) for p in range(1, actual_cuffs)]
            for slopes in product(palette, repeat=len(locations)):
                rows = global_relations(
                    pieces, [(0, 0, 1, 0, swap)], dict(zip(locations, slopes))
                )
                deficit = len(rows) - rank_mod_two(rows)
                assert deficit >= 1 and determinant(rows) % 2 == 0
                minimum = deficit if minimum is None else min(minimum, deficit)
                count += 1
        by_case[key] = minimum
    return count, unfilled, by_case


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regina", action="store_true")
    args = parser.parse_args()
    local, native = local_checks(args.regina)
    trees, larger = tree_checks()
    negative, unfilled, deficits = negative_controls()
    print("Local meridian and lens-determinant cases:", local)
    print(
        "Full tree determinant cases:",
        trees,
        "; maximum larger external shifts:",
        larger,
    )
    print(
        "Two-piece negative controls:",
        negative,
        "; minimum mod-two deficits:",
        deficits,
    )
    print("Unfilled two-piece presentations with exactly C2 torsion:", unfilled)
    if args.regina:
        print("Actual Regina local S3 recognitions:", native)


if __name__ == "__main__":
    main()
