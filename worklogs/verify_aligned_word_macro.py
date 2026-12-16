"""Verify aligned positive-word substitutions using the physical occurrence permutations."""

from collections import Counter
from itertools import permutations, product

from verify_adaptive_cycle_certificates import compose
from verify_clock_cycle_substitution import inverse
from verify_smoothing_complete_bigons import planar, rotation


def is_planar(row_sites, variable_orders):
    r = rotation(variable_orders)
    f = rotation(row_sites)
    return planar(r, compose(inverse(f), compose(r, f)))


def numbered(site_words, variable_orders):
    numbering = {site: i for i, site in enumerate(site for row in site_words for site in row)}
    rows = [[numbering[s] for s in row] for row in site_words]
    blocks = [[numbering[s] for s in order] for order in variable_orders]
    assert sorted(s for order in blocks for s in order) == list(range(len(numbering)))
    return rows, blocks


def cyclic_equal(a, b):
    return len(a) == len(b) and any(a == b[i:] + b[:i] for i in range(len(b)))


def check_macro(words, starts, u, reverse, counts):
    """starts maps the chosen distinct row IDs to cyclic substring starting positions."""
    sites = [[(i, j) for j in range(len(row))] for i, row in enumerate(words)]
    names = {(i, j): name for i, word in enumerate(words) for j, name in enumerate(word)}
    copies = {}
    for i, j in starts.items():
        copy = [sites[i][(j + h) % len(sites[i])] for h in range(len(u))]
        assert [names[s] for s in copy] == u
        copies[i] = copy
    visit = sorted(copies, reverse=reverse)
    by_name = {x: [s for row in sites for s in row if names[s] == x] for x in set(names.values())}
    chosen = {x: [copies[i][j] for i in visit] for j, x in enumerate(u)}

    # Every old positive variable rotation satisfying the common consecutive order.
    options = []
    for x in sorted(by_name):
        block = chosen[x] if x in chosen else [by_name[x][0]]
        rest = [s for s in by_name[x] if s not in block]
        options.append([block + list(tail) for tail in permutations(rest)])

    # Fresh sites of the replaced rows, and separate physical definition sites.
    c, h = max(by_name) + 1, max(by_name) + 2
    n = len(sites)
    macro_site = {i: (n + 2, i) for i in visit}
    definition = [(n, j) for j in range(len(u) + 1)]
    ch = [(n + 1, 0), (n + 1, 1)]
    changed = []
    for i, row in enumerate(sites):
        if i not in copies:
            changed.append(row)
            continue
        j = starts[i]
        row = row[j:] + row[:j]
        assert row[:len(u)] == copies[i]
        changed.append([macro_site[i], *row[len(u):]])
    changed.extend([definition, ch])
    for s in macro_site.values():
        names[s] = c
    names.update(zip(definition, u + [h]))
    names.update(zip(ch, [c, h]))

    assert sum(map(len, changed)) == sum(map(len, sites)) - len(visit)*(len(u)-1) + len(u)+3
    actual_words = [[names[s] for s in row] for row in changed]
    assert actual_words[-2:] == [u + [h], [c, h]]
    # Tietze elimination of h and c is literal substitution c -> U on old relators.
    for old, now in zip(words, actual_words[:-2]):
        expanded = [a for x in now for a in (u if x == c else [x])]
        assert cyclic_equal(old, expanded)

    for orders in product(*options):
        old_rows, old_rot = numbered(sites, orders)
        new_rot = []
        for order in orders:
            x = names[order[0]]
            if x not in chosen:
                new_rot.append(order)
                continue
            assert order[:len(visit)] == chosen[x]
            survivor = definition[u.index(x)]
            new_rot.append([survivor] + order[len(visit):])
        new_rot += [[macro_site[i] for i in visit] + [ch[0]], [definition[-1], ch[1]]]
        new_rows, new_blocks = numbered(changed, new_rot)
        before = is_planar(old_rows, old_rot)
        after = is_planar(new_rows, new_blocks)
        counts[before, after] += 1
        assert not before or after, (u, words, starts, visit, orders)


def main():
    # Several copies consume an entire old variable block, leaving its defining singleton.
    fixtures = [
        ([[0, 1], [0, 1]], {0: 0, 1: 0}, [0, 1]),
        ([[0, 1, 2, 3], [0, 1, 4], [0, 1, 3], [4, 3]], {0: 0, 1: 0, 2: 0}, [0, 1]),
        ([[2, 0, 1], [1, 2, 3, 0], [0, 1, 2, 4], [0, 3, 1], [2, 2]],
         {0: 1, 1: 3, 2: 0}, [0, 1, 2]),
        ([[4, 1, 2, 3, 0], [0, 4, 1, 2, 3], [2, 3, 0, 4, 1], [0, 1, 4]],
         {0: 4, 1: 0, 2: 2}, [0, 4, 1, 2, 3]),
        ([[0, 1, 2, 0, 1, 2], [1, 2, 0, 3, 0], [0, 1, 2, 3], [0, 2, 1], [1, 2]],
         {0: 0, 1: 4, 2: 0}, [0, 1, 2]),
        ([[0, 1, 2], [0, 1, 3], [0, 1, 2], [0, 1, 3], [0, 1, 4]],
         {0: 0, 1: 0, 2: 0, 3: 0}, [0, 1]),
    ]
    # Rotate the source rows independently and attach a singleton anchor for every
    # variable. This gives connected planar instances with arbitrarily chosen cuts.
    for length in range(2, 6):
        for k in range(2, 5):
            base = list(range(length + 1))
            shifts = [i % len(base) for i in range(k)]
            words = [base[j:] + base[:j] for j in shifts] + [[x] for x in base]
            fixtures.append((words, {i: words[i].index(0) for i in range(k)}, base[:-1]))
    counts = Counter()
    for words, starts, u in fixtures:
        for reverse in (False, True):
            check_macro(words, starts, u, reverse, counts)
    assert counts[True, True] > 0 and counts[False, False] > 0
    print('Rotation counts (before, after):', dict(counts))


if __name__ == '__main__':
    main()
