"""Check regular cyclic lifts over every named two-tree sphere at specified parent and fibre sizes."""

import argparse
from collections import Counter
from itertools import combinations, permutations, product
from math import gcd

from verify_tree_shore_positive_cycles import compose, cycles, inverse, native_table
from regina import engine as regina


def parents(d):
    ident = tuple(range(d))
    c = ident[1:] + (0,)
    seen = set()
    for r in permutations(ident):
        v = compose(c, r)
        if len(cycles(r)) + len(cycles(v)) != d + 1:
            continue
        for t in permutations(ident):
            w = compose(compose(t, v), inverse(t))
            if len(cycles(compose(w, inverse(r)))) != 1:
                continue
            def rotate(a, j):
                return tuple((a[(i - j) % d] + j) % d for i in ident)
            key = min((rotate(r, j), rotate(t, j)) for j in ident)
            if key in seen:
                continue
            seen.add(key)
            base = native_table(r, v, t)
            if base.isSphere():
                yield (r, compose(t, v), ident, t), base


def gauge_edges(rows):
    """Set the voltages of an ordinary spanning tree of the dual graph to zero."""
    d = len(rows[0])
    classes = list(range(2*d))
    variable = {}
    for i, row in enumerate(rows):
        for x, y in enumerate(row):
            a, b = classes[x], classes[d + y]
            if a == b:
                variable[i, x] = len(variable)
            else:
                classes = [a if z == b else z for z in classes]
    assert len(set(classes)) == 1 and len(variable) == 2*d + 1
    return variable


def circuits(rows, parent, variable):
    result = []
    for i, j in combinations(range(4), 2):
        a, b = sorted(set(range(4)) - {i, j})
        for orbit in cycles(compose(inverse(rows[j]), rows[i])):
            tet = parent.tetrahedron(orbit[0])
            ends = tet.vertex(a).index(), tet.vertex(b).index()
            coefficients = []
            for k, x in enumerate(orbit):
                for index, sign in (((i, x), 1), ((j, orbit[(k+1) % len(orbit)]), -1)):
                    if index in variable:
                        coefficients.append((variable[index], sign))
            assert coefficients
            result.append(((i, j), ends, coefficients))
    return result


def simple_circle(edges):
    adjacency = {}
    for a, b in edges:
        adjacency.setdefault(a, []).append(b)
        adjacency.setdefault(b, []).append(a)
    if not adjacency or any(len(neighbors) != 2 for neighbors in adjacency.values()):
        return False
    reached = {next(iter(adjacency))}
    queue = list(reached)
    for x in queue:
        for y in adjacency[x]:
            if y not in reached:
                reached.add(y)
                queue.append(y)
    return len(reached) == len(adjacency)


def classify(rows, variable, parts, k, active_only=None):
    special = [coeff for pair, _, coeff in parts if pair in ((0, 2), (1, 3))]
    free = sorted(set(range(len(variable))) - {coeff[0][0] for coeff in special})
    d = len(rows[0])
    assert len(free) == d and len(special) == d+1
    successful = set()
    possible = set()
    for active in range(len(special)):
        if active_only is not None and active != active_only:
            continue
        for choices in product(range(k), repeat=d):
            voltage = [0]*len(variable)
            for x, value in zip(free, choices):
                voltage[x] = value
            for i, coeff in enumerate(special):
                pivot, sign = coeff[0]
                voltage[pivot] = sign*((i == active) - sum(a*voltage[x] for x, a in coeff[1:])) % k
            monodromy = [sum(a*voltage[x] for x, a in coeff) % k for _, _, coeff in parts]
            branch = tuple(i for i, a in enumerate(monodromy) if a)
            if any(gcd(monodromy[i], k) != 1 for i in branch):
                continue
            if not simple_circle([parts[i][1] for i in branch]):
                continue
            assert branch not in possible
            possible.add(branch)
            child = regina.Triangulation3()
            sites = d*k
            cells = child.newTetrahedra(2*sites)
            identity = regina.Perm4()
            for i, row in enumerate(rows):
                for x, y in enumerate(row):
                    shift = voltage[variable[i, x]] if (i, x) in variable else 0
                    for l in range(k):
                        cells[k*x+l].join(i, cells[sites+k*y+(l+shift) % k], identity)
            if child.isSphere():
                successful.add(branch)
    return possible, successful


def check_path(d, k):
    ident = tuple(range(d))
    r, v = list(ident), list(ident)
    for i in range(d-1):
        row = v if i % 2 else r
        row[i], row[i+1] = row[i+1], row[i]
    rows = r, v, ident, ident
    base = native_table(r, v, ident)
    variable = gauge_edges(rows)
    parts = circuits(rows, base, variable)
    # The 13-circuit at level zero is the first V-cycle and its primal edge
    # runs from one pole to an endpoint of the equatorial path.
    active = len(cycles(r))
    possible, successful = classify(rows, variable, parts, k, active_only=active)
    expected = d+1 + sum((d-2*j)**2 // 4 for j in range(d//2+1))
    assert len(possible) == len(successful) == expected
    return expected


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--parents", nargs="+", type=int, default=[1, 2, 3])
    parser.add_argument("--fibres", nargs="+", type=int, default=[2, 3, 4])
    parser.add_argument("--path-sizes", nargs="+", type=int)
    args = parser.parse_args()
    if args.path_sizes:
        for d in args.path_sizes:
            print("Path", d, "endpoint counts", [check_path(d, k) for k in args.fibres], flush=True)
        raise SystemExit
    for d in args.parents:
        by_count = Counter()
        total = Counter()
        for rows, base in parents(d):
            variable = gauge_edges(rows)
            parts = circuits(rows, base, variable)
            reference = None
            for k in args.fibres:
                results = classify(rows, variable, parts, k)
                if reference is not None:
                    assert results == reference
                reference = results
            possible, successful = reference
            by_count[len(successful)] += 1
            total.update(parents=1, simple=len(possible), unknots=len(successful))
        print("Parent size", d, dict(total), "histogram", sorted(by_count.items()), flush=True)
