"""Exact four-sheet C2 half and four native sphere fillings.

The action is A=(0 1 2 3), B=(0 2), with fixed B sheets 1 and 3.
Longitudinally fill a, the even b cusp, and mixed cusps W_0,W_1,W_2;
restore W_3. Leave the two fixed b cusps for their two common-neighbour
slopes. The half presentation is checked by literal substitutions.

Only this fixture is tested. Exact peripheral-chain calibration and
Regina's sphere recognition are separate from SnapPy's numerical
hyperbolic initialization, whose volume is diagnostic only.

Standard-library check:
  python -B worklogs/verify_finite_one_sided_shadow_filling.py half

Native stages, possibly using different Python interpreters:
  python -B worklogs/verify_finite_one_sided_shadow_filling.py build DIR
  python -B worklogs/verify_finite_one_sided_shadow_filling.py recognize DIR

Use SnapPy for build and Regina for recognize. Artifacts stay in DIR.
"""

import argparse
import json
from itertools import product
from pathlib import Path

from verify_one_cusp_mobius_filling import (
    SLOTS,
    block_table,
    eigen_slope,
    primitive,
    solve,
)

A = (1, 2, 3, 0)
B = (2, 1, 0, 3)


def inverse(p):
    return tuple(p.index(i) for i in range(len(p)))


def reduced(word):
    out = []
    for x in word:
        if out and out[-1] == -x:
            out.pop()
        else:
            out.append(x)
    return out


def substitute(word, images):
    out = []
    for x in word:
        image = images[abs(x)]
        out.extend(image if x > 0 else [-y for y in reversed(image)])
    return reduced(out)


def half_check():
    """Native seam words after contracting A edges 0,1,2."""
    bi = inverse(B)
    w = tuple(B[A[bi[A[i]]]] for i in range(4))
    assert w == tuple(range(4))
    # Generators 1=a_3 and 2,3,4,5=b_0,b_1,b_2,b_3.
    aw = [[], [], [], [1]]
    bw = [[i + 2] for i in range(4)]
    mixed = []
    for i in range(4):
        j = bi[A[i]]
        mixed.append(aw[i] + [-x for x in bw[j]] + aw[j] + bw[A[j]])
    assert mixed == [[-3, 4], [-2, 3], [-5, 1, 2], [1, -4, 5]]
    relations = [[1], [2, 4], *mixed[:3]]
    # The four single-occurrence eliminations leave one generator of order 2.
    assert relations[0] == [1]
    assert mixed[0] == [-3, 4]  # b_2=b_1
    assert mixed[1] == [-2, 3]  # b_1=b_0
    assert mixed[2] == [-5, 1, 2]  # b_3=a_3 b_0
    images = {1: [], 2: [1], 3: [1], 4: [1], 5: [1]}
    assert [substitute(r, images) for r in relations] == [[], [1, 1], [], [], []]
    assert substitute(mixed[3], images) == []
    assert substitute(bw[1], images) == substitute(bw[3], images) == [1]
    # Five independent generator eliminations/relations, not just H1.
    assert len(relations) == 5
    return {
        "A": A,
        "B": B,
        "W": w,
        "generators": ["a_3", "b_0", "b_1", "b_2", "b_3"],
        "selected_relators": relations,
        "restored_mixed_relator": mixed[3],
        "final_presentation": "<b_0 | b_0^2>",
        "fixed_b_images": [[1], [1]],
        "half_Euler_characteristic": 1 - 5 + len(relations),
        "scope": "Exact presentation; boundary topology uses the finite-half theorem.",
    }


def lifted_table():
    base, weights, reflection, changes = block_table()
    actions = (A, B)
    inverses = tuple(inverse(p) for p in actions)
    data, ww, rr, cc = [], [], [], []
    for sheet in range(4):
        for t in range(8):
            neighbours = []
            for f, other in enumerate(base[t][0]):
                period = weights[t][f]
                assert sum(abs(x) for x in period) <= 1
                target = sheet
                for j, x in enumerate(period):
                    if x:
                        target = (actions if x > 0 else inverses)[j][sheet]
                neighbours.append(8 * target + other)
            data.append((neighbours, base[t][1]))
            ww.append(weights[t])
            rt, rp = reflection[t]
            rr.append((8 * sheet + rt, rp))
            cc.append(changes[t])
    for t, (neighbours, maps) in enumerate(data):
        rt, rp = rr[t]
        for f, other in enumerate(neighbours):
            p = maps[f]
            assert data[other][0][p[f]] == t
            assert all(data[other][1][p[f]][p[i]] == i for i in range(4))
            ro, rq = rr[other]
            assert data[rt][0][rp[f]] == ro
            assert all(data[rt][1][rp[f]][rp[i]] == rq[p[i]] for i in range(4))
    return data, ww, rr, cc


def calibrate_cover(manifold, gluings, weights, reflection, changes):
    """General-size version of the one-cusp checker's exact chain audit."""
    cusp_indices, curves = manifold._get_cusp_indices_and_peripheral_curve_data()
    results = []
    for cusp in range(manifold.num_cusps()):

        def peer(flag):
            t, v, f = flag
            p = gluings[t][1][f]
            return gluings[t][0][f], p[v], p[f]

        flags = [
            (t, v, f)
            for t in range(len(gluings))
            for v in range(4)
            if cusp_indices[t][v] == cusp
            for f in range(4)
            if f != v
        ]
        reps = sorted({min(flag, peer(flag)) for flag in flags})
        index = {flag: i for i, flag in enumerate(reps)}

        def directed(flag, index=index):
            rep = min(flag, peer(flag))
            return index[rep], 1 if flag == rep else -1

        basis = [
            [curves[4 * t + 2 * k][4 * v + f] for t, v, f in reps] for k in range(2)
        ]
        corners = {
            (t, v, w)
            for t in range(len(gluings))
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
            for _ in range(12 * len(gluings)):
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
        (a, b), (c, d) = images
        assert a * d - b * c == -1 and a + d == 0
        sources = sorted({(t // 8, SLOTS[t % 4][changes[t][v]]) for t, v, _ in flags})
        periods = [
            [
                sum(basis[k][i] * weights[t][f][j] for i, (t, v, f) in enumerate(reps))
                for j in range(2)
            ]
            for k in range(2)
        ]
        results.append(
            {
                "cusp": cusp,
                "seam_sources": sources,
                "reflection_basis_images": images,
                "handle_periods": periods,
            }
        )
    return results


def determinant(a, b):
    return a[0] * b[1] - a[1] * b[0]


def build(directory):
    import snappy

    half = half_check()
    data, weights, reflection, changes = lifted_table()
    manifold = snappy.Manifold("empty")
    manifold._from_tetrahedra_gluing_data(data)
    assert manifold._get_tetrahedra_gluing_data() == data
    manifold.init_hyperbolic_structure()
    assert manifold._get_tetrahedra_gluing_data() == data
    assert manifold.num_tetrahedra() == 32
    assert manifold.num_cusps() == 8 and manifold.is_orientable()
    markings = calibrate_cover(manifold, data, weights, reflection, changes)
    by_label = {}
    for row in markings:
        sources = row["seam_sources"]
        edges = {edge for _, edge in sources}
        if edges == {(2, 3)}:
            label = "a"
        elif edges == {(0, 1)}:
            sheets = sorted({s for s, _ in sources})
            label = "b_" + "_".join(map(str, sheets))
        else:
            assert edges == {(1, 2), (0, 2), (1, 3), (0, 3)}
            starts = {s for s, edge in sources if edge == (1, 2)}
            assert len(starts) == 1
            label = "w_" + str(starts.pop())
        assert label not in by_label
        row["label"] = label
        row["longitudinal"] = eigen_slope(row["reflection_basis_images"], 1)
        row["transverse"] = eigen_slope(row["reflection_basis_images"], -1)
        by_label[label] = row
        transverse = row["transverse"]
        assert [
            sum(transverse[k] * row["handle_periods"][k][j] for k in range(2))
            for j in range(2)
        ] == [0, 0]
    assert set(by_label) == {"a", "b_0_2", "b_1", "b_3", "w_0", "w_1", "w_2", "w_3"}
    partial = manifold.copy()
    longitudinal = {"a", "b_0_2", "w_0", "w_1", "w_2"}
    for label in longitudinal | {"w_3"}:
        row = by_label[label]
        assert abs(determinant(row["longitudinal"], row["transverse"])) == 1
        kind = "longitudinal" if label in longitudinal else "transverse"
        partial.dehn_fill(row[kind], row["cusp"])
    neighbours = {}
    for label in ("b_1", "b_3"):
        row = by_label[label]
        f, h = row["transverse"], row["longitudinal"]
        assert abs(determinant(f, h)) == 2
        pair = []
        for sign in (1, -1):
            numerator = [f[j] + sign * h[j] for j in range(2)]
            assert all(x % 2 == 0 for x in numerator)
            slope = primitive([x // 2 for x in numerator])
            assert abs(determinant(slope, f)) == abs(determinant(slope, h)) == 1
            pair.append(slope)
        assert pair[0] != pair[1]
        neighbours[label] = pair
    directory.mkdir(parents=True, exist_ok=True)
    manifold.save(str(directory / "exterior.tri"))
    partial.save(str(directory / "partial.tri"))
    cases = {}
    for choices in product(range(2), repeat=2):
        name = "sphere_" + "".join(map(str, choices))
        filled = partial.copy()
        slopes = []
        for label, choice in zip(("b_1", "b_3"), choices):
            cusp = by_label[label]["cusp"]
            slope = neighbours[label][choice]
            filled.dehn_fill(slope, cusp)
            slopes.append([cusp, slope])
        filled.save(str(directory / (name + ".tri")))
        cases[name] = slopes
    report = {
        "half": half,
        "snappy_version": snappy.__version__,
        "tetrahedra": manifold.num_tetrahedra(),
        "cusps": manifold.num_cusps(),
        "exterior_isosig": manifold.triangulation_isosig(decorated=False),
        "volume_diagnostic_only": float(manifold.volume()),
        "markings": markings,
        "longitudinal_cusps": sorted(longitudinal),
        "restored_cusp": "w_3",
        "cases": cases,
    }
    (directory / "calibration.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps(report, indent=2))


def recognize(directory):
    try:
        from regina import engine as regina
    except ImportError:
        import regina

    calibration = json.loads((directory / "calibration.json").read_text())
    results = {"regina_version": regina.versionString(), "cases": {}}
    for name in calibration["cases"]:
        source = regina.SnapPeaTriangulation(str(directory / (name + ".tri")))
        assert not source.isNull() and source.countFilledCusps() == 8
        triangulation = source.filledAll()
        initial = triangulation.size()
        triangulation.simplify()
        assert triangulation.isValid() and triangulation.isClosed()
        assert triangulation.isOrientable()
        assert triangulation.homology().isTrivial()
        assert triangulation.isSphere()
        results["cases"][name] = {
            "initial_tetrahedra": initial,
            "simplified_tetrahedra": triangulation.size(),
            "homology": str(triangulation.homology()),
            "isoSig": triangulation.isoSig(),
            "Regina_isSphere": True,
        }
    assert len(results["cases"]) == 4
    (directory / "recognition.json").write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("half", "build", "recognize"))
    parser.add_argument("directory", type=Path, nargs="?")
    args = parser.parse_args()
    if args.stage == "half":
        print(json.dumps(half_check(), indent=2))
    else:
        if args.directory is None:
            parser.error("build and recognize require an artifact directory")
        (build if args.stage == "build" else recognize)(args.directory)


if __name__ == "__main__":
    main()
