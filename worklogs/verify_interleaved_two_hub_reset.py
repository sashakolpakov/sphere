"""Occurrence audit for the simultaneous interleaved U/b register reset.

This is a local move audit, not a gluing census.  It checks arbitrary-arity
subset splits, both legal switch forests, and the single-radial stellar
copy variant.  The latter deliberately fails the full-register test.
"""
import json
import sys
from collections import defaultdict

try:
    import regina as R
    R.Triangulation3
except AttributeError:
    from regina import engine as R
    sys.modules['regina'] = R

from verify_nested_pair_register_reset import (
    attach, ed, faces, getface, hub_at, mate, point, rails, ring, transfer,
)
from verify_stellar_router_pooling import State, pick_edge


def subset_split(t, ports, who):
    """Replace one hub by r sectors and one opposite cone centre."""
    assert len(ports) >= 2
    cuts = []
    for port in ports:
        i, f, abc = getface(t, port, who)
        order = (*abc, f)
        other = mate(t, (i, f))
        perm = t.tetrahedron(i).adjacentGluing(f)
        cuts.append([((i, f), order),
                     (other, tuple(perm[j] for j in order))])
    for pair in cuts:
        i, f = pair[0][0]
        t.tetrahedron(i).unjoin(f)
    donor_ids = sorted({point(t, loc[0], order[2])
                        for pair in cuts for loc, order in pair})
    assert len(donor_ids) == len(ports)
    cap_by_donor = defaultdict(list)
    cap_by_port = []
    for pair in cuts:
        caps = []
        for (i, f), order in pair:
            donor = point(t, i, order[2])
            j = t.size()
            t.newTetrahedron()
            attach(t, (j, 3), (i, f), order)
            caps.append(j)
            cap_by_donor[donor].append(j)
        cap_by_port.append(caps)
    for one, two in cap_by_port:
        attach(t, (one, 2), (two, 2), range(4))
    for pair in cap_by_donor.values():
        assert len(pair) == 2
        for f in (0, 1):
            attach(t, (pair[0], f), (pair[1], f), range(4))
    assert t.isValid() and t.isSphere()
    centre = cap_by_port[0][0], 3
    donors = [(cap_by_donor[d][0], 2) for d in donor_ids]
    return centre, donors


def fixture(lengths, clone=False):
    """lengths gives numbers of virgin slots on each q-to-g and g-to-q arc."""
    r = len(lengths)
    names = []
    for i, (left, right) in enumerate(lengths):
        names.append(f'q{i}')
        names += [f'a{i}.{j}' for j in range(left)]
        names.append(f'g{i}')
        names += [f'b{i}.{j}' for j in range(right)]
    ports = {name: (2*i+1, 0, 1) for i, name in enumerate(names)}
    t = ring(len(names))
    w, us = subset_split(t, [ports[f'q{i}'] for i in range(r)], (0, 2))
    v, bs = subset_split(t, [ports[f'g{i}'] for i in range(r)], (0, 3))
    # Fix the old donor at each guard before the first merger.  Afterwards
    # a previously merged donor also appears there through the v face.
    guard_us = [hub_at(t, ports[f'g{i}'], us) for i in range(r)]
    assert len({point(t, *u) for u in guard_us}) == r
    for i in range(r):
        guard = ports[f'g{i}']
        old_u = guard_us[i]
        assert point(t, *v) != point(t, *old_u)
        transfer(t, guard, v, old_u)
    virgin = [name for name in names if name[0] in ('a', 'b')]
    assert len({rails(t, ports[name], v) for name in virgin}) == 1
    selected_bs = [hub_at(t, ports[f'q{i}'], bs) for i in range(r)]
    assert len({point(t, *b) for b in selected_bs}) == r
    for i, b in enumerate(selected_bs):
        getface(t, ports[f'q{i}'], w)
        getface(t, ports[f'q{i}'], b)

    if clone:
        state = State.__new__(State)
        state.t = t
        state.vr = {'K': (0, 0), 'U': v, 'receipt': w}
        state.vr.update({f'bank{i}': b for i, b in enumerate(selected_bs)})
        state.er = dict(ports)
        state.er['copy_axis'] = pick_edge(t, point(t, 0, 0), point(t, *w))
        degree, surplus = state.star('copy_axis', 'K', 'router')
        assert degree == surplus == 2*r
        t, ports, v, w = state.t, state.er, state.vr['U'], state.vr['receipt']
        router = state.vr['router']
        selected_bs = [state.vr[f'bank{i}'] for i in range(r)]
    else:
        router = w

    for i, b in enumerate(selected_bs):
        q = ports[f'q{i}']
        assert point(t, *router) != point(t, *b)
        getface(t, q, router)
        getface(t, q, b)
        transfer(t, q, router, b)
    u_rails = {rails(t, ports[name], v) for name in virgin}
    b_rails = {rails(t, ports[name], router) for name in virgin}
    assert len(u_rails) == 1
    if clone:
        assert point(t, *w) != point(t, *router)
        assert len({a for a, b in b_rails}) == 1
        assert len({b for a, b in b_rails}) == r
        assert t.size() == 2*len(names) + 6*r
    else:
        assert len(b_rails) == 1
        assert t.countVertices() == 4
        assert t.size() == 2*len(names) + 4*r
        assert t.isoSig() == ring(len(names) + 2*r).isoSig()
    assert t.isValid() and t.isSphere()
    return dict(arity=r, original_slots=len(names), clone=clone,
                tetrahedra=t.size(), live_U_rails=len(u_rails),
                live_b_K_rails=len({a for a, b in b_rails}),
                live_b_z_rails=len({b for a, b in b_rails}),
                doubled_ring=(not clone))


if __name__ == '__main__':
    profiles = [[(1, 2), (2, 1)],
                [(1, 1), (2, 3), (3, 1)],
                [(1, 2), (2, 1), (1, 3), (2, 2)]]
    print(json.dumps([fixture(p, clone) for p in profiles for clone in (False, True)],
                     indent=2))
