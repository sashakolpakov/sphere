"""Explicit four-octahedron target for the native two-chamber table.

Use SnapPy's Python environment.  The exact geometric certificate is the
checkerboard gluing of four regular ideal octahedra, with four sectors
around every edge.  Numerical volumes below are diagnostics, not interval
certificates for an arbitrary candidate.
"""
import argparse
import itertools
import json
import math

import snappy

if not __debug__:
    raise RuntimeError("This exact checker requires Python assertions; do not use -O")


def target(with_weights=False):
    # Ideal octahedron vertices are the six edges of an abstract tetrahedron.
    pole0, pole1 = (0, 1), (2, 3)
    belt = [(0, 2), (0, 3), (1, 3), (1, 2)]
    slots = [(pole0, pole1, belt[i], belt[(i + 1) % 4])
             for i in range(4)]
    data = []
    weights = []
    for tetrahedron_bit, double_bit, sector in itertools.product(
            range(2), range(2), range(4)):
        neighbours, maps, row_weights = [], [], []
        for opposite in range(4):
            weight = [0, 0, 0]
            if opposite >= 2:
                next_sector = (sector + (1 if opposite == 2 else -1)) % 4
                neighbour = (tetrahedron_bit * 2 + double_bit) * 4 + next_sector
                permutation = [0, 1, 3, 2]
            else:
                face = [slots[sector][j] for j in range(4) if j != opposite]
                common_vertex = set(face[0]).intersection(*map(set, face[1:]))
                # Star triangles are doubled; original-face triangles join
                # the two tetrahedron blocks.
                t, d = tetrahedron_bit, double_bit
                if common_vertex:
                    d ^= 1
                else:
                    t ^= 1
                    original_face = ({0, 1, 2, 3} -
                                     set().union(*map(set, face))).pop()
                    if original_face:
                        weight[original_face - 1] = (
                            1 if tetrahedron_bit == 0 else -1)
                neighbour = (t * 2 + d) * 4 + sector
                permutation = [0, 1, 2, 3]
            neighbours.append(neighbour)
            maps.append(permutation)
            row_weights.append(weight)
        data.append((neighbours, maps))
        weights.append(row_weights)

    # Supply a consistent orientation explicitly, so SnapPy has no reason
    # to change local vertex coordinates before the exact chain evaluation.
    changes = [([1, 0, 2, 3] if ((t // 8) + ((t // 4) % 2)) % 2
                else [0, 1, 2, 3]) for t in range(16)]
    oriented_data, oriented_weights = [], []
    for t, (neighbours, maps) in enumerate(data):
        r = changes[t]  # These changes are involutions.
        nn, pp, ww = [None] * 4, [None] * 4, [None] * 4
        for f, u in enumerate(neighbours):
            nn[r[f]] = u
            pp[r[f]] = [changes[u][maps[f][r[i]]] for i in range(4)]
            ww[r[f]] = weights[t][f]
        oriented_data.append((nn, pp))
        oriented_weights.append(ww)
    data, weights = oriented_data, oriented_weights

    # Check every facet pairing before handing the exact table to SnapPy.
    for t, (neighbours, maps) in enumerate(data):
        for f, u in enumerate(neighbours):
            p = maps[f]
            assert data[u][0][p[f]] == t
            q = data[u][1][p[f]]
            assert all(q[p[i]] == i for i in range(4))
    M = snappy.Manifold("empty")
    M._from_tetrahedra_gluing_data(data)
    assert M._get_tetrahedra_gluing_data() == data
    M.init_hyperbolic_structure()
    assert M._get_tetrahedra_gluing_data() == data
    M.set_name("native_two_chamber_shadow")
    assert M.num_tetrahedra() == 16
    assert M.num_cusps() == 6
    assert M.is_orientable()
    return (M, weights) if with_weights else M


def native_betas(M, weights):
    """Exact cusp kernels for H1 of the native dual graph.

    Original-face crossings have graph-edge weights; doubling faces
    have weight zero. The kernel is the native drilled-curve meridian.
    """
    gluings = M._get_tetrahedra_gluing_data()
    for t, (neighbours, maps) in enumerate(gluings):
        for f, u in enumerate(neighbours):
            assert weights[u][maps[f][f]] == [-x for x in weights[t][f]]
    for t in range(M.num_tetrahedra()):
        for edge in itertools.combinations(range(4), 2):
            f = next(x for x in range(4) if x not in edge)
            start = state = (t, edge, f)
            seen, period = set(), [0, 0, 0]
            while state not in seen:
                seen.add(state)
                u, e, out = state
                period = [a + b for a, b in zip(period, weights[u][out])]
                p = gluings[u][1][out]
                nxt = gluings[u][0][out]
                new_edge = tuple(sorted(p[x] for x in e))
                new_out = next(x for x in range(4)
                               if x not in new_edge and x != p[out])
                state = (nxt, new_edge, new_out)
            assert state == start and period == [0, 0, 0]
    cusp_indices, curves = M._get_cusp_indices_and_peripheral_curve_data()
    periods = [[[0] * 3 for _ in range(2)] for _ in range(M.num_cusps())]
    for t in range(M.num_tetrahedra()):
        for v in range(4):
            c = cusp_indices[t][v]
            for curve in range(2):
                row = curves[4 * t + 2 * curve]
                for f in range(4):
                    for k in range(3):
                        periods[c][curve][k] += row[4 * v + f] * weights[t][f][k]
    # The full flag sum counts each paired cusp side twice.
    assert all(x % 2 == 0 for pair in periods for vec in pair for x in vec)
    periods = [[[x // 2 for x in vec] for vec in pair] for pair in periods]
    betas = []
    for mu, lo in periods:
        assert all(mu[i] * lo[j] == mu[j] * lo[i]
                   for i in range(3) for j in range(3))
        k = next(i for i in range(3) if mu[i] or lo[i])
        g = math.gcd(mu[k], lo[k])
        b = [lo[k] // g, -mu[k] // g]
        if next(x for x in b if x) < 0:
            b = [-x for x in b]
        betas.append(b)
    return periods, betas


def marked_matches(isomorphisms, betas):
    good = []
    for iso in isomorphisms:
        images = list(iso.cusp_images())
        maps = [[[int(m[i, j]) for j in range(2)] for i in range(2)]
                for m in iso.cusp_maps()]
        assert sorted(images) == list(range(len(betas)))
        assert all(abs(m[0][0] * m[1][1] - m[0][1] * m[1][0]) == 1
                   for m in maps)
        if all(m[0][0] * betas[images[c]][1] ==
               m[1][0] * betas[images[c]][0]
               for c, m in enumerate(maps)):
            good.append({"cusp_images": images, "cusp_matrices": maps})
    return good


def exact_marked_face_maps(source, target, weights):
    """Independently enumerate PL face maps and evaluate actual cusp chains.

    No isometry, shape, tilt, canonical-decomposition or cusp-map routine
    is used.  A tetrahedron image and its four-corner permutation determine
    the entire map by connected face propagation.  Source meridians must
    have zero image under the target's native graph cocycle.
    """
    a = source._get_tetrahedra_gluing_data()
    b = target._get_tetrahedra_gluing_data()
    if len(a) != len(b):
        return 0, []
    source_cusps, curves = source._get_cusp_indices_and_peripheral_curve_data()
    target_cusps, _ = target._get_cusp_indices_and_peripheral_curve_data()
    count, good = 0, []
    for initial in range(len(b)):
        for permutation in itertools.permutations(range(4)):
            images = {0: (initial, permutation)}
            todo, valid = [0], True
            while todo and valid:
                t = todo.pop()
                u, r = images[t]
                for f, next_t in enumerate(a[t][0]):
                    p = a[t][1][f]
                    next_u = b[u][0][r[f]]
                    q = b[u][1][r[f]]
                    next_r = [None] * 4
                    for v in range(4):
                        next_r[p[v]] = q[r[v]]
                    item = (next_u, tuple(next_r))
                    if next_t in images and images[next_t] != item:
                        valid = False
                        break
                    if next_t not in images:
                        images[next_t] = item
                        todo.append(next_t)
            if not valid or len(images) != len(a):
                continue
            if len({u for u, r in images.values()}) != len(b):
                continue
            count += 1
            cusp_map = {}
            periods = [[[0] * 3 for _ in range(2)]
                       for _ in range(source.num_cusps())]
            for t, (u, r) in images.items():
                for v in range(4):
                    c, dest = source_cusps[t][v], target_cusps[u][r[v]]
                    assert c not in cusp_map or cusp_map[c] == dest
                    cusp_map[c] = dest
                    for curve in range(2):
                        row = curves[4 * t + 2 * curve]
                        for f in range(4):
                            for k in range(3):
                                periods[c][curve][k] += row[4 * v + f] * weights[u][r[f]][k]
            assert sorted(cusp_map.values()) == list(range(target.num_cusps()))
            assert all(x % 2 == 0 for pair in periods for vec in pair for x in vec)
            periods = [[[x // 2 for x in vec] for vec in pair] for pair in periods]
            if all(mu == [0, 0, 0] and lo != [0, 0, 0] for mu, lo in periods):
                good.append({
                    "tetrahedron_images": [images[t][0] for t in range(len(a))],
                    "corner_maps": [list(images[t][1]) for t in range(len(a))],
                    "cusp_images": [cusp_map[c] for c in range(source.num_cusps())],
                    "transported_cusp_H1_images": periods,
                })
    return count, good


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--save")
    parser.add_argument("--candidate")
    parser.add_argument("--certificate")
    args = parser.parse_args()
    M, weights = target(True)
    periods, betas = native_betas(M, weights)
    result = {
        "tetrahedra": M.num_tetrahedra(),
        "cusps": M.num_cusps(),
        "homology": str(M.homology()),
        "solution_type": M.solution_type(),
        "numerical_volume": str(M.volume()),
        "exact_volume": "4 * v_oct",
        "triangulation_isosig": M.triangulation_isosig(),
        "native_cusp_H1_images": periods,
        "native_beta_slopes": betas,
    }
    if args.save:
        M.save(args.save)
        result["saved"] = args.save
    if args.candidate:
        C = snappy.Manifold(args.candidate)
        result["candidate"] = {
            "path": args.candidate,
            "triangulation_isosig": C.triangulation_isosig(),
            "cusps": C.num_cusps(),
            "homology": str(C.homology()),
            "solution_type": C.solution_type(),
            "numerical_volume": str(C.volume()),
        }
        try:
            assert C.num_cusps() == 6 and all(C.cusp_info("complete?"))
            # Numerical tilts only choose among checked PL moves here.
            # The kernel carries both peripheral normal chains by exact
            # integer updates.  No claim that this result is geometrically
            # canonical is used in the certificate below.
            C.canonize()
            result["candidate"]["after_PL_moves_isosig"] = C.triangulation_isosig()
            combinatorial = C.isomorphisms_to(M)
            exact_good = marked_matches(combinatorial, betas)
            result["candidate"]["comparison_tetrahedra"] = [C.num_tetrahedra(), M.num_tetrahedra()]
            result["candidate"]["combinatorial_isomorphisms"] = len(combinatorial)
            result["candidate"]["marked_combinatorial_isomorphisms"] = len(exact_good)
            result["candidate"]["marked_combinatorial_certificate"] = (
                exact_good[0] if exact_good else None)
            count, face_maps = exact_marked_face_maps(C, M, weights)
            assert count == len(combinatorial) and len(face_maps) == len(exact_good)
            assert face_maps and exact_good, "No complete meridian-preserving face map"
            result["candidate"]["independent_exact_face_map"] = face_maps[0]
            result["candidate"]["exact_source_face_table"] = C._get_tetrahedra_gluing_data()
            result["candidate"]["exact_source_cusp_chains"] = C._get_cusp_indices_and_peripheral_curve_data()
            result["exact_target_face_table"] = M._get_tetrahedra_gluing_data()
            result["exact_target_graph_cocycle"] = weights
        except Exception as e:
            result["candidate"]["comparison_error"] = str(e)
            if args.certificate:
                with open(args.certificate, "w") as stream:
                    json.dump(result, stream, indent=2)
                    stream.write("\n")
            raise RuntimeError("Candidate lacks a complete marked combinatorial certificate") from e
    if args.certificate:
        with open(args.certificate, "w") as stream:
            json.dump(result, stream, indent=2)
            stream.write("\n")
    if args.certificate:
        summary = {"certificate": args.certificate,
                   "tetrahedra": result["tetrahedra"],
                   "cusps": result["cusps"]}
        if args.candidate:
            summary.update({k: result["candidate"][k] for k in (
                "combinatorial_isomorphisms", "marked_combinatorial_isomorphisms")})
        print(json.dumps(summary, indent=2))
    else:
        print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
