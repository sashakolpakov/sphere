#!/usr/bin/env python3
"""Compare full rooted sphere and atom counts with the four-colour composition."""
import argparse
from itertools import permutations, product

from verify_edge_orbit_sphere_registration import inverse, triangulation


def canonical(rows):
    """Lexicographic, colour-preserving BFS numbering from the black root 0."""
    n = len(rows[0])
    back = [inverse(row) for row in rows]
    black, white = {0: 0}, {}
    queue = [(False, 0)]
    for is_white, v in queue:
        target = black if is_white else white
        for row in back if is_white else rows:
            w = row[v]
            if w not in target:
                target[w] = len(target)
                queue.append((not is_white, w))
    if len(black) != n:
        return None
    ordered = sorted(black, key=black.get)
    return tuple(tuple(white[row[v]] for v in ordered) for row in rows)


def atom(rows):
    """A component separated by two edges must be closed under the other colours."""
    n = len(rows[0])
    for mask in range(1, 1 << (n - 1)):
        # One side omits black vertex n-1. Three kept matchings must all
        # identify its black sites with the same set of white sites.
        sites = [v for v in range(n) if mask & (1 << v)]
        images = [frozenset(row[v] for v in sites) for row in rows]
        for kept in set(images):
            if images.count(kept) == 3:
                other = next(image for image in images if image != kept)
                if len(other - kept) == 1:
                    return False
    return True


def power_coefficient(data, exponent, degree):
    coeffs = [1] + [0] * degree
    for _ in range(exponent):
        coeffs = [sum(coeffs[i-j] * data[j] for j in range(i+1))
                  for i in range(degree + 1)]
    return coeffs[degree]


def main():
    S, B = [1], [0]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-size", type=int, default=4)
    args = parser.parse_args()
    for n in range(1, args.max_size + 1):
        per = list(permutations(range(n)))
        seen = set()
        spheres = atoms = 0
        for triple in product(per, repeat=3):
            rows = (tuple(range(n)), *triple)
            key = canonical(rows)
            if key is None or key in seen:
                continue
            seen.add(key)
            mesh = triangulation(rows)
            if not (mesh.isValid() and mesh.isClosed() and mesh.isSphere()):
                continue
            spheres += 1
            atoms += atom(rows)
        S.append(spheres)
        B.append(atoms)
        predicted = sum(B[k] * power_coefficient(S, 4*k, n-k) for k in range(1, n+1))
        assert spheres == predicted, (n, spheres, predicted)
        print(n, "rooted spheres", spheres, "atoms", atoms, "predicted", predicted, flush=True)


if __name__ == "__main__":
    main()
