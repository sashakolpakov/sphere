#!/usr/bin/env python3
"""Exhaustive N<=3 check of the exact rooted-Euler sphere probability.

Example runtime:
PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python \
    worklogs/verify_exact_euler_sphere_probability.py --max-n 3

There is no random sampling. Every matching, normalized orientation
class, and coherent face map is enumerated. Regina recognizes S^3 and
computes face-table automorphisms. Euler transition counts are computed
independently from the physical four-valent dual graph.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import prod
import argparse
import json
from pathlib import Path

try:
    from regina import engine as regina
except ImportError:
    import regina


PAIRS = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)))
PERMS = [regina.Perm4(*p) for p in permutations(range(4))]
FACE_MAPS = {(b, a, sign): [p for p in PERMS if p[b] == a and p.sign() == sign]
             for b in range(4) for a in range(4) for sign in (-1, 1)}
assert all(len(v) == 3 for v in FACE_MAPS.values())


def matchings(xs):
    if not xs:
        yield []
        return
    a = xs[0]
    for j in range(1, len(xs)):
        for tail in matchings(xs[1:j] + xs[j + 1:]):
            yield [(a, xs[j])] + tail


def outgoing_faces(pairs):
    station = {}
    for v, (i, j) in enumerate(pairs):
        station[i], station[j] = (v, 0, 1), (v, 2, 3)
    result = []
    for i in range(2 * len(pairs)):
        u, _, b = station[i]
        v, a, _ = station[(i + 1) % (2 * len(pairs))]
        result.append((u, b, v, a))
    return result


def native_table(n, faces, maps):
    tri = regina.Triangulation3()
    tets = [tri.newTetrahedron() for _ in range(n)]
    for (u, b, v, a), p in zip(faces, maps):
        assert p[b] == a
        tets[u].join(b, tets[v], p)
    return tri


def euler_transitions(tri):
    n = tri.size()
    mate = {}
    for u in range(n):
        tet = tri.tetrahedron(u)
        for f in range(4):
            mate[4 * u + f] = 4 * tet.adjacentTetrahedron(f).index() + tet.adjacentFacet(f)
    count = 0
    for choices in product(range(3), repeat=n):
        turn = {}
        for u, c in enumerate(choices):
            for a, b in PAIRS[c]:
                turn[4 * u + a], turn[4 * u + b] = 4 * u + b, 4 * u + a
        seen, stack = {0}, [0]
        while stack:
            a = stack.pop()
            for b in (mate[a], turn[a]):
                if b not in seen:
                    seen.add(b)
                    stack.append(b)
        count += len(seen) == 4 * n
    return count


def census(n):
    counts = Counter()
    generated = 0
    for pairs in matchings(list(range(2 * n))):
        faces = outgoing_faces(pairs)
        for other_signs in product((-1, 1), repeat=n - 1):
            signs = (1,) + other_signs
            choices = [FACE_MAPS[b, a, -signs[u] * signs[v]] for u, b, v, a in faces]
            for maps in product(*choices):
                tri = native_table(n, faces, maps)
                assert tri.isConnected() and tri.isOrientable()
                counts[tri.isoSig()] += 1
                generated += 1
    expected = prod(range(1, 2 * n, 2)) * 2 ** (n - 1) * 3 ** (2 * n)
    assert generated == expected

    sphere_rows = []
    all_weights = Fraction(0)
    good = 0
    closed_valid = 0
    for sig, observed in sorted(counts.items()):
        tri = regina.Triangulation3.fromIsoSig(sig)
        transitions = euler_transitions(tri)
        autos = len(tri.findAllIsomorphisms(tri))
        predicted = Fraction(4 * n * transitions, autos)
        assert predicted.denominator == 1, (n, sig, transitions, autos)
        assert observed == predicted, (n, sig, observed, predicted)
        all_weights += predicted
        if not (tri.isValid() and tri.isClosed()):
            continue
        closed_valid += observed
        if tri.isSphere():
            good += observed
            sphere_rows.append({"isosig": sig, "occurrences": observed,
                                "euler_transition_systems": transitions,
                                "automorphisms": autos})
    assert all_weights == expected
    assert sum(Fraction(4 * n * r["euler_transition_systems"], r["automorphisms"])
               for r in sphere_rows) == good
    result = {"N": n, "total_outcomes": generated,
              "all_orientable_face_table_types": len(counts),
              "closed_valid_outcomes": closed_valid,
              "sphere_outcomes": good, "sphere_types": len(sphere_rows),
              "sphere_probability": str(Fraction(good, generated)),
              "spheres": sphere_rows}
    print(json.dumps({k: v for k, v in result.items() if k != "spheres"}), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--max-n", type=int, choices=(1, 2, 3), default=3)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    results = [census(n) for n in range(1, args.max_n + 1)]
    if args.output:
        args.output.write_text(json.dumps(results, indent=2) + "\n")
    print("Exact total and per-isomorphism-class Euler orbit identities passed.")


if __name__ == "__main__":
    main()
