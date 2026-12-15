"""Check both surface links and their matching decoders in the three-table construction."""

from verify_doubled_partner_genus_halving import packet_addresses
from verify_fixed_boundary_guarded_fillings import filling_data
from verify_involution_packet_frontier import gates, matchings
from verify_second_guarded_filling import native_union, presentation
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def first_return(step, marked):
    result = {}
    for i in marked:
        j = step[i]
        while j not in marked:
            j = step[j]
        result[i] = j
    return result


def material(mu, native=False):
    size = len(mu)
    pi = tuple(2*j+k for j in mu for k in (0, 1))
    rows, _, first = filling_data(pi)
    addresses = packet_addresses(mu, len(first)//2)
    sites = {a: x for x, a in addresses.items()}
    s = list(range(len(first)))
    for left, right in gates(mu):
        x, y = sites[left], sites[right]
        s[x], s[y] = y, x
    for i in range(size):
        s[sites[i, 12]] = sites[(i-1) % size, 12]
    second = compose(s, first)
    d = compose(rows[1], inverse(second))
    e = compose(rows[0], inverse(second))
    d0 = compose(rows[0], inverse(first))
    e0port = first_return(d0, addresses)
    for i, j in enumerate(mu):
        slot = sites[i, 12]
        assert s[slot] == sites[(i-1) % size, 12]
        for _ in range(3):
            slot = e0port[slot]
        assert slot == sites[i, 3]
        slot = s[slot]
        assert slot == sites[j, 8]
        assert e0port[e0port[slot]] == sites[j, 12]
    dport = first_return(d, addresses)
    eport = first_return(e, addresses)
    back_d = {v: k for k, v in dport.items()}
    qs = {sites[i, 4] for i in range(size)}
    qstep = first_return(d, qs)
    for j in range(size):
        v = sites[j, 4]
        assert qstep[v] == sites[mu[(mu[j]+1) % size], 4]
        for _ in range(3):
            v = eport[v]
        for _ in range(6):
            v = back_d[v]
        for _ in range(2):
            v = eport[v]
        assert v == sites[mu[j], 4]

    htwice = 1+size//2-len(cycles(tuple((j+1) % size for j in mu)))
    assert htwice % 2 == 0
    n = len(s)
    euler_two = len(cycles(d))+len(cycles(e))+len(cycles(compose(rows[0], inverse(rows[1]))))-n
    assert euler_two == 2-htwice
    reached, pending = set(), [0]
    while pending:
        i = pending.pop()
        if i not in reached:
            reached.add(i)
            pending.extend((d[i], e[i]))
    assert len(reached) == n
    starts = [set(orbit[0] for orbit in cycles(row)) for row in (d0, s, e)]
    unseen = set(range(n))
    while unseen:
        start = next(iter(unseen))
        reached, pending = set(), [start]
        while pending:
            i = pending.pop()
            if i not in reached:
                reached.add(i)
                unseen.remove(i)
                pending.extend((d0[i], s[i]))
        euler = sum(len(reached & roots) for roots in starts)-len(reached)
        assert euler == (2-htwice if sites[0, 12] in reached else 2)
    if native:
        group, _, _, _ = presentation(pi, lambda *_args: s)
        h1 = group.abelianisation()
        assert h1.rank() == htwice and h1.countInvariantFactors() == 0
        tri = native_union(rows, first, second)
        assert tri.isValid()
        ideal = [v.linkEulerChar() for v in tri.vertices() if v.isIdeal()]
        assert sorted(ideal) == ([2-htwice]*2 if htwice else [])
        tri.simplify()
        h1 = tri.homology()
        assert h1.rank() == htwice and h1.countInvariantFactors() == 0
        if not htwice:
            assert tri.isSphere()


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--native', action='store_true')
    options = parser.parse_args()
    for size in (2, 4, 6, 8):
        count = 0
        for matching in matchings(list(range(size))):
            mu = tuple(matching[i] for i in range(size))
            material(mu, native=options.native and size <= 4)
            count += 1
        print(f'{size} packets: both links and matching readings checked for {count} inputs', flush=True)
