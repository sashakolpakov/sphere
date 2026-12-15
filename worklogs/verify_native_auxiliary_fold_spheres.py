"""Recognize the first proper normal generators and the auxiliary fold tables."""

from collections import Counter
from itertools import permutations
from regina import engine as regina
from verify_planar_edge_fold_gate_criterion import classes, rank, stats
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def complete_fold(p, b, rho):
    n = len(rho)
    sides = [list(classes(cycles(g), n)) for g in (p, b)]
    pending = [(i, j) for i, j in enumerate(rho) if i < j]
    while pending:
        later = []
        for i, j in pending:
            for known, other in (sides, reversed(sides)):
                if known[i] != known[j]:
                    continue
                x, y = other[i], other[j]
                other[:] = [x if u == y else u for u in other]
                break
            else:
                later.append((i, j))
        if len(later) == len(pending):
            return False
        pending = later
    return True


def native(p, b, rho):
    n = len(p)
    tr = regina.Triangulation3()
    cells = tr.newTetrahedra(2*n)
    for colour, row in enumerate((range(n), rho, p, b)):
        for i, j in enumerate(row):
            cells[i].join(colour, cells[n+j], regina.Perm4())
    return tr


if __name__ == "__main__":
    for m in (1, 2, 3):
        n = 2*m
        circle = tuple((i+1) % n for i in range(n))
        gates = [p for p in permutations(range(n))
                 if len(cycles(p))+len(cycles(compose(inverse(circle), p))) == n+1]
        counts = Counter()
        for matches in permutations(range(m, n)):
            rho = matches+tuple(matches.index(i) for i in range(m, n))
            data = []
            for p in gates:
                genus, rows = stats(p, rho, m)
                if not genus:
                    data.append((p, rows))
            checked_fold = False
            for k, (p, rows) in enumerate(data):
                for b, more in data[:k+1]:
                    if rank(rows+more) != m:
                        continue
                    if len(set(classes(list(cycles(p))+list(cycles(b)), n))) != 1:
                        continue
                    if complete_fold(p, b, rho):
                        counts["complete folds"] += 1
                        if not checked_fold:
                            assert native(p, b, rho).isSphere()
                            checked_fold = True
                    else:
                        sphere = native(p, b, rho).isSphere()
                        counts["proper spheres" if sphere else "proper nonspheres"] += 1
        print(m, dict(counts), flush=True)
    p, b, rho = (1, 2, 0, 4, 5, 3), (1, 0, 3, 2, 5, 4), (3, 5, 4, 0, 2, 1)
    assert not complete_fold(p, b, rho)
    assert native(p, b, rho).isSphere()
