"""Verify a second missing-colour row on a fixed guarded-handlebody boundary."""

import argparse
import json
from collections import defaultdict
from itertools import permutations
from pathlib import Path

from regina import engine as regina
from verify_guarded_chapuy_triples import guarded_permutations
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def filling_data(pi):
    """Return the three fixed rows, black-to-white word labels and reference cap."""
    g = len(pi)
    triples = tuple((2*i, 2*i+1, 2*g+j) for i, j in enumerate(pi))
    selected = set(range(0, 2*g, 2))
    _, red, blue, a, j, b = guarded_permutations(triples, selected, selected)
    p = len(red)
    ids = tuple(range(p))
    zeros = (0,) * (2*p)
    old = [0]*p
    for label, (u, v, w) in enumerate(triples, 1):
        old[4*u+3] = old[4*v+2] = -label
        old[4*w+2] = old[4*w+3] = label
    new = [0]*p
    for i in ids:
        new[b[i]] = -old[j[i]]
    words = tuple(old + new)
    rows = (red + tuple(p+i for i in ids),
            tuple(p+i for i in b) + compose(a, blue),
            a + tuple(p+i for i in b))
    reference = compose(red, j) + tuple(p+i for i in compose(blue, inverse(a)))
    return rows, (zeros, words, words), reference


def apply_cycles(row, updates):
    advance = list(range(len(row)))
    for part in updates:
        for a, b in zip(part, part[1:]+part[:1]):
            advance[a] = b
    return compose(row, advance)


def union_presentation(g, rows, labels, cap):
    n = len(cap)
    group = regina.GroupPresentation(g+n)
    back = inverse(cap)
    for row, letters in zip(rows, labels):
        step = compose(row, back)
        for part in cycles(step):
            word = regina.GroupExpression()
            for i in part:
                word.addTermLast(g+i, -1)
                letter = letters[step[i]]
                if letter:
                    word.addTermLast(abs(letter)-1, 1 if letter > 0 else -1)
            group.addRelation(word)
    group.simplify()
    return group


def prism_union(rows, cap):
    """Triangulate each boundary triangle times [0,1] by the same vertex order."""
    cells = (((0, 0), (1, 0), (2, 0), (2, 1)),
             ((0, 0), (1, 0), (1, 1), (2, 1)),
             ((0, 0), (0, 1), (1, 1), (2, 1)))
    n = len(cap)
    tri = regina.Triangulation3()
    tetrahedra = tri.newTetrahedra(6*n)
    faces = defaultdict(list)
    for index, cell in enumerate(cells):
        for face in range(4):
            faces[frozenset(cell[:face]+cell[face+1:])].append((index, face))

    def join(left, i, f, right, j, h):
        matching = [h if x == f else cells[j].index(vertex) for x, vertex in enumerate(cells[i])]
        tetrahedra[3*left+i].join(f, tetrahedra[3*right+j], regina.Perm4(*matching))

    for shape, entries in faces.items():
        if len(entries) == 2:
            (i, f), (j, h) = entries
            for x in range(2*n):
                join(x, i, f, x, j, h)
        else:
            ((i, f),) = entries
            heights = {height for _, height in shape}
            if heights == {0}:
                row = range(n)
            elif heights == {1}:
                row = cap
            else:
                omitted, = set(range(3)) - {side for side, _ in shape}
                row = rows[omitted]
            for x, y in enumerate(row):
                join(x, i, f, n+y, i, f)
    return tri


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--native", action="store_true", help="recognize all prism unions in Regina")
    args = parser.parse_args()
    witnesses = json.loads(Path(__file__).with_name("fixed_boundary_guarded_witnesses.json").read_text())
    for g in range(1, 5):
        checked = 0
        for pi in permutations(range(g)):
            rows, labels, reference = filling_data(pi)
            cap = apply_cycles(reference, witnesses["".join(map(str, pi))])
            assert union_presentation(g, rows, labels, cap).countGenerators() == 0
            if args.native:
                tri = prism_union(rows, cap)
                assert tri.size() == 12*(12*g+2) and tri.isValid() and tri.isClosed()
                tri.simplify()
                assert tri.isSphere()
            checked += 1
        print("genus", g, "verified sphere caps", checked, flush=True)


if __name__ == "__main__":
    main()
