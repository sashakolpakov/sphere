#!/usr/bin/env python3
"""Exact small checks for B/C-relative two-edge-cut atom substitution.

This verifies planar-map atom coefficients independently by permutation
enumeration and computes the analytic boundary constant.  It does not
replace the all-size cactus and PL arguments in the companion note.
"""
from itertools import permutations, combinations
from math import comb, pi, sqrt
import json


def mul(a, b, n):
    out = [0] * (n + 1)
    for i, x in enumerate(a[:n+1]):
        for j, y in enumerate(b[:n+1-i]):
            out[i+j] += x*y
    return out


def power(a, k, n):
    out = [1] + [0]*n
    for _ in range(k):
        out = mul(out, a, n)
    return out


def cycles(p):
    seen = set()
    ans = 0
    for i in range(len(p)):
        if i not in seen:
            ans += 1
            while i not in seen:
                seen.add(i)
                i = p[i]
    return ans


def connected(b, c, omitted=None):
    n = len(b)
    adj = [[] for _ in range(n)]
    for colour, p in enumerate((b, c)):
        for u, v in enumerate(p):
            if omitted is not None and colour == omitted[0] and u in omitted[1]:
                continue
            adj[u].append(v)
            adj[v].append(u)
    seen = {0}
    todo = [0]
    while todo:
        for v in adj[todo.pop()]:
            if v not in seen:
                seen.add(v)
                todo.append(v)
    return len(seen) == n


def rooted_code(b, c):
    inv = []
    for p in (b, c):
        q = [0]*len(p)
        for i, v in enumerate(p):
            q[v] = i
        inv.append(q)
    order = [0]
    names = {0: 0}
    for u in order:
        for p in (b, c, *inv):
            v = p[u]
            if v not in names:
                names[v] = len(order)
                order.append(v)
    return tuple(names[p[u]] for p in (b, c) for u in order)


def decompose(b, c):
    """Close canonical vertex-nonseparation classes, not deletion components."""
    n = len(b)
    perms = (b, c)
    parent = list(range(2*n))
    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a
    shores = []
    for colour in range(2):
        for pair in combinations(range(n), 2):
            if connected(b, c, (colour, frozenset(pair))):
                continue
            parent[find(colour*n+pair[0])] = find(colour*n+pair[1])
            adj = [[] for _ in range(n)]
            for d, p in enumerate(perms):
                for u, v in enumerate(p):
                    if d == colour and u in pair:
                        continue
                    adj[u].append(v)
                    adj[v].append(u)
            seen, todo = {0}, [0]
            while todo:
                for v in adj[todo.pop()]:
                    if v not in seen:
                        seen.add(v)
                        todo.append(v)
            shores.append(seen)
    groups = {}
    for u in range(n):
        signature = tuple(u in s for s in shores)
        groups.setdefault(signature, []).append(u)
    blocks = list(groups.values())
    owner = {u: j for j, block in enumerate(blocks) for u in block}
    series = {}
    for e in range(2*n):
        series.setdefault(find(e), []).append(e)
    series = [es for es in series.values() if len(es) > 1]
    virtual = {}
    for es in series:
        colour = es[0]//n
        assert all(e//n == colour for e in es)
        outgoing, incoming = {}, {}
        for e in es:
            u, v = e % n, perms[colour][e % n]
            assert owner[u] != owner[v]
            assert owner[u] not in outgoing and owner[v] not in incoming
            outgoing[owner[u]], incoming[owner[v]] = u, v
        assert outgoing.keys() == incoming.keys()
        assert len(outgoing) == len(es)
        for j, u in outgoing.items():
            virtual[colour, u] = incoming[j]
    assert sum(len(es)-1 for es in series) == len(blocks)-1
    rebuilt = [[None]*n for _ in range(2)]
    disconnected_before_closure = 0
    for j, block in enumerate(blocks):
        names = {u: i for i, u in enumerate(block)}
        aps = []
        oldadj = {u: [] for u in block}
        for colour, p in enumerate(perms):
            ap = []
            for u in block:
                v = virtual.get((colour, u), p[u])
                assert v in names
                ap.append(names[v])
                rebuilt[colour][u] = v
                if p[u] in names:
                    oldadj[u].append(p[u])
                    oldadj[p[u]].append(u)
            aps.append(tuple(ap))
        assert connected(*aps)
        assert all(connected(*aps, (colour, frozenset(pair)))
                   for colour in range(2)
                   for pair in combinations(range(len(block)), 2))
        bi = [0]*len(block)
        for u, v in enumerate(aps[0]):
            bi[v] = u
        assert cycles(aps[0])+cycles(aps[1])+cycles(tuple(bi[aps[1][u]] for u in range(len(block)))) == len(block)+2
        seen, todo = {block[0]}, [block[0]]
        while todo:
            for v in oldadj[todo.pop()]:
                if v not in seen:
                    seen.add(v)
                    todo.append(v)
        disconnected_before_closure += len(seen) != len(block)
    # The retained cyclic seam arrows restore the exact original matchings.
    for es in series:
        for e in es:
            colour, u = divmod(e, n)
            rebuilt[colour][u] = perms[colour][u]
    assert tuple(rebuilt[0]) == tuple(b) and tuple(rebuilt[1]) == tuple(c)
    return len(blocks), disconnected_before_closure


def enumerate_plane_maps(n):
    maps, atoms = set(), set()
    perms = list(permutations(range(n)))
    for b in perms:
        bi = [0]*n
        for u, v in enumerate(b):
            bi[v] = u
        for c in perms:
            if cycles(b) + cycles(c) + cycles(tuple(bi[c[u]] for u in range(n))) != n+2:
                continue
            if not connected(b, c):
                continue
            code = rooted_code(b, c)
            if code in maps:
                continue
            maps.add(code)
            decompose(b, c)
            if all(connected(b, c, (colour, frozenset(pair)))
                   for colour in range(2)
                   for pair in combinations(range(n), 2)):
                atoms.add(code)
    return len(maps), len(atoms)


def M(x):
    t = sqrt(1-8*x)
    return (t*t+10*t+5)/(4*(1+t)**2)


def main():
    degree = 12
    mc = [1] + [3*2**(n-1)*comb(2*n, n)//((n+1)*(n+2)) for n in range(1, degree+1)]
    ap = [0]*(degree+1)
    for n in range(1, degree+1):
        ap[n] = mc[n] - sum(ap[k]*power(mc, 2*k, n-k)[n-k] for k in range(1, n))
        assert ap[n] >= 0
    checks = []
    for n in range(1, 6):
        maps, atoms = enumerate_plane_maps(n)
        assert maps == mc[n], (n, maps, mc[n])
        assert atoms == ap[n], (n, atoms, ap[n])
        checks.append(dict(sheets=n, rooted_plane_maps=maps, bc_atoms=atoms))
    # The two-site central atom is disconnected after removing all series
    # edges, but its virtual B/C edges reconnect it.  Deletion components
    # would incorrectly split this atom.
    fixture = decompose((2, 3, 1, 0, 4, 5), (4, 5, 2, 3, 1, 0))
    assert fixture == (5, 1), fixture
    lo, hi = 0., 1/16
    for _ in range(90):
        x = (lo+hi)/2
        if 16*x*M(x)**2 < 1:
            lo = x
        else:
            hi = x
    x0 = (lo+hi)/2
    h = 16/pi - 81/16
    w = M(x0)+h
    mp = 8/(1+sqrt(1-8*x0))**3
    zap = x0*M(x0)*mp/(M(x0)+2*x0*mp)
    zh = 63/16-12/pi
    result = dict(
        checks=checks,
        disconnected_atom_regression=dict(blocks=fixture[0], disconnected_before_closure=fixture[1]),
        plane_map_atom_coefficients=ap[1:],
        x0=x0, M_x0=M(x0), H_at_1_over_16=h,
        W_boundary=w, rho=1/(16*w*w),
        tetrahedron_growth_base=4*w,
        implicit_derivative_at_boundary=2*(zap+zh)/w,
    )
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
