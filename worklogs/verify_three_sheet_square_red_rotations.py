"""Check the rooted decoding and the closed-component rank loss for three-sheet packets."""

from verify_two_cyclic_return_splittings import after, components, defect, inverse
from verify_rectangle_return_group import square_group
from verify_flag_origami_realization import decode_triangulation, flag_matchings, regina


def from_cycles(n, cycles):
    result = list(range(n))
    for cycle in cycles:
        for i, j in zip(cycle, cycle[1:] + cycle[:1]):
            result[i] = j
    return result


def chart_data(k):
    patterns = (((0, 1),), ((1, 2),), ((0, 2),), ((0, 2, 1),))
    return [from_cycles(3*k, [tuple(3*i + s for s in pattern[0])
                              for i in range(k)]) for pattern in patterns]


def first_return(permutation, sites):
    indices = {site: i for i, site in enumerate(sites)}
    result = []
    for site in sites:
        target = permutation[site]
        while target not in indices:
            target = permutation[target]
        result.append(indices[target])
    return result


def construct(tau, alpha, beta, terminals):
    gamma = after(tau, after(beta, inverse(alpha)))
    backwards = inverse(gamma)
    splits = sorted(tau[x] for x in terminals)
    sheet = {dart: 3*i + role for i, split in enumerate(splits)
             for role, dart in enumerate((split, tau[split]))}
    prior = inverse(alpha)
    p = [-1]*(3*len(splits))
    for terminal in terminals:
        inorder = []
        dart = backwards[terminal]
        while dart != terminal:
            assert dart in splits
            inorder.append(dart)
            dart = backwards[dart]
        labels = inorder + [terminal]

        def wire(begin, end, target):
            if begin == end:
                p[sheet[prior[labels[begin]]]] = target
                return
            middle = (begin + end)//2
            node = sheet[labels[middle]]
            p[node+2] = target
            wire(begin, middle, node)
            wire(middle+1, end, node+2)

        wire(0, len(inorder), sheet[terminal])
    assert sorted(p) == list(range(len(p)))
    names = [None]*len(tau)
    for dart, site in sheet.items():
        names[dart] = site
    return p, names


def controls(p, names):
    k = len(p)//3
    r, s, t, c = chart_data(k)
    b = after(p, c)
    assert after(b, t) == after(p, r) and after(b, s) == after(p, t)
    assert all(len(components(a, m)) == 1 and defect(a, m) == 0
               for a, m in ((p, r), (p, t), (b, s), (b, t)))
    assert len(components(p)) == len(components(b))
    tau = [names.index(r[i]) for i in names]
    alpha = first_return(p, names)
    beta = first_return(b, [i+1 for i in names])
    gamma = after(tau, after(beta, inverse(alpha)))
    closed = (len(components(gamma)) - k)//2
    assert len(components(gamma)) == k + 2*closed
    x = after(p, r)
    y = after(p, t)
    group = square_group(x, r, y, s)
    assert group.abelianisation().rank() >= closed
    if not closed:
        assert all(len(components(a, z)) == 1 and defect(a, z) == 0
                   for a,z in ((beta,tau), (alpha,tau),
                               (inverse(beta), after(tau,alpha)),
                               (inverse(after(tau,beta)),alpha)))
    return alpha, beta, closed, group


def terminal_side(tau, gamma):
    assert all(tau[tau[i]] == i != tau[i] and gamma[gamma[i]] == i != gamma[i]
               for i in range(len(tau)))
    terminals = set()
    for part in components(tau, gamma):
        i = min(part)
        while i not in terminals:
            terminals.add(i)
            i = gamma[tau[i]]
    return terminals


def check_rank_flags(tri):
    beta, tau, third = flag_matchings(tri)
    alpha = after(tau, third)
    gamma = after(tau, after(beta, inverse(alpha)))
    p, names = construct(tau, alpha, beta, terminal_side(tau, gamma))
    assert len(p) == 18*tri.size()
    r, s, t, c = chart_data(len(p)//3)
    b = after(p, c)
    a_read = first_return(p, names)
    b_read = first_return(b, [i+1 for i in names])
    tau_read = [names.index(r[i]) for i in names]
    assert tuple(a_read) == tuple(alpha) and tuple(b_read) == tuple(beta)
    recovered = decode_triangulation((b_read, tau_read, after(tau_read, a_read)))
    assert recovered.isoSig() == tri.isoSig()
    assert len(components(p, r, s)) == 1
    for m, n, native_a, native_b in (
            (p, r, alpha, tau), (b, s, beta, tau),
            (p, t, alpha, gamma), (b, t, after(tau, after(beta, tau)), gamma)):
        assert len(components(m,n)) == len(components(native_a,native_b))
        assert defect(m,n) == 0
    assert max(len(components(p,r)), len(components(p,t)),
               len(components(b,s)), len(components(b,t))) > 1
    group = square_group(after(p,r), r, after(p,t), s)
    assert group.abelianisation() == tri.homology()
    group.simplify()
    if tri.isSphere():
        assert group.countGenerators() == 0


if __name__ == '__main__':
    p = [0, 4, 3, 1, 5, 2]
    _, _, closed, group = controls(p, [0, 1, 3, 4])
    assert closed == group.abelianisation().rank() == 1
    # Native twenty-flag sphere with three common trees and signed total one.
    tau = from_cycles(10, [(0, 6), (1, 8), (2, 4), (3, 7), (5, 9)])
    beta = from_cycles(10, [(2, 3), (4, 5), (6, 7, 8, 9)])
    rho = from_cycles(10, [(0, 2), (1, 4), (3, 8), (5, 6), (7, 9)])
    alpha = after(tau, after(beta, rho))
    gamma = after(tau, after(beta, inverse(alpha)))
    p, names = construct(tau, alpha, beta, terminal_side(tau, gamma))
    recovered_a, recovered_b, closed, group = controls(p, names)
    assert (recovered_a, recovered_b, closed) == (alpha, beta, 0)
    group.simplify()
    assert group.countGenerators() == 0
    # One rooted tree with four in-order splits tests internal branching.
    tau = [i ^ 1 for i in range(8)]
    alpha = [3, 7, 0, 2, 4, 6, 1, 5]
    gamma = from_cycles(8, [(1, 6, 2, 0, 4)])
    beta = after(tau, after(gamma, alpha))
    p, names = construct(tau, alpha, beta, set(range(1,8,2)))
    _, _, _, c = chart_data(4)
    assert first_return(p, names) == alpha
    assert first_return(after(p,c), [i+1 for i in names]) == beta
    for triangulation in (regina.Example3.threeSphere(), regina.Example3.lens(5, 2),
                          regina.Example3.sphereBundle(), regina.Example3.threeTorus()):
        check_rank_flags(triangulation)
    print('Verified the rank loss, rooted inverses and four noncontracted rank-flag inputs.')
