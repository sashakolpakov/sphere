"""Shorten sphere fillings by certified 4-4 moves and edge contractions."""

from argparse import ArgumentParser
from itertools import permutations

from verify_arbitrary_length_pole_routes import R, lift_banks
from verify_six_edge_permutation_register import construct, decode_edges, ends


def cone_cap(table, cycle):
    """Insert the cone on the two parameter disks, retaining each true face flag."""
    banks = lift_banks(table, cycle)
    n = len(banks)
    assert n >= 2 and len({ends(table, f)[0] for f in cycle}) == n
    assert all(ends(table, f)[1] == ends(table, g)[0]
               for f, g in zip(cycle, cycle[1:] + cycle[:1], strict=True))
    start = table.size()
    table.newTetrahedra(2*n)
    for (cell, corners), _ in banks:
        table.tetrahedron(cell).unjoin(corners[3])
    for i, pair in enumerate(banks):
        for shore, (cell, corners) in enumerate(pair):
            current = table.tetrahedron(start + 2*i + shore)
            successor = table.tetrahedron(start + 2*((i+1) % n) + shore)
            current.join(0, table.tetrahedron(cell), R.Perm4(corners[3], *corners[:3]))
            current.join(2, successor, R.Perm4(0, 1, 3, 2))
        table.tetrahedron(start+2*i).join(1, table.tetrahedron(start+2*i+1), R.Perm4())
    assert table.isValid() and table.isClosed() and table.isOrientable() and table.isConnected()
    return start


def fold(table, cycle, i):
    """Pair the two incoming face banks at i and return the surviving rim."""
    remove = ((i-1) % len(cycle), i)
    left, right = lift_banks(table, [cycle[j] for j in remove])
    for (cell, cs), _ in (left, right):
        table.tetrahedron(cell).unjoin(cs[3])
    for (a, cs), (b, ds) in zip(left, right, strict=True):
        images = ds[0], ds[2], ds[1], ds[3]
        table.tetrahedron(a).join(cs[3], table.tetrahedron(b),
                                  R.Perm4(*(images[cs.index(p)] for p in range(4))))
    return [f for j, f in enumerate(cycle) if j not in remove]


def agrees_on_exterior(first, second, old_size):
    """Extend the identity on every old tetrahedron and every one of its corners."""
    if first.size() != second.size():
        return False
    mapping = {j: (j, R.Perm4()) for j in range(old_size)}
    queue = list(mapping)
    while queue:
        j = queue.pop()
        k, p = mapping[j]
        a, b = first.tetrahedron(j), second.tetrahedron(k)
        for f in range(4):
            c = a.adjacentTetrahedron(f).index()
            d = b.adjacentTetrahedron(p[f]).index()
            corners = b.adjacentGluing(p[f]) * p * a.adjacentGluing(f).inverse()
            if c in mapping:
                if mapping[c] != (d, corners):
                    return False
            else:
                mapping[c] = d, corners
                queue.append(c)
    return len(mapping) == first.size() == len({j for j, _ in mapping.values()})


def certifies_turn(table, cycle, i, folded, shorter):
    old_size = table.size()
    full = R.Triangulation3(table)
    start = cone_cap(full, cycle)
    reduced = R.Triangulation3(folded)
    cone_cap(reduced, shorter)
    for axis in range(2):
        candidate = R.Triangulation3(full)
        if not candidate.move44(candidate.tetrahedron(start+2*i).edge(0, 2), axis):
            continue
        new_cells = set(range(candidate.size()-4, candidate.size()))
        diagonals = [e for e in candidate.edges()
                     if e.degree() == 4 and {em.tetrahedron().index() for em in e} == new_cells]
        if (len(diagonals) == 1 and candidate.collapseEdge(diagonals[0])
                and agrees_on_exterior(candidate, reduced, old_size)):
            return True
    return False


def erase_digon(table, start):
    trial = R.Triangulation3(table)
    if not trial.move20(trial.tetrahedron(start).edge(0, 1)):
        return False
    if not trial.move20(trial.tetrahedron(start).vertex(0)):
        return False
    assert trial.size() == start
    table.swap(trial)
    return True


def retains_sites(table, columns, job, order):
    k = len(order)
    sites = [4*j+2 for j in range(k)] + [4*k+4*j+3 for j in range(k)]
    true_edges = [table.tetrahedron(columns[4, j]).edge(2, 3).index() for j in sites]
    for i in range(job+1):
        if true_edges[i] != true_edges[k+order[i]]:
            return False
    if len(set(true_edges)) != 2*k-job-1:
        return False
    poles = {table.tetrahedron(columns[z, 0]).vertex(0).index() for z in range(6)}
    fresh = []
    for i in range(job+1, k):
        for j in (sites[i], sites[k+order[i]]):
            fresh.extend((j, j+1))
    if job+1 < k:
        fresh.extend((4*job+1, 4*job+4))
    points = {table.tetrahedron(columns[4, j]).vertex(2).index() for j in fresh}
    return len(poles) == 6 and len(points) == len(fresh) and points.isdisjoint(poles)


def verify(order):
    additions = []

    def filling(table, cycle, columns, job, order):
        before = table.size()
        while len(cycle) >= 4:
            for i, (c, _, corners) in enumerate(cycle):
                a, _, cs = cycle[i-1]
                if table.tetrahedron(c).vertex(corners[2]) == table.tetrahedron(a).vertex(cs[1]):
                    continue
                trial = R.Triangulation3(table)
                shorter = fold(trial, cycle, i)
                if (trial.isValid() and trial.isConnected()
                        and trial.countVertices()+1 == table.countVertices()
                        and retains_sites(trial, columns, job, order)
                        and certifies_turn(table, cycle, i, trial, shorter)):
                    table.swap(trial)
                    cycle = shorter
                    break
            else:
                break
        start = cone_cap(table, cycle)
        if len(cycle) == 2:
            erase_digon(table, start)
        assert retains_sites(table, columns, job, order)
        additions.append(table.size()-before)

    table, (cell, corners), lengths = construct(order, rear_filling=filling)
    signature, iso = table.isoSigDetail()
    raw = R.Triangulation3.fromIsoSig(signature)
    frame = iso.simpImage(cell), tuple(iso.facetPerm(cell)[j] for j in corners)
    assert decode_edges(raw, frame, len(order)) == tuple(order)
    assert raw.size() == 78*len(order) + 12 + sum(additions)
    raw.simplify()
    assert raw.isSphere()
    return signature, table.size(), lengths, additions


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--order', nargs='+', type=int)
    group.add_argument('--all-width', type=int)
    args = parser.parse_args()
    if args.all_width is None:
        _, size, lengths, costs = verify(args.order or (1, 3, 0, 2))
        print(f'{size} tetrahedra. Rear lengths {lengths}. Tetrahedra added at the rear {costs}.')
    else:
        results = [verify(p) for p in permutations(range(args.all_width))]
        distinct = len({signature for signature, *_ in results})
        print(f'{len(results)} permutations, {distinct} unmarked spheres, maximum size '
              f'{max(result[1] for result in results)}.')
