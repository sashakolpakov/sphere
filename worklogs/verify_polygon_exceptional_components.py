"""Trace the ordinary contacts and test their two incidence counts."""

from verify_two_cyclic_return_splittings import after, components, inverse
from verify_origami_johansson_lifts import quotient_group


def parts(adjacency):
    pool = set(adjacency)
    result = []
    while pool:
        seed = next(iter(pool))
        pending = [seed]
        reached = {seed}
        for i in pending:
            for j in adjacency[i]-reached:
                reached.add(j)
                pending.append(j)
        result.append(reached)
        pool -= reached
    return result


def join(adjacency, i, j):
    adjacency[i].add(j)
    adjacency[j].add(i)


def analyze(l):
    k = len(l)
    t = list(range(1,k)) + [0]
    m = after(inverse(l),t)
    mi = inverse(m)
    high = [cycle for cycle in components(l) if len(cycle) >= 3]
    block = {i: j for j, cycle in enumerate(high) for i in cycle}
    l0 = [i if i in block else l[i] for i in range(k)]
    owners = components(l0,m)
    a = len(owners)
    # Follow an incident edge to the opposite rotation, then continue at
    # ordinary two-valent vertices up to the next exceptional port or cut.
    def contact(role, port):
        site = m[port] if role else port
        while True:
            role = 1-role
            name = mi[site] if role else site
            if name in block:
                return role, name
            if l[name] == name:
                return None
            site = m[l[name]] if role else l[name]

    contacts = {(role,i): contact(role,i) for role in (0,1) for i in block}
    h_adj = {i:set() for i in block}
    role_adj = {(role,block[i]):set() for role,i in contacts}
    ends = 0
    for (role,i), other in contacts.items():
        if other is None:
            ends += 1
        else:
            side, j = other
            assert contacts[other] == (role,i)
            join(h_adj,i,j)
            join(role_adj,(role,block[i]),(side,block[j]))
    h = parts(h_adj)
    cores = parts(role_adj)
    for j in range(len(high)):
        join(role_adj,(0,j),(1,j))
    macro = parts(role_adj)
    macro_rank = len(high) - len(cores) + len(macro)
    forest_excess = len(h) - a - len(macro) + 1

    # Close the signed ordinary graph at all former cuts. Before/after
    # corners of an ordinary fixed dart i are i and M i.
    boundary = {i:set() for i in range(k)}
    marked = set()
    for i in range(k):
        if l0[i] == i:
            join(boundary,i,m[i])
            marked.add(i)
        elif i < l0[i]:
            join(boundary,i,l0[i])
            join(boundary,m[i],m[l0[i]])
    circles = parts(boundary)
    ordinary_edges = sum(i < l0[i] for i in range(k))
    gamma = 2*a-len(components(m))+ordinary_edges-len(circles)
    open_boundaries = sum(bool(marked & circle) for circle in circles)
    closed_h = len(h) - ends//2
    assert open_boundaries >= closed_h

    s = after(m, after(inverse(l),mi))
    K = after(l,s)
    high_sites = set(block) | {m[i] for i in block}
    twice_genus = 0
    for orbit in components(l,s):
        if high_sites & set(orbit):
            counts = [sum(bool(set(cycle) & set(orbit)) for cycle in components(row))
                      for row in (l,s,K)]
            twice_genus += 2+len(orbit)-sum(counts)
    group = quotient_group(l,m)
    rank = group.abelianisation().rank()
    assert rank >= forest_excess
    # The Euler calculation over F_2 is needed in the presence of torsion.
    h1 = group.abelianisation()
    mod_two = rank + sum(not int(str(h1.invariantFactor(i)))%2
                         for i in range(h1.countInvariantFactors()))
    assert mod_two >= gamma+macro_rank+twice_genus+open_boundaries-closed_h-a+forest_excess
    unsupported = sum(all(l[i]!=i for i in owner) for owner in owners)
    if h1.isTrivial():
        assert forest_excess == 0
        assert gamma+macro_rank+twice_genus <= unsupported
    return group, a


if __name__ == '__main__':
    for pi in ([2,4,0,1,3], [0,5,4,1,2,3], [4,8,7,10,0,1,9,2,3,6,5],
               [1,2,3,0], [2,1,4,3,0,5]):
        group, a = analyze(pi)
        group.simplify()
        assert group.countGenerators() == 0
    group, a = analyze([2,0,1])
    assert not group.abelianisation().isTrivial()
    print('Checked cubic, quartic and quintic examples, multiple carriers and the incidence counts.')
