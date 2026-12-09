"""Verify three planar links that satisfy pairwise cusp constraints but have no realization."""
import argparse
from collections import Counter
from itertools import combinations
from pathlib import Path

from dessin_census import chart, completion_counts, cusp_cycles, rotate
from link_obstructions import fits_tetrahedra, partner_test, supported_partners

# b cycles each consecutive triple. Each tuple below is the table of t.
WITNESSES = (
    (3, 6, 9, 0, 11, 12, 1, 14, 15, 2, 18, 4, 5, 21, 7, 8, 23, 24, 10, 26,
     27, 13, 30, 16, 17, 33, 19, 20, 36, 31, 22, 29, 39, 25, 42, 45, 28, 47,
     40, 32, 38, 43, 34, 41, 46, 35, 44, 37),
    (3, 6, 9, 0, 11, 12, 1, 14, 15, 2, 18, 4, 5, 21, 7, 8, 23, 24, 10, 27,
     30, 13, 32, 16, 17, 33, 28, 19, 26, 36, 20, 39, 22, 25, 42, 37, 29, 35,
     45, 31, 47, 43, 34, 41, 46, 38, 44, 40),
    (3, 6, 9, 0, 12, 15, 1, 17, 18, 2, 20, 13, 4, 11, 21, 5, 24, 7, 8, 27,
     10, 14, 29, 30, 16, 33, 36, 19, 39, 22, 23, 42, 34, 25, 32, 45, 26, 47,
     40, 28, 38, 43, 31, 41, 46, 35, 44, 37),
)


def tetrahedral_options(cycles):
    options = {}
    for i, j in combinations(range(len(cycles)), 2):
        first, second = cycles[i], cycles[j]
        if len(first) != len(second):
            continue
        for shift in range(len(first)):
            u = {}
            for k, x in enumerate(first):
                y = second[(shift - k) % len(first)]
                u[x], u[y] = y, x
            if fits_tetrahedra(u):
                options[i, j, shift] = u
    return options


def pairwise_covers(cycles):
    """Enumerate all choices of offsets compatible on every pair of cusp pairs."""
    options = tetrahedral_options(cycles)
    neighbors = {option: set() for option in options}
    for left, right in combinations(options, 2):
        if set(left[:2]).isdisjoint(right[:2]) and fits_tetrahedra(options[left] | options[right]):
            neighbors[left].add(right)
            neighbors[right].add(left)

    all_cusps = set(range(len(cycles)))
    active = set(options)
    domain_sizes = [len(active)]
    while active:
        kept = {option for option in active if
                set(option[:2]).union(*(other[:2] for other in neighbors[option] & active))
                == all_cusps}
        if kept == active:
            break
        active = kept
        domain_sizes.append(len(active))

    covers = []

    def choose(unused, chosen, u):
        if not unused:
            covers.append((chosen, u))
            return
        first = min(unused)
        for option in sorted(active):
            i, j, _ = option
            if i == first and j in unused and all(prev in neighbors[option] for prev in chosen):
                choose(unused - {i, j}, chosen + (option,), u | options[option])

    choose(all_cusps, (), {})
    return domain_sizes, covers


def verify_witnesses():
    for index, t in enumerate(WITNESSES, 1):
        assert all(t[t[i]] == i and t[i] != i for i in range(len(t)))
        assert chart(t, 0)[0] == t  # chart also checks connectedness
        cycles = sorted(cusp_cycles(t), key=lambda c: (-len(c), min(c)))
        assert 16 - 24 + len(cycles) == 2
        assert supported_partners(cycles)
        sizes, covers = pairwise_covers(cycles)
        assert len(covers) == (1, 1, 2)[index - 1]
        print(f'Witness {index}: domains {sizes}; {len(covers)} pairwise-consistent covers.')
        for choices, u in covers:
            assert len(u) == len(t)
            a = [u[rotate(x, -1)] for x in range(len(t))]
            x = next(d for d in range(len(t)) if a[a[a[d]]] != d)
            trace = (x, a[x], a[a[x]], a[a[a[x]]])
            print(f'  {choices}: u b^(-1) follows {trace}.')
        assert completion_counts(t)[0] == 0


def regina_fibres(n):
    # Regina stores a link as interleaved b, t tables in canonical BFS order.
    # Convert to triple labels, then minimize over all roots for this file format.
    from sphere_fibres import census
    result = {}
    for code, count in census(n)[1].items():
        b, side = code[::2], code[1::2]
        order = [j for i in range(len(b)) if i == min(i, b[i], b[b[i]])
                 for j in (i, b[i], b[b[i]])]
        label = {v: i for i, v in enumerate(order)}
        t = tuple(label[side[v]] for v in order)
        key = min(chart(t, r)[0] for r in range(len(t)))
        assert key not in result
        result[key] = count
    return result


def verify_census(path, n, compare_regina, compare_sat):
    if compare_sat:
        from link_completion_sat import count as sat_count

    size = 12 * n
    data = path.read_bytes()
    assert len(data) % size == 0
    roots_after_parity = 0
    candidates = set()
    refinements = Counter()
    positive = {}
    spurious = set()
    for start in range(0, len(data), size):
        t = tuple(data[start:start + size])
        assert t not in candidates
        candidates.add(t)
        cycles = cusp_cycles(t)
        widths = Counter(map(len, cycles))
        assert len(cycles) == 2 * n + 2 and all(c % 2 == 0 for c in widths.values())
        rooted = {chart(t, d)[0] for d in range(size)}
        assert t == min(rooted)
        roots_after_parity += len(rooted)
        weak, strong, _ = partner_test(cycles, size)
        refinements['single graph'] += weak
        refinements['partial cubic'] += strong
        if strong and supported_partners(cycles):
            refinements['pairwise support'] += 1
            counts = completion_counts(t, cycles)
            if compare_sat:
                assert sat_count(t) == counts
            _, num_realizations = counts
            if num_realizations:
                positive[t] = num_realizations
            else:
                spurious.add(t)
    if n == 4:
        assert spurious == set(WITNESSES)
    if compare_regina:
        assert positive == regina_fibres(n)
    print(f'N={n}: {roots_after_parity} rooted and {len(candidates)} unrooted parity candidates.')
    print(dict(refinements), f'{len(positive)} realizable, {sum(positive.values())} realizations.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--candidates', type=Path, help='binary output of planar_link_candidates')
    parser.add_argument('--tetrahedra', type=int, choices=range(1, 5), default=4)
    parser.add_argument('--regina', action='store_true',
                        help='compare every positive fibre with the independent Regina census')
    parser.add_argument('--sat', action='store_true',
                        help='check labelled-link realizations and oriented isomorphism classes with the Boolean solver')
    args = parser.parse_args()
    verify_witnesses()
    if args.candidates:
        verify_census(args.candidates, args.tetrahedra, args.regina, args.sat)
