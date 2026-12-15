"""Construct the prime tree action and reverse its marked cotree cuts."""

from math import isqrt

from verify_prime_block_symmetric_monodromy import (
    cycle_type, insert_melon, recover, signs_of_two_colour_returns, simplex_chambers,
)
from verify_rigid_plane_pair import components, returns, splice_white


def connect_black_shore(rows):
    old_size = len(rows[0])
    patches = []
    for white in range(old_size):
        r, v = returns(rows)
        ids = components(r, v)
        if ids[rows[0].index(white)] != ids[rows[1].index(white)]:
            patches.append(splice_white(rows, white))
    if len(patches) % 2:
        patches.append(splice_white(rows, patches[0]))
    r, v = returns(rows)
    assert len(set(components(r, v).values())) == 1
    return patches


def cycle_ids(word):
    ids = {}
    for start in range(len(word)):
        i = start
        while i not in ids:
            ids[i] = start
            i = word[i]
    return ids


def cotree_edges(r, v):
    parent = {}

    def root(vertex):
        while vertex in parent:
            vertex = parent[vertex]
        return vertex

    r_vertex, v_vertex = cycle_ids(r), cycle_ids(v)
    cotree = []
    for i in range(len(r)):
        a = root((0, r_vertex[i]))
        b = root((1, v_vertex[i]))
        if a == b:
            cotree.append(i)
        else:
            parent[a] = b
    return cotree


def cut_black_site(rows, site):
    """Open the two incident 13 ports of this black site."""
    new = len(rows[0])
    for colour, row in enumerate(rows):
        if colour in (0, 2):
            row.append(new)
        else:
            row.append(row[site])
            row[site] = new
    return new


def restore_marked_cuts(rows, marked):
    # Discover every white partner and original split site from the table.
    partner = {u: rows[0][u] for u in marked}
    assert len(set(partner.values())) == len(partner)
    for u, z in partner.items():
        assert rows[2][u] == z
        x = rows[1].index(z)
        assert rows[3][x] == z and x not in marked
        for colour in (1, 3):
            rows[colour][x] = rows[colour][u]
    return [[white for black, white in enumerate(row) if black not in marked] for row in rows]


def check():
    rows = simplex_chambers()
    m = len(rows[0])
    n = m // 12
    original = [row.copy() for row in rows]
    patches = connect_black_shore(rows)
    r, v = returns(rows)
    reserved = next(i for i in range(m) if r[i] != i and r[r[i]] == i)
    cotree = cotree_edges(r, v)
    assert len(cotree) == len(patches) + 1 and len(cotree) % 2 == 1
    before_cuts = [row.copy() for row in rows]
    marked = {cut_black_site(rows, i) for i in cotree}
    r, v = returns(rows)
    assert len(set(components(r, v).values())) == 1 and not cotree_edges(r, v)
    assert r[reserved] != reserved and r[r[reserved]] == reserved
    assert signs_of_two_colour_returns(rows) == [1, 0, 1, 1, 0, 1]
    assert not recover(rows)[0]
    q = len(r)
    bound = 24 * n + 15
    p = next(k for k in range(bound + 1, 2 * bound)
             if all(k % d for d in range(2, isqrt(k) + 1)))
    counts = {0: 5, 1: 2, 3: p - q - 7}
    for colour, count in counts.items():
        for _ in range(count):
            insert_melon(rows, colour, reserved)
    r, v = returns(rows)
    assert len(set(components(r, v).values())) == 1 and not cotree_edges(r, v)
    assert signs_of_two_colour_returns(rows) == [0, 1, 1, 1, 1, 0]
    assert cycle_type(r)[7] == 1 and all(k <= 5 or k == 7 for k in cycle_type(r))
    histogram, without_melons = recover(rows)
    assert histogram == counts
    recovered = restore_marked_cuts(without_melons, marked)
    assert recovered == before_cuts
    for centre in reversed(patches):
        old_white, added_white = recovered[0][centre], recovered[2][centre]
        assert recovered[1][centre] == old_white and recovered[3][centre] == added_white
        for colour, row in enumerate(recovered):
            row.pop()
            if colour in (0, 1):
                row[row.index(added_white)] = old_white
    assert recovered == original
    print(f"{m} sites, {len(patches)} connecting and parity splices, {len(cotree)} cotree cuts, "
          f"{q} sites before padding, prime {p}. All original matchings recovered.")


if __name__ == "__main__":
    check()
