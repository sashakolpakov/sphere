"""Native CFMP mirror with exactly one non-invariant sphere-filling slope.

The one-tetrahedron face maps are 0->1 by (01), 2->3 by (01)(23).
Build its two ideal octahedra literally, calibrate the reflection and
handle periods on exact peripheral chains, and fill the marked slopes.
Regina independently recognizes the partial solid torus and both spheres.
The two invariant remaining slopes are non-sphere homology controls.

Prerequisites: SnapPy 3.3.2 for ``build``; Regina 7.4 for ``recognize``.
They may use separate Python interpreters. Run the first command in a
SnapPy environment and the second in a Regina environment. Use the same
empty output directory in both commands. All generated data stays there.

  python -B worklogs/verify_one_cusp_mobius_filling.py build /tmp/cfmp-one-cusp
  python -B worklogs/verify_one_cusp_mobius_filling.py recognize /tmp/cfmp-one-cusp

Peripheral bases are chosen by SnapPy, then read and calibrated; no fixed
numerical slope in that basis is assumed. Volume is diagnostic only.
This tests the one-tetrahedron example, not the all-size cyclic-cover claim.
"""

import argparse
import json
from fractions import Fraction
from itertools import combinations
from math import gcd
from pathlib import Path

FACE_MAPS = ((1, 0, 2, 3),) * 2 + ((1, 0, 3, 2),) * 2
POLES = ((0, 1), (2, 3))
BELT = ((0, 2), (0, 3), (1, 3), (1, 2))
SLOTS = [POLES + (BELT[i], BELT[(i + 1) % 4]) for i in range(4)]


def parity(p):
    return sum(p[i] > p[j] for i, j in combinations(range(4), 2)) % 2


def block_table():
    """Eight tetrahedra, facet periods in (a,b), and the mirror map."""
    facets = {}
    for t in range(8):
        for f in range(4):
            face = tuple(sorted(SLOTS[t % 4][i] for i in range(4) if i != f))
            facets.setdefault((t // 4, face), []).append((t, f))
    data, weights = [], []
    for t in range(8):
        sheet, sector = divmod(t, 4)
        neighbours, maps, periods = [], [], []
        for f in range(4):
            face = tuple(sorted(SLOTS[sector][i] for i in range(4) if i != f))
            peers = facets[sheet, face]
            p, weight = tuple(range(4)), [0, 0]
            if len(peers) == 2:
                other, h = next(x for x in peers if x != (t, f))
            elif set(face[0]).intersection(*map(set, face[1:])):
                # Black star triangle: mirror to the other octahedron.
                [(other, h)] = facets[sheet ^ 1, face]
            else:
                original = ({0, 1, 2, 3} - set().union(*map(set, face))).pop()
                p = FACE_MAPS[original]
                destination = sheet ^ (1 - parity(p))
                image = tuple(sorted(tuple(sorted(p[x] for x in e)) for e in face))
                [(other, h)] = facets[destination, image]
                weight[original // 2] = 1 if original % 2 == 0 else -1
            permutation = [
                h
                if i == f
                else SLOTS[other % 4].index(
                    tuple(sorted(p[x] for x in SLOTS[sector][i]))
                )
                for i in range(4)
            ]
            neighbours.append(other)
            maps.append(permutation)
            periods.append(weight)
        data.append((neighbours, maps))
        weights.append(periods)

    # Orient explicitly, preventing a hidden coordinate change on import.
    orientation, pending = {0: 0}, [0]
    while pending:
        t = pending.pop()
        for f, other in enumerate(data[t][0]):
            wanted = orientation[t] ^ (1 - parity(data[t][1][f]))
            if other in orientation:
                assert orientation[other] == wanted
            else:
                orientation[other] = wanted
                pending.append(other)
    changes = [(1, 0, 2, 3) if orientation[t] else (0, 1, 2, 3) for t in range(8)]
    oriented, oriented_weights, reflection = [], [], []
    for t, (neighbours, maps) in enumerate(data):
        nn, pp, ww = [None] * 4, [None] * 4, [None] * 4
        for f, other in enumerate(neighbours):
            nn[changes[t][f]] = other
            pp[changes[t][f]] = [
                changes[other][maps[f][changes[t][i]]] for i in range(4)
            ]
            ww[changes[t][f]] = weights[t][f]
        oriented.append((nn, pp))
        oriented_weights.append(ww)
        reflection.append(
            (t ^ 4, tuple(changes[t ^ 4][changes[t][i]] for i in range(4)))
        )
    for t, (neighbours, maps) in enumerate(oriented):
        rt, rp = reflection[t]
        assert reflection[rt][0] == t
        assert all(reflection[rt][1][rp[i]] == i for i in range(4))
        for f, other in enumerate(neighbours):
            p = maps[f]
            assert oriented[other][0][p[f]] == t
            assert all(oriented[other][1][p[f]][p[i]] == i for i in range(4))
            assert oriented_weights[other][p[f]] == [-x for x in oriented_weights[t][f]]
            ro, rq = reflection[other]
            assert oriented[rt][0][rp[f]] == ro
            assert all(oriented[rt][1][rp[f]][rp[i]] == rq[p[i]] for i in range(4))
        for edge in combinations(range(4), 2):
            f = next(i for i in range(4) if i not in edge)
            start = state = (t, edge, f)
            seen, total = set(), [0, 0]
            while state not in seen:
                seen.add(state)
                u, e, out = state
                total = [a + b for a, b in zip(total, oriented_weights[u][out])]
                p = oriented[u][1][out]
                image = tuple(sorted(p[i] for i in e))
                new_out = (set(range(4)) - set(image) - {p[out]}).pop()
                state = (oriented[u][0][out], image, new_out)
            assert state == start and total == [0, 0]
    return oriented, oriented_weights, reflection, changes


def solve(columns, target):
    """Exact elimination, with all consistency conditions checked."""
    rows = [
        [Fraction(c[i]) for c in columns] + [Fraction(target[i])]
        for i in range(len(target))
    ]
    pivots = []
    for j in range(len(columns)):
        r = len(pivots)
        k = next((k for k in range(r, len(rows)) if rows[k][j]), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        a = rows[r][j]
        rows[r] = [x / a for x in rows[r]]
        for k in range(len(rows)):
            if k != r:
                a = rows[k][j]
                rows[k] = [x - a * y for x, y in zip(rows[k], rows[r])]
        pivots.append(j)
    assert all(any(row[:-1]) or not row[-1] for row in rows)
    out = [Fraction(0)] * len(columns)
    for k, j in enumerate(pivots):
        out[j] = rows[k][-1]
    return out


def calibrate(manifold, gluings, weights, reflection, changes):
    cusp_indices, curves = manifold._get_cusp_indices_and_peripheral_curve_data()
    results = []
    for cusp in range(manifold.num_cusps()):

        def peer(flag):
            t, v, f = flag
            p = gluings[t][1][f]
            return gluings[t][0][f], p[v], p[f]

        flags = [
            (t, v, f)
            for t in range(8)
            for v in range(4)
            if cusp_indices[t][v] == cusp
            for f in range(4)
            if f != v
        ]
        reps = sorted({min(flag, peer(flag)) for flag in flags})
        index = {x: i for i, x in enumerate(reps)}

        def directed(flag, index=index):
            rep = min(flag, peer(flag))
            return index[rep], 1 if flag == rep else -1

        basis = [
            [curves[4 * t + 2 * k][4 * v + f] for t, v, f in reps] for k in range(2)
        ]
        corners = {
            (t, v, w)
            for t in range(8)
            for v in range(4)
            if cusp_indices[t][v] == cusp
            for w in range(4)
            if w != v
        }
        boundaries = []
        while corners:
            t, v, w = min(corners)
            f = min(set(range(4)) - {v, w})
            start, z = (t, v, w, f), [0] * len(reps)
            for _ in range(1000):
                corners.discard((t, v, w))
                i, sign = directed((t, v, f))
                z[i] += sign
                p = gluings[t][1][f]
                t, v, w, old = gluings[t][0][f], p[v], p[w], p[f]
                f = (set(range(4)) - {v, w, old}).pop()
                if (t, v, w, f) == start:
                    break
            else:
                raise AssertionError("Cusp vertex boundary did not close")
            boundaries.append(z)
        images = []
        for k in range(2):
            push = [0] * len(reps)
            for t, v, f in reps:
                other, p = reflection[t]
                assert cusp_indices[other][p[v]] == cusp
                i, sign = directed((other, p[v], p[f]))
                push[i] += sign * curves[4 * t + 2 * k][4 * v + f]
            coefficients = solve(basis + boundaries, push)[:2]
            assert all(x.denominator == 1 for x in coefficients)
            images.append([int(x) for x in coefficients])
        a, b = images
        assert a[0] * b[1] - a[1] * b[0] == -1 and a[0] + b[1] == 0
        periods = [
            [
                sum(basis[k][i] * weights[t][f][j] for i, (t, v, f) in enumerate(reps))
                for j in range(2)
            ]
            for k in range(2)
        ]
        seams = sorted({SLOTS[t % 4][changes[t][v]] for t, v, _ in reps})
        results.append(
            {
                "cusp": cusp,
                "seams": seams,
                "reflection_basis_images": images,
                "handle_periods": periods,
            }
        )
    return results


def primitive(pair):
    g = gcd(*pair)
    assert g
    result = [x // g for x in pair]
    return result if next(x for x in result if x) > 0 else [-x for x in result]


def eigen_slope(images, eigenvalue):
    (a, b), (c, d) = images  # Rows are images, not matrix rows.
    candidate = (c, eigenvalue - a) if c or eigenvalue != a else (eigenvalue - d, b)
    v = primitive(candidate)
    assert [a * v[0] + c * v[1], b * v[0] + d * v[1]] == [eigenvalue * x for x in v]
    return v


def transverse_slope(meridian):
    a, b = meridian
    old_r, r, old_s, s, old_t, t = a, b, 1, 0, 0, 1
    while r:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    assert abs(old_r) == 1
    return primitive((-old_t, old_s))


def build(directory):
    import snappy

    data, weights, reflection, changes = block_table()
    manifold = snappy.Manifold("empty")
    manifold._from_tetrahedra_gluing_data(data)
    assert manifold._get_tetrahedra_gluing_data() == data
    manifold.init_hyperbolic_structure()
    assert manifold._get_tetrahedra_gluing_data() == data
    assert manifold.num_cusps() == 3 and manifold.is_orientable()
    markings = calibrate(manifold, data, weights, reflection, changes)
    by_seams = {tuple(map(tuple, row["seams"])): row for row in markings}
    residual = by_seams[((0, 1),)]
    annular = by_seams[((2, 3),)]
    mixed = next(row for row in markings if len(row["seams"]) == 4)
    surface = eigen_slope(annular["reflection_basis_images"], 1)
    restore = eigen_slope(mixed["reflection_basis_images"], -1)

    def period(row, slope):
        return [
            sum(slope[k] * row["handle_periods"][k][j] for k in range(2))
            for j in range(2)
        ]

    assert period(annular, surface) in ([1, 0], [-1, 0])
    assert period(mixed, restore) == [0, 0]
    meridian = eigen_slope(residual["reflection_basis_images"], -1)
    invariant_other = eigen_slope(residual["reflection_basis_images"], 1)
    assert period(residual, meridian) == [0, 0]
    assert abs(meridian[0] * invariant_other[1] - meridian[1] * invariant_other[0]) == 2
    sphere = transverse_slope(meridian)
    images = residual["reflection_basis_images"]
    reflected = primitive(
        [sum(sphere[k] * images[k][j] for k in range(2)) for j in range(2)]
    )
    assert sphere != reflected
    fillings = {
        "sphere": sphere,
        "sphere_reflected": reflected,
        "S2S1_control": meridian,
        "RP3_control": invariant_other,
    }
    directory.mkdir(parents=True, exist_ok=True)
    manifold.save(str(directory / "exterior.tri"))
    partial = manifold.copy()
    partial.dehn_fill(surface, annular["cusp"])
    partial.dehn_fill(restore, mixed["cusp"])
    partial.save(str(directory / "partial.tri"))
    for name, slope in fillings.items():
        filled = partial.copy()
        filled.dehn_fill(slope, residual["cusp"])
        filled.save(str(directory / (name + ".tri")))
    report = {
        "snappy_version": snappy.__version__,
        "tetrahedra": manifold.num_tetrahedra(),
        "exterior_isosig": manifold.triangulation_isosig(decorated=False),
        "volume_diagnostic": float(manifold.volume()),
        "markings": markings,
        "surface_filling": [annular["cusp"], surface],
        "restore_filling": [mixed["cusp"], restore],
        "residual_cusp": residual["cusp"],
        "residual_slopes": fillings,
    }
    (directory / "calibration.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


def recognize(directory):
    try:
        from regina import engine as regina
    except ImportError:
        import regina

    calibration = json.loads((directory / "calibration.json").read_text())
    results = {"regina_version": regina.versionString()}
    for name in calibration["residual_slopes"]:
        source = regina.SnapPeaTriangulation(str(directory / (name + ".tri")))
        assert not source.isNull() and source.countFilledCusps() == 3
        triangulation = source.filledAll()
        initial = triangulation.size()
        triangulation.simplify()
        assert (
            triangulation.isValid()
            and triangulation.isClosed()
            and triangulation.isOrientable()
        )
        sphere = triangulation.isSphere()
        assert sphere == name.startswith("sphere")
        homology = triangulation.homology()
        if name == "S2S1_control":
            assert homology.rank() == 1 and homology.countInvariantFactors() == 0
        if name == "RP3_control":
            assert homology.rank() == 0 and homology.countInvariantFactors() == 1
            assert homology.invariantFactor(0) == 2
        results[name] = {
            "initial_tets": initial,
            "simplified_tets": triangulation.size(),
            "homology": str(homology),
            "isoSig": triangulation.isoSig(),
            "isSphere": sphere,
        }
    source = regina.SnapPeaTriangulation(str(directory / "partial.tri"))
    partial = source.filledPartial()
    assert partial.countCusps() == 1
    triangulation = regina.Triangulation3(partial)
    triangulation.idealToFinite()
    triangulation.simplify()
    assert triangulation.isValid() and triangulation.isOrientable()
    assert triangulation.countBoundaryComponents() == 1 and triangulation.isSolidTorus()
    results["partial"] = {
        "compact_tets": triangulation.size(),
        "isoSig": triangulation.isoSig(),
        "isSolidTorus": True,
    }
    (directory / "recognition.json").write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("build", "recognize"))
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    (build if args.stage == "build" else recognize)(args.directory)


if __name__ == "__main__":
    main()
