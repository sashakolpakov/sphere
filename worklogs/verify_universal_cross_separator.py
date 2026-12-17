"""Build and read the one-separator paired-edge chart on flag triangulations."""

from regina import engine as regina
from verify_clock_cycle_substitution import cycles, inverse
from verify_flag_origami_realization import decode_triangulation, flag_matchings
from verify_planar_edge_fold_gate_criterion import cone_homology, stats
from verify_refined_return_face_access import Components
from verify_simultaneous_cube_insertions import material


def paired_chart(steps):
    size = len(steps[0])
    half = size // 2

    def turn(first, second):
        return [steps[first if i < half else second][i] for i in range(size)]

    p = turn(0, 2) + [size + j for j in turn(2, 3)]
    b = turn(0, 1) + [size + j for j in turn(1, 3)]
    rho = list(range(size, 2 * size)) + list(range(size))
    back_p, back_b = inverse(p), inverse(b)
    added = []

    def bridge(rot, back, midpoint, midpoint_back, before, after):
        a, c = len(p), len(p) + 1
        prev, nxt = back[before], rot[after]
        assert prev != after
        rot.extend((before, nxt))
        back.extend((prev, after))
        rot[prev], back[before] = a, a
        rot[after], back[nxt] = c, c
        midpoint.extend((c, a))
        midpoint_back.extend((c, a))
        rho.extend((c, a))
        added.append((a, c))

    def spanning_faces(omitted):
        components = Components(range(size))
        for colour, row in enumerate(steps):
            if colour != omitted:
                for i in range(half):
                    components.join(i, row[i])
        for i in range(half):
            j = steps[omitted][i]
            if components.find(i) != components.find(j):
                components.join(i, j)
                yield i, j

    for positive, negative in spanning_faces(3):
        bridge(p, back_p, b, back_b, negative, positive)
    for positive, negative in spanning_faces(0):
        bridge(b, back_b, p, back_p, size + positive, size + negative)
    bridge(p, back_p, b, back_b, size, 0)
    assert inverse(p) == back_p and inverse(b) == back_b
    return p, b, rho, added


def read_original(p, b, rho, left, positive):
    original = set(left) | {rho[i] for i in left}

    def surviving(row, i):
        j = row[i]
        while j not in original:
            j = row[j]
        return j

    right = {rho[i]: i for i in left}
    adj = [dict() for _ in range(4)]
    for i in left:
        j = rho[i]
        if i in positive:
            arrows = ((0, surviving(p, i)), (2, right[surviving(p, j)]),
                      (1, right[surviving(b, j)]))
        else:
            arrows = ((2, surviving(p, i)), (1, surviving(b, i)),
                      (3, right[surviving(p, j)]))
        for colour, target in arrows:
            for old, new in ((i, target), (target, i)):
                assert adj[colour].get(old, new) == new
                adj[colour][old] = new
    return [[row[i] for i in left] for row in adj]



def intrinsic_banks(p, b, rho):
    # A connector meets its mate at their new midpoint. Genuine pairs have
    # disjoint endpoints even after all the connectors have been installed.
    owners = [{i: c for c, orbit in enumerate(cycles(row)) for i in orbit}
              for row in (p, b)]
    keep = {i for i, j in enumerate(rho) if all(own[i] != own[j] for own in owners)}
    piece = Components(keep)
    old_rows = []
    for row in (p, b):
        next_old = {}
        for orbit in cycles(row):
            old = [i for i in orbit if i in keep]
            for i, j in zip(old, old[1:] + old[:1]):
                next_old[i] = j
                piece.join(i, j)
        old_rows.append(next_old)
    edges = {}
    for i in keep:
        a, j = piece.find(i), piece.find(rho[i])
        edges.setdefault(a, set()).add(j)
    first = next(iter(edges))
    shore, todo = {first: False}, [first]
    while todo:
        a = todo.pop()
        for j in edges[a]:
            if j not in shore:
                shore[j] = not shore[a]
                todo.append(j)
            assert shore[j] != shore[a]
    assert len(shore) == len(edges)
    for choice in (True, False):
        bank = sorted(i for i in keep if shore[piece.find(i)] == choice)
        yield bank, {i for i in bank if old_rows[0][i] == old_rows[1][i]}

def check(tri):
    old = flag_matchings(tri)
    half = len(old[0])
    rows = (list(range(half)), *old)
    steps = [[half + j for j in row] + inverse(row) for row in rows]
    size = 2 * half
    p, b, rho, bridges = paired_chart(steps)
    bank, pos = next((bank, pos) for bank, pos in intrinsic_banks(p, b, rho) if 0 in bank)
    assert read_original(p, b, rho, bank, pos) == steps
    assert decode_triangulation(old).isoSig() == tri.isoSig()
    assert all(stats(rot, rho, len(p) // 2)[0] == 0 for rot in (p, b))
    back = inverse(p)
    assert len(cycles(p)) + len(cycles(b)) + len(cycles([back[i] for i in b])) == len(p) + 2
    assert cone_homology(p, b, rho, len(p) // 2) == tri.homology().rank() + tri.homology().torsionRank(2)
    mesh = material((rho, p, b))
    assert mesh.isValid() and mesh.isClosed()
    assert mesh.homology() == tri.homology()
    assert mesh.isSphere() == tri.isSphere()
    print(tri.isoSig(), 'tetrahedra', tri.size(), 'chart edges', len(p),
          'bridges', len(bridges), 'H1', mesh.homology(), flush=True)


if __name__ == '__main__':
    for source in (regina.Example3.threeSphere, regina.Example3.sphereBundle,
                   lambda: regina.Example3.lens(5, 2), regina.Example3.threeTorus):
        check(source())
