"""Independent mixed ordinary/order-two mirrored-tree regression.

Every vertex has an adjustable external cuff. This checks integral
presentations, mod-two boundary kernels, and a bounded-slope solid-torus
propagation certificate. A determinant-one output is called a sphere
certificate only under the explicitly checked local Seifert conditions.
No whole-tree manifold recognition is performed.

Run: python3 -B worklogs/verify_mixed_mirror_tree_criterion.py
"""

from fractions import Fraction
from itertools import product
from math import gcd
from random import Random

from verify_one_sided_shadow_cover import rational_rank
from verify_order_two_product_tree_fillings import determinant


def rank_two(rows):
    pivots = {}
    for row in rows:
        value = sum((x % 2) << i for i, x in enumerate(row))
        while value:
            pivot = value.bit_length() - 1
            if pivot in pivots:
                value ^= pivots[pivot]
            else:
                pivots[pivot] = value
                break
    return len(pivots)


def primitive(slope):
    p, q = slope
    divisor = gcd(p, q)
    assert divisor
    p, q = p // divisor, q // divisor
    return (p, q) if p > 0 or (p == 0 and q > 0) else (-p, -q)


def interface(source, target, swap):
    assert source % 2 == target % 2
    if swap:
        degree = 2 if source % 2 else 1
        matrix = (
            (Fraction(-degree * source, 2), Fraction(degree)),
            (
                Fraction(1, degree) - Fraction(degree * source * target, 4),
                Fraction(degree * target, 2),
            ),
        )
    else:
        matrix = (
            (Fraction(1), Fraction(0)),
            (Fraction(source + target, 2), Fraction(-1)),
        )
    assert all(x.denominator == 1 for row in matrix for x in row)
    matrix = tuple(tuple(int(x) for x in row) for row in matrix)
    assert determinant(matrix) == -1
    return matrix


def inverse_matrix(matrix):
    (a, b), (c, d) = matrix
    return ((-d, b), (c, -a))


def apply(matrix, slope):
    return primitive(tuple(sum(x * y for x, y in zip(row, slope)) for row in matrix))


def build(edges, exceptional, kinds, gauge=0):
    """Kinds: annular/same, annular/swap, Mobius/same, Mobius/swap."""
    count = len(exceptional)
    ports = [[] for _ in range(count)]
    edge_ports = []
    for edge, ((u, v), kind) in enumerate(zip(edges, kinds)):
        i, j = len(ports[u]), len(ports[v])
        ports[u].append((edge, v, kind // 2))
        ports[v].append((edge, u, kind // 2))
        edge_ports.append((i, j))
    external = []
    centres = []
    for v in range(count):
        minimum = 2 if exceptional[v] else 3
        extras = max(1, minimum - len(ports[v]))
        needed_odd = (exceptional[v] - sum(port[2] for port in ports[v])) % 2
        for j in range(extras):
            external.append((v, len(ports[v])))
            ports[v].append((None, None, needed_odd if j == 0 else 0))
        odd = [i for i, port in enumerate(ports[v]) if port[2]]
        twice = [0] * len(ports[v])
        if exceptional[v]:
            twice[odd.pop(0)] = -1
        assert len(odd) % 2 == 0
        for j, i in enumerate(odd):
            twice[i] = 1 if j % 2 == 0 else -1
        if gauge:
            shifts = [((i + v) % 3) - 1 for i in range(len(twice))]
            shifts[-1] -= sum(shifts)
            twice = [x + 2 * y for x, y in zip(twice, shifts)]
        assert sum(twice) == -exceptional[v]
        centres.append(twice)
    matrices = [
        interface(centres[u][i], centres[v][j], bool(kind % 2))
        for (u, v), (i, j), kind in zip(edges, edge_ports, kinds)
    ]
    columns = []
    width = 0
    for v in range(count):
        fibre = width
        sections = list(range(width + 1, width + 1 + len(ports[v])))
        width += 1 + len(ports[v])
        cone = width if exceptional[v] else None
        width += exceptional[v]
        columns.append((fibre, sections, cone))
    rows = []
    for fibre, sections, cone in columns:
        row = [0] * width
        for section in sections:
            row[section] = 1
        if cone is not None:
            row[cone] = 1
        rows.append(row)
        if cone is not None:
            row = [0] * width
            row[cone], row[fibre] = 2, 1
            rows.append(row)
    for (u, v), (i, j), matrix in zip(edges, edge_ports, matrices):
        fu, su, _ = columns[u]
        fv, sv, _ = columns[v]
        for source_column, image in (
            (su[i], (matrix[0][0], matrix[1][0])),
            (fu, (matrix[0][1], matrix[1][1])),
        ):
            row = [0] * width
            row[source_column] = 1
            row[sv[j]] -= image[0]
            row[fv] -= image[1]
            rows.append(row)
    return ports, external, centres, matrices, columns, rows


def parity_components(edges, exceptional, kinds):
    parent = list(range(len(exceptional)))

    def root(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for (u, v), kind in zip(edges, kinds):
        if kind != 1:
            parent[root(u)] = root(v)
    roots = [root(v) for v in range(len(exceptional))]
    cones = {
        r: sum(exceptional[v] for v in range(len(roots)) if roots[v] == r)
        for r in set(roots)
    }
    return roots, cones


def palette(twice):
    if twice % 2:
        result = [(0, 1), (2, twice)]
        result += [(1, (twice + shift) // 2) for shift in (-3, -1, 1, 3)]
    else:
        result = [(0, 1)]
        result += [(1, twice // 2 + shift) for shift in range(-3, 4)]
    return sorted(set(map(primitive, result)))


def local_result(exceptional, slopes, closed):
    zero = sum(p == 0 for p, _q in slopes)
    if zero:
        valid = not exceptional and zero == 1 and all(p in (0, 1) for p, _q in slopes)
        return True if closed and valid else (0, 1) if valid else None
    cones = exceptional + sum(p > 1 for p, _q in slopes)
    total = Fraction(exceptional, 2) + sum(
        (Fraction(q, p) for p, q in slopes), Fraction(0)
    )
    multiplier = 2 if exceptional else 1
    for p, _q in slopes:
        multiplier *= p
    if closed:
        return True if cones <= 2 and abs(multiplier * total) == 1 else None
    if cones > 1:
        return None
    assert (multiplier * total).denominator == 1
    return primitive((multiplier, -int(multiplier * total)))


def certificate(edges, exceptional, data):
    ports, _external, centres, matrices, _columns, _rows = data
    root = min(
        range(len(ports)), key=lambda v: sum(port[0] is not None for port in ports[v])
    )

    def visit(v, parent_edge=None):
        choices = []
        for i, (edge, neighbour, _odd) in enumerate(ports[v]):
            if edge == parent_edge and edge is not None:
                continue
            if edge is None:
                choices.append(
                    [(slope, [(v, i, slope)]) for slope in palette(centres[v][i])]
                )
            else:
                child = visit(neighbour, edge)
                matrix = matrices[edge]
                if edges[edge][0] == v:
                    matrix = inverse_matrix(matrix)
                choices.append(
                    [
                        (apply(matrix, slope), witness)
                        for slope, witness in child.items()
                    ]
                )
        output = {}
        for incoming in product(*choices):
            slopes = [entry[0] for entry in incoming]
            result = local_result(exceptional[v], slopes, parent_edge is None)
            if result is None:
                continue
            witness = [item for _slope, records in incoming for item in records]
            if parent_edge is None:
                return witness
            output.setdefault(result, witness)
        return None if parent_edge is None else output

    return visit(root)


def check(edges, exceptional, kinds, gauge=0, fillings=True):
    data = build(edges, exceptional, kinds, gauge)
    _ports, external, _centres, _matrices, columns, rows = data
    width = len(rows[0])
    rank_q, rank_2 = rational_rank(rows), rank_two(rows)
    roots, cones = parity_components(edges, exceptional, kinds)
    deficit = sum(max(0, count - 1) for count in cones.values())
    assert width - rank_q == len(external)
    assert rank_q - rank_2 == deficit
    # Each complete filling adds one row per external torus. Thus every
    # slope choice leaves at least deficit mod-two generators.
    assert width - (rank_2 + len(external)) == deficit
    for v, i in external:
        fibre, sections, _cone = columns[v]
        f = [0] * width
        s = [0] * width
        f[fibre], s[sections[i]] = 1, 1
        assert (rank_two(rows + [f]) == rank_2) == (cones[roots[v]] > 0)
        image_rank = rank_two(rows + [f, s]) - rank_2
        assert image_rank in (1, 2)
        if cones[roots[v]]:
            assert image_rank == 1
    if not fillings:
        return deficit == 0
    witness = certificate(edges, exceptional, data)
    assert (witness is not None) == (deficit == 0)
    if witness is not None:
        assert {(v, i) for v, i, _slope in witness} == set(external)
        closed = [list(row) for row in rows]
        for v, i, (p, q) in witness:
            fibre, sections, _cone = columns[v]
            row = [0] * width
            row[sections[i]], row[fibre] = p, q
            closed.append(row)
        # This also extends the unfilled row lattice to a unimodular basis,
        # certifying that its integral cokernel has no torsion.
        assert len(closed) == width and abs(determinant(closed)) == 1
    return deficit == 0


def main():
    cases = positive = 0
    for count in (1, 2, 3):
        edges = [(i, i + 1) for i in range(count - 1)]
        for exceptional in product((0, 1), repeat=count):
            for kinds in product(range(4), repeat=count - 1):
                for gauge in (0, 1):
                    positive += check(edges, exceptional, kinds, gauge)
                    cases += 1
    random = Random(290511)
    for count in (4, 5):
        for _ in range(12):
            edges = [(random.randrange(v), v) for v in range(1, count)]
            exceptional = tuple(random.randrange(2) for _ in range(count))
            kinds = tuple(random.randrange(4) for _ in edges)
            positive += check(edges, exceptional, kinds, random.randrange(2))
            cases += 1
    print(
        f"PASS {cases} mixed-tree integral/mod-two presentations and boundary kernels"
    )
    print(
        f"PASS bounded-slope solid-torus propagation: {positive} positive, {cases - positive} obstructed"
    )
    print(f"PASS {positive} selected closed global determinants equal +/-1")


if __name__ == "__main__":
    main()
