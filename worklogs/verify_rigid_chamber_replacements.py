"""Count black-rooted, colour-named non-Hamiltonian sphere atoms and their rigid ports.

With the reference matching set to the identity, the remaining three
permutations are defined up to simultaneous conjugacy in S_n. Choose the
first up to S_n, the second up to its centralizer, and the third up to the
joint centralizer. For a connected table the final centralizer acts freely
on black chambers. Thus n/|Z| counts all black-rooted versions and
#eligible_black_ports/|Z| counts those with an eligible root. No colour
permutation or shore exchange is taken in this enumeration.

Run with Regina importable. The default is exhaustive through six pairs.
"""

import argparse
from collections import Counter
from itertools import combinations, permutations, product

from verify_all_colour_sphere_atom_series import atom, canonical
from verify_edge_orbit_sphere_registration import (
    cycles,
    inverse,
    relative,
    triangulation,
)


def conjugacy_classes(group, conjugation, size):
    """Representatives and stabilizers for conjugating one more named matching."""
    unseen = set(range(size))
    while unseen:
        p = min(unseen)
        stabilizer = []
        for g in group:
            image = conjugation[g][p]
            unseen.discard(image)
            if image == p:
                stabilizer.append(g)
        yield p, stabilizer


def simple_cap(rows, i):
    return len({p[i] for p in rows}) == 4


def count(n, port_filter=simple_cap):
    perms = list(permutations(range(n)))
    ids = {p: i for i, p in enumerate(perms)}
    inverses = [inverse(p) for p in perms]
    conjugation = [
        [ids[tuple(g[p[j]] for j in back)] for p in perms]
        for g, back in zip(perms, inverses, strict=True)
    ]
    hamiltonian = [[len(cycles(relative(a, b))) == 1 for b in perms] for a in perms]
    masks = [mask for mask in range(1 << n) if 2 <= mask.bit_count() < n]
    images = [
        [sum(1 << p[i] for i in range(n) if mask >> i & 1) for mask in masks]
        for p in perms
    ]
    group = range(len(perms))
    rooted = unrooted = 0
    all_rooted = all_unrooted = 0
    histogram = Counter()
    example = None
    for a, za in conjugacy_classes(group, conjugation, len(perms)):
        if hamiltonian[0][a]:
            continue
        for b, zab in conjugacy_classes(za, conjugation, len(perms)):
            if hamiltonian[0][b] or hamiltonian[a][b]:
                continue
            intersections = [
                (m & x & y, m.bit_count() - 1)
                for m, x, y in zip(masks, images[a], images[b], strict=True)
            ]
            for c, zabc in conjugacy_classes(zab, conjugation, len(perms)):
                if hamiltonian[0][c] or hamiltonian[a][c] or hamiltonian[b][c]:
                    continue
                rows = (perms[0], perms[a], perms[b], perms[c])
                if canonical(rows) is None or not atom(rows):
                    continue
                tri = triangulation(rows)
                if not (tri.isValid() and tri.isClosed() and tri.isSphere()):
                    continue
                assert n % len(zabc) == 0
                all_rooted += n // len(zabc)
                all_unrooted += 1
                ports = [i for i in range(n) if port_filter(rows, i)]
                if not ports:
                    continue
                # A black-heavy shore with k black sites and k-1 whites has
                # boundary four iff every white site lies in all four images.
                if any(
                    (common & image).bit_count() >= required
                    for (common, required), image in zip(
                        intersections, images[c], strict=True
                    )
                ):
                    continue
                # The simultaneous centralizer acts freely on a connected table's black sites.
                num, rem = divmod(len(ports), len(zabc))
                assert rem == 0
                rooted += num
                unrooted += 1
                histogram[len(ports), len(zabc)] += 1
                if example is None:
                    example = rows, ports[0], tri.isoSig()
    return rooted, unrooted, histogram, example, (all_rooted, all_unrooted)


def check_four_by_raw_shores():
    """Cross-check the rooted action and cut tests by listing physical vertex shores."""
    n = 4
    perms = list(permutations(range(n)))
    candidates = set()
    seen = set()
    for triple in product(perms, repeat=3):
        rows = (perms[0], *triple)
        if len({p[0] for p in rows}) != 4:
            continue
        key = canonical(rows)
        if key is None or key in seen:
            continue
        seen.add(key)
        if any(len(cycles(relative(a, b))) == 1 for a, b in combinations(rows, 2)):
            continue
        edges = [(v, n + p[v]) for p in rows for v in range(n)]
        for mask in range(1, 1 << (2 * n - 1)):
            crossing = sum(((mask >> v) ^ (mask >> w)) & 1 for v, w in edges)
            size = mask.bit_count()
            if crossing == 2 or (crossing == 4 and size % 2 and 1 < size < 2 * n - 1):
                break
        else:
            tri = triangulation(rows)
            if tri.isValid() and tri.isClosed() and tri.isSphere():
                candidates.add(key)
    assert len(candidates) == 8


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--through", type=int, default=6)
    args = parser.parse_args()
    if args.through >= 4:
        check_four_by_raw_shores()
    for size in range(3, args.through + 1):
        rooted, unrooted, histogram, example, totals = count(size)
        expected = {3: (0, 0), 4: (8, 8), 5: (96, 72), 6: (2340, 1350)}
        if size in expected:
            assert (rooted, unrooted) == expected[size]
            assert (
                totals
                == {3: (0, 0), 4: (110, 32), 5: (2910, 582), 6: (65094, 11048)}[size]
            )
        print(
            f"{size} pairs: {rooted} rooted choices; {unrooted} eligible colour-named tables",
            flush=True,
        )
        print(
            f"  (eligible black ports, centralizer order): {sorted(histogram.items())}"
        )
        if example:
            print(f"  example rows, port, native signature: {example}", flush=True)
        print(
            f"  all non-Hamiltonian sphere atoms (rooted, colour-named unrooted): {totals}",
            flush=True,
        )
