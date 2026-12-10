"""Four short meridian states on equivariant trees of planar products.

Checks exact integral H1 of each partially filled product, actual torus
coordinate maps at interfaces, and the full closed presentation matrices
of small product trees. A long mixed chain exercises repeated order-two
creation and discharge. Optional Regina constructs and recognizes the
closed local Seifert fixtures; the full tree checks are algebraic.

  python3 -B worklogs/verify_four_meridians_on_product_trees.py
  PYTHONPATH=/tmp/tetra-regina-runtime /opt/homebrew/bin/python3.14 -B \
    worklogs/verify_four_meridians_on_product_trees.py --regina

F = fibre; E = the other eigen-slope (S on an annular cusp, Q on a
Möbius cusp); +/- = the two section neighbours. All centres are actual
half-integers summing to zero on each product. No files are generated.
"""

import argparse
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd

STATES = ("F", "E", "+", "-")


def determinant(matrix):
    """Integer Bareiss elimination; no numerical rank tolerance."""
    a = [row[:] for row in matrix]
    n, previous, sign = len(a), 1, 1
    if n == 0:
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


def primitive(pair):
    g = gcd(*pair)
    assert g
    p = tuple(x // g for x in pair)
    return p if next(x for x in p if x) > 0 else tuple(-x for x in p)


def centres(types):
    assert sum(types) % 2 == 0
    result, sign = [], 1
    for odd in types:
        result.append(Fraction(sign, 2) if odd else Fraction(0))
        if odd:
            sign = -sign
    assert sum(result) == 0
    return result


def vector(state, odd, centre):
    if state == "F":
        return 0, 1
    if state == "E":
        degree = 2 if odd else 1
        return degree, int(degree * centre)
    offset = Fraction(1, 2) if odd else Fraction(1)
    coefficient = centre + (offset if state == "+" else -offset)
    assert coefficient.denominator == 1
    return 1, int(coefficient)


def local_matrix(types, incoming, center=None):
    k = len(types)
    center = centres(types) if center is None else center
    assert sum(center) == 0
    assert len(incoming) == k - 1
    # Columns: f,s0,...,s{k-1}. Rows: sum(s_i), then actual input slopes.
    rows = [[0] + [1] * k]
    for i, state in enumerate(incoming, 1):
        p, q = vector(state, types[i], center[i])
        row = [0] * (k + 1)
        row[0], row[i + 1] = q, p
        rows.append(row)
    return rows


def meridian_from_minors(rows):
    n = len(rows)
    cofactors = [
        (-1) ** j * determinant([row[:j] + row[j + 1 :] for row in rows])
        for j in range(n + 1)
    ]
    divisor = gcd(*cofactors)
    if divisor != 1:
        return None  # Positive rank excess or nontrivial torsion.
    assert all(sum(a * b for a, b in zip(row, cofactors)) == 0 for row in rows)
    # Parent s0,f map to cofactor[1],cofactor[0] in the primitive Z quotient.
    return primitive((cofactors[0], -cofactors[1]))


def request(types, output):
    """Construct the inputs from the four-state proof, without search."""
    assert len(types) >= 2 and sum(types) % 2 == 0
    incoming = ["E" if not t else "+" for t in types[1:]]
    odd = [i for i in range(len(incoming)) if types[i + 1]]
    if output == "F":
        incoming[0] = "F"
        return incoming
    target = 0
    if output == "E" and types[0]:
        incoming[odd.pop(0)] = "E"  # One order-two exceptional core.
    elif output in ("+", "-"):
        target = (-1 if output == "+" else 1) * (1 if types[0] else 2)
        if not odd:
            assert not types[0]
            incoming[0] = "-" if output == "+" else "+"
            return incoming
    assert (len(odd) + target) % 2 == 0 and abs(target) <= len(odd)
    plus = (len(odd) + target) // 2
    for j, i in enumerate(odd):
        incoming[i] = "+" if j < plus else "-"
    return incoming


def interface(source_odd, source_centre, target_centre, swap=True):
    """Orientation-reversing map preserving or swapping the two eigenaxes."""
    a = 2 if source_odd else 1
    if swap:
        matrix = [
            [-a * source_centre, Fraction(a)],
            [Fraction(1, a) - a * source_centre * target_centre, a * target_centre],
        ]
    else:
        matrix = [
            [Fraction(1), Fraction(0)],
            [source_centre + target_centre, Fraction(-1)],
        ]
    assert all(x.denominator == 1 for row in matrix for x in row)
    matrix = [[int(x) for x in row] for row in matrix]
    assert determinant(matrix) == -1
    return matrix


def apply(matrix, v):
    return primitive(tuple(sum(a * b for a, b in zip(row, v)) for row in matrix))


def dual(state, swap=True):
    permutation = (
        {"F": "E", "E": "F", "+": "+", "-": "-"}
        if swap
        else {"F": "F", "E": "E", "+": "-", "-": "+"}
    )
    return permutation[state]


def cap(state, odd):
    if state == "F":
        return "+" if odd else "E"
    if state == "E":
        return "+" if odd else "F"
    return "F"


def local_checks(native):
    regina = None
    if native:
        try:
            from regina import engine as regina
        except ImportError:
            import regina
    cases, exhaustive, native_keys = 0, 0, set()
    for k in range(2, 9):
        for types in product((0, 1), repeat=k):
            if sum(types) % 2:
                continue
            center = centres(types)
            for output in STATES:
                incoming = request(types, output)
                got = meridian_from_minors(local_matrix(types, incoming))
                expected = primitive(vector(output, types[0], center[0]))
                assert got == expected
                cases += 1
                if regina is not None and "F" not in incoming:
                    # Close by a fibre-distance-one slope meeting the output once.
                    if got[0] == 1:
                        closing = (1, got[1] + 1)
                    else:
                        assert output == "E" and types[0]
                        closing = vector("+", types[0], center[0])
                    assert abs(got[0] * closing[1] - got[1] * closing[0]) == 1
                    fibres = [
                        vector(s, t, c)
                        for s, t, c in zip(incoming, types[1:], center[1:])
                    ]
                    fibres.append(closing)
                    key = tuple(sorted(fibres))
                    if key not in native_keys:
                        space = regina.SFSpace()
                        for p, q in fibres:
                            space.insertFibre(p, q)
                        tri = space.construct()
                        tri.simplify()
                        assert tri.isValid() and tri.isClosed() and tri.isSphere()
                        native_keys.add(key)
            if k <= 4:
                for incoming in product(STATES, repeat=k - 1):
                    number_f = incoming.count("F")
                    number_q = sum(s == "E" and t for s, t in zip(incoming, types[1:]))
                    expected_z = (number_f == 0 and number_q <= 1) or (
                        number_f == 1 and number_q == 0
                    )
                    assert (
                        meridian_from_minors(local_matrix(types, incoming)) is not None
                    ) == expected_z
                    exhaustive += 1
    for odd in (0, 1):
        available = tuple(Fraction(t, 2) for t in range(-5, 6) if t % 2 == odd)
        for left, right, state, swap in product(
            available, available, STATES, (False, True)
        ):
            matrix = interface(odd, left, right, swap)
            assert apply(matrix, vector(state, odd, left)) == primitive(
                vector(dual(state, swap), odd, right)
            )
    return cases, exhaustive, len(native_keys)


def tree_check(edges, edge_types, exterior, root_vertex, root_cuff, output, swaps=None):
    """Compile an external-only witness, then check its full closed H1 matrix."""
    n = len(exterior)
    swaps = [True] * len(edges) if swaps is None else swaps
    edge_mode = {frozenset(e): swap for e, swap in zip(edges, swaps)}
    ports = [[] for _ in range(n)]
    endpoints = []
    for (a, b), odd in zip(edges, edge_types):
        pa, pb = len(ports[a]), len(ports[b])
        endpoints.append((a, pa, b, pb))
        ports[a].append((odd, b, pb))
        ports[b].append((odd, a, pa))
    external_ports = []
    for v, row in enumerate(exterior):
        for odd in row:
            external_ports.append((v, len(ports[v])))
            ports[v].append((odd, None, None))
    assert len(edges) == n - 1
    assert all(len(row) >= 2 and sum(p[0] for p in row) % 2 == 0 for row in ports)
    center = [centres([p[0] for p in row]) for row in ports]
    root = (
        root_vertex,
        len(ports[root_vertex]) - len(exterior[root_vertex]) + root_cuff,
    )
    assert root in external_ports
    selections, seen, tally = {}, set(), Counter()

    def visit(v, parent_port, desired):
        assert v not in seen
        seen.add(v)
        order = [parent_port] + [i for i in range(len(ports[v])) if i != parent_port]
        types = [ports[v][i][0] for i in order]
        incoming = request(types, desired)
        actual_centres = [center[v][i] for i in order]
        assert meridian_from_minors(
            local_matrix(types, incoming, actual_centres)
        ) == primitive(vector(desired, types[0], actual_centres[0]))
        # Requests use deviations only, so they are unchanged by the section gauge.
        q_inputs = sum(
            state == "E" and types[i + 1] for i, state in enumerate(incoming)
        )
        tally["order_two_pieces"] += q_inputs == 1
        tally["fibre_split_pieces"] += "F" in incoming
        for p, state in zip(order[1:], incoming):
            odd, other, target = ports[v][p]
            if other is None:
                selections[v, p] = state
            else:
                swap = edge_mode[frozenset((v, other))]
                matrix = interface(odd, center[other][target], center[v][p], swap)
                source = dual(state, swap)
                assert apply(
                    matrix, vector(source, odd, center[other][target])
                ) == primitive(vector(state, odd, center[v][p]))
                visit(other, target, source)

    visit(root[0], root[1], output)
    assert len(seen) == n
    selections[root] = cap(output, ports[root[0]][root[1]][0])
    assert set(selections) == set(external_ports)
    # Global generators: one fibre and one section for each actual vertex cuff.
    indices, width = [], 0
    for row in ports:
        indices.append((width, list(range(width + 1, width + 1 + len(row)))))
        width += 1 + len(row)
    relations = []
    for _, section in indices:
        row = [0] * width
        for j in section:
            row[j] = 1
        relations.append(row)
    for a, pa, b, pb in endpoints:
        odd = ports[a][pa][0]
        matrix = interface(
            odd, center[a][pa], center[b][pb], edge_mode[frozenset((a, b))]
        )
        fa, sa = indices[a][0], indices[a][1][pa]
        fb, sb = indices[b][0], indices[b][1][pb]
        for source, column in ((sa, 0), (fa, 1)):
            row = [0] * width
            row[source] = 1
            row[sb] -= matrix[0][column]
            row[fb] -= matrix[1][column]
            relations.append(row)
    for (v, p), state in selections.items():
        a, b = vector(state, ports[v][p][0], center[v][p])
        row = [0] * width
        row[indices[v][1][p]], row[indices[v][0]] = a, b
        relations.append(row)
    assert len(relations) == width and abs(determinant(relations)) == 1
    return tally


def tree_checks():
    total, maximum_carry = 0, 0
    shapes = [
        [],
        [(0, 1)],
        [(0, 1), (1, 2)],
        [(0, 1), (0, 2), (0, 3)],
        [(0, i) for i in range(1, 6)],
        [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)],
    ]
    for edges in shapes:
        n = len(edges) + 1
        degree = Counter(x for edge in edges for x in edge)
        for edge_types in product((0, 1), repeat=len(edges)):
            odd_degree = Counter()
            for (a, b), odd in zip(edges, edge_types):
                odd_degree[a] += odd
                odd_degree[b] += odd
            # Degree>=3 internal vertices have NO external terminal.
            if any(degree[v] >= 3 and odd_degree[v] % 2 for v in range(n)):
                continue
            exterior = [
                (
                    [odd_degree[v] % 2] + [0] * (max(2, 3 - degree[v]) - 1)
                    if degree[v] < 3
                    else []
                )
                for v in range(n)
            ]
            root = next(v for v in range(n) if exterior[v])
            modes = (
                tuple(product((False, True), repeat=len(edges)))
                if len(edges) <= 3
                else (
                    (False,) * len(edges),
                    (True,) * len(edges),
                    tuple(i % 2 == 0 for i in range(len(edges))),
                )
            )
            for output, swaps in product(STATES, modes):
                tree_check(edges, edge_types, exterior, root, 0, output, swaps)
                total += 1
    # Repeated Möbius interfaces: Q/F alternate, including multiple Q creations.
    for length in range(2, 9):
        edges = [(i, i + 1) for i in range(length - 1)]
        exterior = [[1, 0]] + [[0] for _ in range(length - 2)] + [[1, 0]]
        tally = tree_check(edges, [1] * len(edges), exterior, 0, 0, "E")
        maximum_carry = max(maximum_carry, tally["order_two_pieces"])
        total += 1
    assert maximum_carry >= 3
    return total, maximum_carry


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--regina", action="store_true")
    args = parser.parse_args()
    local, exhaustive, native = local_checks(args.regina)
    trees, carry = tree_checks()
    print("Constructive local states:", local)
    print("Independent exhaustive local input classifications:", exhaustive)
    print("Full tree determinant checks:", trees, "; repeated order-two pieces:", carry)
    if args.regina:
        print("Actual Regina local sphere recognitions:", native)


if __name__ == "__main__":
    main()
