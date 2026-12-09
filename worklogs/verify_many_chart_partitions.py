"""Check the sphere, fixed-anchor contraction and inverse for every pair of
noncrossing partitions of an m-edge dipole. Requires Regina's Python module.
"""

import argparse
from collections import defaultdict
from itertools import combinations, product
from math import comb

from verify_simultaneous_expanding_anchor import regina_table


def noncrossing_partitions(m):
    def visit(blocks, site):
        if site == m:
            labels = {j: i for i, block in enumerate(blocks) for j in block}
            if any(labels[a] == labels[c] != labels[b] == labels[d]
                   for a, b, c, d in combinations(range(m), 4)):
                return
            yield tuple(tuple(block) for block in blocks)
            return
        for block in blocks:
            block.append(site)
            yield from visit(blocks, site + 1)
            block.pop()
        blocks.append([site])
        yield from visit(blocks, site + 1)
        blocks.pop()

    return list(visit([], 0))


def matching(partition, m):
    # The split-chart positive returns reverse the induced central rotations.
    # Its positive-to-negative fixed-colour matching is the inverse return.
    result = [0] * m
    for block in partition:
        for i, j in zip(block, block[1:] + block[:1]):
            result[i] = j
    return result


def script_and_table(first, second, m):
    b, u = matching(first, m), matching(second, m)
    seen = set()
    leaf_order = []
    script = []
    for root in range(m):
        if root in seen:
            continue
        queue = [root]
        seen.add(root)
        for site in queue:
            for neighbour in (b[site], u[site]):
                if neighbour not in seen:
                    seen.add(neighbour)
                    queue.append(neighbour)
        numbered = {j: i for i, j in enumerate(queue)}
        script.append((root, tuple((numbered[b[j]], numbered[u[j]]) for j in queue)))
        leaf_order.extend(queue)

    leaf_id = {site: i for i, site in enumerate(leaf_order)}
    rows = [[-1] * 4 for _ in range(4*m)]
    for site in range(m):
        central = ((m + leaf_id[site]), site, (site-1) % m, (site-1) % m)
        leaf = (site, m + leaf_id[site], m + leaf_id[u[site]], m + leaf_id[b[site]])
        for pos, mates in ((site, central), (m + leaf_id[site], leaf)):
            for colour, neg in enumerate(mates):
                rows[pos][colour] = 2*m + neg
                rows[2*m + neg][colour] = pos
    return tuple(script), rows


def cancel(rows, roots):
    rows = [row[:] for row in rows]
    removed = set()
    for root in roots:
        mate = rows[root][0]
        assert root not in removed and mate not in removed
        for colour in (1, 2, 3):
            a, b = rows[root][colour], rows[mate][colour]
            assert a != mate and b != root
            rows[a][colour] = b
            rows[b][colour] = a
        removed.update((root, mate))
    names = [i for i in range(len(rows)) if i not in removed]
    renumber = {old: new for new, old in enumerate(names)}
    return [[renumber[j] for j in rows[i]] for i in names]


def check(m):
    partitions = noncrossing_partitions(m)
    catalan = comb(2*m, m) // (m+1)
    assert len(partitions) == catalan
    fixed_anchors = {}
    completions = defaultdict(set)
    for first, second in product(partitions, repeat=2):
        script, rows = script_and_table(first, second, m)
        contracted = cancel(rows, [root for root, _ in script])
        for table in (rows, contracted):
            tri = regina_table(table)
            assert tri.isValid() and tri.isClosed() and tri.isSphere()
        anchor = tuple(tuple(row[1:]) for row in contracted)
        assert fixed_anchors.setdefault(script, anchor) == anchor
        k = tuple(row[0] for row in contracted)
        assert k not in completions[script]
        completions[script].add(k)
    print(f'{catalan**2} sphere tables and contractions, {len(fixed_anchors)} scripts, '
          f'largest script has {max(map(len, completions.values()))} distinct K matchings')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('m', type=int, nargs='?', default=5)
    args = parser.parse_args()
    if args.m < 1:
        parser.error('m must be positive')
    check(args.m)
