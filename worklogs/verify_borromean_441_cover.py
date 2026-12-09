#!/usr/bin/env python3
"""Exact Borromean (4,4,1) cover and peripheral normal-chain marking.
Requires SnapPy 3.3.2. Use --output-dir to isolate concurrent runs.
The final numerical volume is diagnostic; all marking checks are exact.
"""

from fractions import Fraction
import argparse
import json
from pathlib import Path
import snappy

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output-dir", type=Path, default=Path("/tmp"))
args = parser.parse_args()
args.output_dir.mkdir(parents=True, exist_ok=True)
artifacts = {
    name: args.output_dir / filename
    for name, filename in {
        "cover": "borromean-441.tri",
        "partial": "borromean-rectangle-partial.tri",
        "result": "borromean-rectangle-six-cusp.tri",
        "marking": "borromean-441-marking.json",
    }.items()
}

base = snappy.Manifold("L6a4")
base_gluings = base._get_tetrahedra_gluing_data()
base_cusp_indices, base_curve_data = base._get_cusp_indices_and_peripheral_curve_data()


def paired_cusp_side(flag):
    t, v, f = flag
    n, p = base_gluings[t][0][f], base_gluings[t][1][f]
    return n, p[v], p[f]


def cusp_dual_chain_model(c):
    flags = [
        (t, v, f)
        for t in range(8)
        for v in range(4)
        if base_cusp_indices[t][v] == c
        for f in range(4)
        if f != v
    ]
    reps = sorted({min(flag, paired_cusp_side(flag)) for flag in flags})
    idx = {flag: i for i, flag in enumerate(reps)}

    def directed(t, v, f):
        flag = (t, v, f)
        rep = min(flag, paired_cusp_side(flag))
        return idx[rep], 1 if flag == rep else -1

    def chain(data):
        return [data[t][4 * v + f] for t, v, f in reps]

    corners = {
        (t, v, w)
        for t in range(8)
        for v in range(4)
        if base_cusp_indices[t][v] == c
        for w in range(4)
        if w != v
    }
    bounds = []
    while corners:
        t, v, w = min(corners)
        f = min(set(range(4)) - {v, w})
        start = t, v, w, f
        z = [0] * len(reps)
        for _ in range(500):
            corners.discard((t, v, w))
            i, sign = directed(t, v, f)
            z[i] += sign
            n, p = base_gluings[t][0][f], base_gluings[t][1][f]
            t, v, w, old = n, p[v], p[w], p[f]
            f = (set(range(4)) - {v, w, old}).pop()
            if (t, v, w, f) == start:
                break
        else:
            raise RuntimeError("boundary loop")
        bounds.append(z)
    return chain, bounds


def solve_exact_linear_system(columns, target):
    rows = [
        [Fraction(c[i]) for c in columns] + [Fraction(target[i])]
        for i in range(len(target))
    ]
    r = 0
    piv = []
    for j in range(len(columns)):
        k = next((i for i in range(r, len(rows)) if rows[i][j]), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        q = rows[r][j]
        rows[r] = [x / q for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][j]:
                q = rows[i][j]
                rows[i] = [x - q * y for x, y in zip(rows[i], rows[r])]
        piv.append(j)
        r += 1
    assert all(any(row[:-1]) or not row[-1] for row in rows)
    out = [Fraction(0)] * len(columns)
    for i, j in enumerate(piv):
        out[j] = rows[i][-1]
    return out


for c in range(3):
    ch, b = cusp_dual_chain_model(c)
    a = [ch([base_curve_data[4 * t + 2 * k] for t in range(8)]) for k in range(2)]
    print(
        c,
        len(a[0]),
        len(b),
        solve_exact_linear_system(a + b, a[0])[:2],
        solve_exact_linear_system(a + b, a[1])[:2],
    )
group = base.fundamental_group()
assert group.generators() == ["a", "b", "c"]
assert group.peripheral_curves() == [("A", "BCbc"), ("b", "cACa"), ("c", "baBA")]


def sheet_translation(da, db):
    return [4 * ((i // 4 + da) % 4) + (i % 4 + db) % 4 for i in range(16)]


cover = base.cover(
    [sheet_translation(-1, 0), sheet_translation(0, 1), sheet_translation(0, 0)]
)
assert cover.num_tetrahedra() == 128 and cover.num_cusps() == 24
cover.save(str(artifacts["cover"]))
cover_cusp_indices, cover_curve_data = (
    cover._get_cusp_indices_and_peripheral_curve_data()
)
peripheral_maps = []
for c in range(24):
    bc = next(
        base_cusp_indices[t // 16][v]
        for t in range(128)
        for v in range(4)
        if cover_cusp_indices[t][v] == c
    )
    ch, b = cusp_dual_chain_model(bc)
    a = [ch([base_curve_data[4 * t + 2 * k] for t in range(8)]) for k in range(2)]
    out = []
    for k in range(2):
        push = [[0] * 16 for _ in range(8)]
        for t in range(128):
            for v in range(4):
                if cover_cusp_indices[t][v] == c:
                    for f in range(4):
                        push[t // 16][4 * v + f] += cover_curve_data[4 * t + 2 * k][
                            4 * v + f
                        ]
        out.append(solve_exact_linear_system(a + b, ch(push))[:2])
    assert out == ([[0, 1], [-4, 0]] if c < 8 else [[-1, 0], [0, -1]])
    peripheral_maps.append(
        {
            "cusp": c,
            "base_cusp": bc,
            "basis_rows": [[int(x) for x in row] for row in out],
        }
    )
    print(c, out)

# Check the literal projection and its two deck translations.
cover_gluings = cover._get_tetrahedra_gluing_data()
for t in range(128):
    for f in range(4):
        assert cover_gluings[t][0][f] // 16 == base_gluings[t // 16][0][f]
        assert cover_gluings[t][1][f] == base_gluings[t // 16][1][f]
for deck in [sheet_translation(1, 0), sheet_translation(0, 1)]:
    lift = lambda t: 16 * (t // 16) + deck[t % 16]
    for t in range(128):
        for f in range(4):
            assert cover_gluings[lift(t)][0][f] == lift(cover_gluings[t][0][f])
            assert cover_gluings[lift(t)][1][f] == cover_gluings[t][1][f]
for a in range(4):
    for b in range(4):
        s = 4 * a + b
        assert cover_cusp_indices[s][3] == 8 + s
        assert cover_cusp_indices[16 + s][0] == b
        assert cover_cusp_indices[s][2] == 4 + a

# Read the actual normal peripheral paths in the face-generator chart.
base._choose_generators(False, False)
info = base._choose_generators_info()


def inverse_word(w):
    return w.swapcase()[::-1]


def freely_reduce_word(w):
    stack = []
    for x in w:
        if stack and stack[-1] == x.swapcase():
            stack.pop()
        else:
            stack.append(x)
    return "".join(stack)


paths = {}
for name, k, t, v, expected in [
    ("x", 0, 1, 0, "A"),
    ("y", 0, 0, 2, "b"),
    ("third_longitude", 1, 0, 3, "baBA"),
]:
    start = t, v
    word = ""
    path = []
    for _ in range(1000):
        outs = [f for f in range(4) if base_curve_data[4 * t + 2 * k][4 * v + f] < 0]
        assert len(outs) == 1
        f = outs[0]
        g = info[t]["generators"][f]
        path.append([t, v, f, g])
        if g:
            z = group.original_generators()[abs(g) - 1]
            word += z if g > 0 else inverse_word(z)
        p = info[t]["gluings"][f]
        t, v = info[t]["neighbors"][f], p[v]
        if (t, v) == start:
            break
    else:
        raise AssertionError("normal path failed to close")
    assert freely_reduce_word(word) == expected
    paths[name] = {"word": expected, "path": path}

# x=A, y=b. The third longitude y x^-1 y^-1 x at sheet(a,b)
# surrounds the raw rectangle(a-1,b). Name e_ab to be the raw edge
# at sheet(a-1,b): then r_ab is cusp8+4a+b, X_b is cusp b, and
# Y_a is cusp4+((a-1) mod4). This is one global translation.
helpers = {(0, 1), (1, 0), (1, 1), (1, 2), (2, 1), (0, 3)}
meridians = {(0, 2), (1, 3), (3, 1), (3, 3)}
retained = [(0, 0), (2, 0), (2, 2), (2, 3), (3, 0), (3, 2)]
assert [
    (a, b) for a in range(4) for b in range(4) if (a, b) not in helpers | meridians
] == retained
partial = cover.copy()
for c in range(8):
    partial.dehn_fill((0, 1), c)
for a, b in helpers:
    partial.dehn_fill((0, 1), 8 + 4 * a + b)
for a, b in meridians:
    partial.dehn_fill((1, 0), 8 + 4 * a + b)
partial.save(str(artifacts["partial"]))
retained_cusp_indices = [8 + 4 * a + b for a, b in retained]
filled_cusp_indices = [c for c in range(24) if c not in retained_cusp_indices]

# Test cusp order and the stored peripheral-coordinate convention through
# the same exact filling operation with six distinct nonzero slope tags.
# Only the eighteen specified cusps are permanently filled in this probe.
# Kernel filling.c calls subdivide (copies marked curves), close_cusps
# (renumbers surviving cusps in list order), and remove_finite_vertices
# (explicitly preserves known peripheral curves; see finite_vertices.c).
tagged = snappy.Triangulation(partial)
retained_tags = [(2, 3), (3, 5), (5, 7), (7, 11), (11, 13), (13, 17)]
for cusp, slope in zip(retained_cusp_indices, retained_tags):
    tagged.dehn_fill(slope, cusp)
tagged_result = tagged.filled_triangulation(filled_cusp_indices)
assert tagged_result.num_cusps() == 6
assert [
    tuple(map(int, slope)) for slope in tagged_result.cusp_info("filling")
] == retained_tags

# This operation retains the current meridian/longitude homology classes;
# do not call set_peripheral_curves('shortest') before the target comparison.
result = snappy.Manifold(partial.filled_triangulation(filled_cusp_indices))
assert result.num_cusps() == 6
result.save(str(artifacts["result"]))
report = {
    "snappy_version": snappy.__version__,
    "normal_paths": paths,
    "peripheral_pushforwards": peripheral_maps,
    "X_cusps": {str(b): b for b in range(4)},
    "Y_cusps": {str(a): 4 + (a - 1) % 4 for a in range(4)},
    "rectangle_cusps": {f"{a}{b}": 8 + 4 * a + b for a in range(4) for b in range(4)},
    "retained_rectangles": retained,
    "retained_old_cusps": retained_cusp_indices,
    "retained_slope_tag_check": retained_tags,
    "retained_meridian_slopes": [[1, 0]] * 6,
    "result_tetrahedra": result.num_tetrahedra(),
    "result_homology": str(result.homology()),
    "numerical_volume": str(result.volume()),
    "numerical_solution_type": result.solution_type(),
    "result_decorated_isosig": result.triangulation_isosig(),
}
artifacts["marking"].write_text(json.dumps(report, indent=2) + "\n")
print("All exact cover, deck, normal-path and peripheral-homology assertions passed.")
print(
    {
        k: v
        for k, v in report.items()
        if k.startswith("result_") or k.startswith("numerical_")
    }
)
