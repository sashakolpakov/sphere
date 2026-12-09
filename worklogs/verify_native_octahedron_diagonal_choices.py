#!/usr/bin/env python3
"""Direct PL comparison of all81 four-octahedron diagonal subdivisions.
No geometric or canonical-retriangulation routine is called.
"""

import argparse
import itertools
import json
from pathlib import Path
import snappy
from verify_native_two_chamber_shadow_target import native_betas, marked_matches

DIAGONALS = [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]


def target(choices):
    slots = []
    for choice in choices:
        p, q = DIAGONALS[choice]
        a, b = p
        c, d = q
        belt = [tuple(sorted(x)) for x in [(a, c), (a, d), (b, d), (b, c)]]
        slots.extend([(p, q, belt[i], belt[(i + 1) % 4]) for i in range(4)])
    faces = {}
    for tet in range(16):
        for f in range(4):
            key = (tet // 4, tuple(sorted(slots[tet][j] for j in range(4) if j != f)))
            faces.setdefault(key, []).append((tet, f))
    data = []
    weights = []
    for tet in range(16):
        chamber = tet // 4
        t, d = divmod(chamber, 2)
        nn = []
        pp = []
        ww = []
        for f in range(4):
            face = tuple(sorted(slots[tet][j] for j in range(4) if j != f))
            wt = [0, 0, 0]
            peers = faces[chamber, face]
            if len(peers) == 2:
                other, h = next((u, v) for u, v in peers if (u, v) != (tet, f))
            else:
                common = set(face[0]).intersection(*map(set, face[1:]))
                if common:
                    nextch = t * 2 + (d ^ 1)
                else:
                    nextch = (t ^ 1) * 2 + d
                    oldface = ({0, 1, 2, 3} - set().union(*map(set, face))).pop()
                    if oldface:
                        wt[oldface - 1] = 1 if t == 0 else -1
                [(other, h)] = faces[nextch, face]
            permutation = [
                h if j == f else slots[other].index(slots[tet][j]) for j in range(4)
            ]
            nn.append(other)
            pp.append(permutation)
            ww.append(wt)
        data.append((nn, pp))
        weights.append(ww)

    def parity(p):
        return sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2

    orientation = {0: 0}
    todo = [0]
    while todo:
        tet = todo.pop()
        for f, other in enumerate(data[tet][0]):
            bit = orientation[tet] ^ (1 - parity(data[tet][1][f]))
            if other in orientation:
                assert orientation[other] == bit
            else:
                orientation[other] = bit
                todo.append(other)
    changes = [[1, 0, 2, 3] if orientation[t] else [0, 1, 2, 3] for t in range(16)]
    oriented = []
    ow = []
    for t, (nn, pp) in enumerate(data):
        r = changes[t]
        newn = [None] * 4
        newp = [None] * 4
        neww = [None] * 4
        for f, u in enumerate(nn):
            newn[r[f]] = u
            newp[r[f]] = [changes[u][pp[f][r[i]]] for i in range(4)]
            neww[r[f]] = weights[t][f]
        oriented.append((newn, newp))
        ow.append(neww)
    T = snappy.Triangulation("empty")
    T._from_tetrahedra_gluing_data(oriented)
    assert T._get_tetrahedra_gluing_data() == oriented
    return T, ow


def face_isomorphisms(source, destination):
    """Enumerate exact tetrahedron and vertex maps from a root image."""
    left = source._get_tetrahedra_gluing_data()
    right = destination._get_tetrahedra_gluing_data()
    for root_tet in range(16):
        for root_vertices in itertools.permutations(range(4)):
            images = {0: root_tet}
            vertices = {0: root_vertices}
            pending = [0]
            valid = True
            while pending and valid:
                tet = pending.pop()
                other = images[tet]
                p = vertices[tet]
                for face in range(4):
                    next_tet = left[tet][0][face]
                    next_other = right[other][0][p[face]]
                    a = left[tet][1][face]
                    b = right[other][1][p[face]]
                    next_p = [None] * 4
                    for i in range(4):
                        next_p[a[i]] = b[p[i]]
                    next_p = tuple(next_p)
                    if next_tet in images:
                        if (
                            images[next_tet] != next_other
                            or vertices[next_tet] != next_p
                        ):
                            valid = False
                            break
                    else:
                        images[next_tet] = next_other
                        vertices[next_tet] = next_p
                        pending.append(next_tet)
            if valid:
                assert len(images) == 16 and len(set(images.values())) == 16
                yield (
                    [images[i] for i in range(16)],
                    [list(vertices[i]) for i in range(16)],
                )


def marked_face_map(source, destination, facet_weights, tet_images, vertex_images):
    """Evaluate the transported source curves on the native graph cocycle."""
    source_cusps, curves = source._get_cusp_indices_and_peripheral_curve_data()
    target_cusps, _ = destination._get_cusp_indices_and_peripheral_curve_data()
    cusp_images = {}
    periods = [[[0] * 3 for _ in range(2)] for _ in range(6)]
    for tet in range(16):
        other = tet_images[tet]
        p = vertex_images[tet]
        for vertex in range(4):
            cusp = source_cusps[tet][vertex]
            image = target_cusps[other][p[vertex]]
            assert cusp_images.setdefault(cusp, image) == image
            for curve in range(2):
                for face in range(4):
                    flow = curves[4 * tet + 2 * curve][4 * vertex + face]
                    for k in range(3):
                        periods[cusp][curve][k] += (
                            flow * facet_weights[other][p[face]][k]
                        )
    assert len(set(cusp_images.values())) == 6
    assert all(x % 2 == 0 for pair in periods for vec in pair for x in vec)
    periods = [[[x // 2 for x in vec] for vec in pair] for pair in periods]
    if all(pair[0] == [0, 0, 0] and any(pair[1]) for pair in periods):
        return {
            "tetrahedron_images": tet_images,
            "vertex_images": vertex_images,
            "cusp_images": [cusp_images[i] for i in range(6)],
            "source_curve_native_periods": periods,
        }
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    source = snappy.Triangulation(str(args.candidate))
    source_signature = source.triangulation_isosig(decorated=False)
    report = {
        "source_path": str(args.candidate),
        "source_plain_isosig": source_signature,
        "source_face_table": source._get_tetrahedra_gluing_data(),
        "subdivisions_checked": 81,
        "matches": [],
    }
    for choices in itertools.product(range(3), repeat=4):
        destination, weights = target(choices)
        if destination.triangulation_isosig(decorated=False) != source_signature:
            continue
        periods, betas = native_betas(destination, weights)
        native_maps = list(face_isomorphisms(source, destination))
        good = []
        for tet_images, vertex_images in native_maps:
            cert = marked_face_map(
                source, destination, weights, tet_images, vertex_images
            )
            if cert is not None:
                good.append(cert)
        library_maps = source.isomorphisms_to(destination)
        library_good = marked_matches(library_maps, betas)
        assert len(native_maps) == len(library_maps)
        assert len(good) == len(library_good)
        match = {
            "diagonal_choices": list(choices),
            "face_isomorphisms": len(native_maps),
            "meridian_preserving_maps": len(good),
            "native_beta_slopes": betas,
            "native_cusp_periods": periods,
            "native_face_table": destination._get_tetrahedra_gluing_data(),
            "native_face_weights": weights,
            "exact_witness": good[0] if good else None,
            "snappy_peripheral_witness": library_good[0] if library_good else None,
        }
        report["matches"].append(match)
        destination.save(
            str(args.output_dir / ("target-" + "".join(map(str, choices)) + ".tri"))
        )
        print(
            "MATCH", choices, "all", len(native_maps), "marked", len(good), flush=True
        )
    report["marked_transfer_verified"] = any(
        m["exact_witness"] for m in report["matches"]
    )
    (args.output_dir / "direct-octahedral-certificate.json").write_text(
        json.dumps(report, indent=2) + "\n"
    )
    print(
        "Checked81 subdivisions; matches:",
        len(report["matches"]),
        "marked transfer:",
        report["marked_transfer_verified"],
    )


if __name__ == "__main__":
    main()
