"""Exact inverse-slice enumeration modulo tetrahedron symmetries of the face pairs."""

from collections import Counter
from math import comb, factorial

from regina import engine as regina

from count_inverse_slice_face_pairs import classify, tree_labels
from verify_flag_origami_realization import flag_matchings
from verify_full_wreath_native_doubling import cycles


def face_pairings(count):
    partner = list(range(count))

    def visit(remaining):
        if not remaining:
            yield tuple(partner)
            return
        i, *rest = remaining
        yield from visit(rest)
        for j in rest:
            partner[i], partner[j] = j, i
            yield from visit([site for site in rest if site != j])
            partner[i], partner[j] = i, j

    yield from visit(range(count))


def face_symmetries(n):
    for tetrahedron in range(n):
        for local in ((0, 1, 2), (1, 2, 3)):
            permutation = list(range(4 * n))
            i, j, k = (4 * tetrahedron + face for face in local)
            permutation[i], permutation[j], permutation[k] = j, k, i
            yield permutation
    for tetrahedron in range(n - 1):
        permutation = list(range(4 * n))
        i = 4 * tetrahedron
        permutation[i:i + 8] = permutation[i + 4:i + 8] + permutation[i:i + 4]
        yield permutation


def support_orbits(n):
    generators = [(p, [p.index(j) for j in range(len(p))]) for p in face_symmetries(n)]
    seen = set()
    for initial in face_pairings(4 * n):
        if initial in seen:
            continue
        seen.add(initial)
        orbit = [initial]
        for pairing in orbit:
            for p, inv in generators:
                neighbour = tuple(p[pairing[j]] for j in inv)
                if neighbour not in seen:
                    seen.add(neighbour)
                    orbit.append(neighbour)
        yield initial, len(orbit)


def sphere_phases(parts, triples, u, v, edge, labels, rank):
    x = list(range(len(u)))

    def visit(index):
        if index == len(parts):
            return int(classify(rank, labels, edge, u, v, x))
        i, j = parts[index]
        total = 0
        for phase in range(3):
            for k, a in enumerate(triples[i]):
                b = triples[j][(phase - k) % 3]
                x[a], x[b] = b, a
            total += visit(index + 1)
        return total

    return visit(0)


def census_by_support(tri):
    n = tri.size()
    v, u, _ = flag_matchings(tri)
    triples = list(cycles(v))
    assert all(site // 12 == i // 4 for i, triple in enumerate(triples) for site in triple)
    counts = Counter()
    for pairing, multiplicity in support_orbits(n):
        parts = [(i, j) for i, j in enumerate(pairing) if i <= j]
        pairs = [(i, j) for i, j in parts if i != j]
        tree = tree_labels(n, [(i // 4, j // 4) for i, j in pairs])
        total = multiplicity * 3 ** len(parts)
        counts['all'] += total
        if tree is None:
            continue
        labels, rank = tree
        counts[rank, 'connected'] += total
        if rank == 0:
            counts[rank, 'spheres'] += total
            continue
        edge = [0] * len(u)
        for label, (i, j) in enumerate(pairs, 1):
            for a, b in zip(triples[i], triples[j]):
                edge[a], edge[b] = label, -label
        counts[rank, 'spheres'] += multiplicity * sphere_phases(parts, triples, u, v, edge, labels, rank)
    return counts


if __name__ == '__main__':
    examples = (regina.Example3.threeSphere(), regina.Example3.sphere(),
                regina.Triangulation3.fromIsoSig('dLQbcbchxcb'))
    all_counts = [1]
    connected_counts = [0]
    for n, tri in enumerate(examples, 1):
        assert tri.size() == n
        counts = census_by_support(tri)
        all_counts.append(sum(factorial(4*n) * 3**(4*n-k) //
                              (factorial(4*n-2*k) * 2**k * factorial(k)) for k in range(2*n+1)))
        connected_counts.append(all_counts[n] - sum(comb(n-1,k-1) * connected_counts[k] * all_counts[n-k]
                                                     for k in range(1,n)))
        assert counts['all'] == all_counts[n]
        assert sum(counts[r, 'connected'] for r in range(n+2)) == connected_counts[n]
        spheres = sum(counts[r, 'spheres'] for r in range(n+2))
        assert spheres == (162, 92172, 122561856)[n-1]
        print(n, [(counts[r, 'connected'], counts[r, 'spheres']) for r in range(n+2)], flush=True)
