# Exact Borromean (4,4,1) cover and rectangle slope transfer

[verify_borromean_441_cover.py](verify_borromean_441_cover.py) constructs the degree-16 cover of SnapPy's Borromean complement `L6a4` and ran successfully with SnapPy 3.3.2. Covering, deck, normal-path and peripheral-chain assertions are exact. The final volume is a numerical diagnostic; the separate native target verifier provides the combinatorial comparison.

The base generators are `a,b,c`, with marked peripheral pairs `(A,BCbc)`, `(b,cACa)`, `(c,baBA)`, where capitals mean inverses. Put x=A,y=b. On sheets (u,v) in (Z/4)^2, a translates by (-1,0), b by (0,1), and c acts trivially. The cover has 128 tetrahedra and 24 cusps. The script checks that tetrahedron t maps to t//16 with unchanged affine face maps and that both sheet translations are literal deck transformations.

The peripheral bases are computed by pushing integral normal curves down to each base cusp, then solving in its actual dual cellular chain complex modulo the boundaries around its triangulation vertices, using exact rational arithmetic:

| Cover cusps | Base cusp | Cover meridian image | Cover longitude image |
|---|---:|---:|---:|
| 0..3 | 0 | (0,1) | (-4,0) |
| 4..7 | 1 | (0,1) | (-4,0) |
| 8..23 | 2 | (-1,0) | (0,-1) |

Thus the first eight lifted meridians have slope (0,1); the third meridians and zero longitudes have slopes (1,0) and (0,1), up to reversal. No framing correction is omitted.

Actual normal paths at base corners (tet1,vertex0), (tet0,vertex2) and (tet0,vertex3) read A, b and baBA respectively. The last word is y x^-1 y^-1 x: from sheet (u,v) its rectangle has raw lower-left coordinate (u-1,v). Naming e_ab as the raw based edge at sheet (a-1,b), a single global translation, gives

```
X_b = cusp b
Y_a = cusp 4+((a-1) mod4)
r_ab = cusp 8+4a+b.
```

Fill the first eight cusps along their lifted meridians, the zero longitudes r01,r10,r11,r12,r21,r03, and meridians r02,r13,r31,r33. The remaining old cusp indices are [8,16,18,19,20,22], in order [r00,r20,r22,r23,r30,r32]. The result has six cusps, 16 tetrahedra, H1=Z^6, positive complete shapes and numerical volume 14.6554495068=4 v_oct. The unsimplified partially filled triangulation may have a degenerate numerical solution; its reported volume is not used.

## Preservation through permanent filling

The exact operation is `partial.filled_triangulation(filled_cusp_indices)`, with the eighteen indices specified explicitly. SnapPy 3.3.2's Cython wrapper calls `fill_cusps`. Its `filling.c` calls `subdivide`, `close_cusps`, and `remove_finite_vertices`. In `subdivide.c` lines 460–468 the marked peripheral chains are copied to the ideal corners. `close_cusps.c`'s `renumber_real_cusps` retains the surviving cusp-list order. `finite_vertices.c` lines 24–29 explicitly states that known peripheral curves are preserved, and its local moves transport their chains. No `set_peripheral_curves('shortest')` is called.

The verifier additionally tags the six retained cusps by distinct nonzero coefficient pairs, permanently fills only the other eighteen, and asserts that all six tags survive in precisely the expected order. The source meridians in the resulting six-cusp basis therefore remain (1,0), unoriented.

The independent [native target verifier](verify_native_two_chamber_shadow_target.py) constructs four checkerboard-glued ideal octahedra, performs checked PL moves on the source, then compares the two 16-tetrahedron tables directly and computes maps from these six meridians to its beta slopes. Its [PL provenance audit](exact-pl-transfer-from-borromean-six-cusp-to-native-shadow.md) removes the earlier dependence on canonical retriangulations or equal numerical volumes.

## Reproduction

```
uv pip install --target /tmp/tetra-snappy-runtime snappy
PYTHONPATH=/tmp/tetra-snappy-runtime \
/Users/sasha/.local/share/uv/python/cpython-3.13-macos-aarch64-none/bin/python3.13 \
worklogs/verify_borromean_441_cover.py --output-dir /tmp/borromean-words-independent
```

The output directory contains the original cover, the partially filled table, the six-cusp result, and a JSON marking report. All paths are grouped in the script. `--output-dir` separates concurrent runs. The simplifier can produce different marked triangulations, so the target comparison must use the artifacts from the chosen run.

## Independent direct 16-tetrahedron comparison

[verify_native_octahedron_diagonal_choices.py](verify_native_octahedron_diagonal_choices.py) constructs all 81 choices of an opposite-vertex diagonal in each of the four prescribed native octahedra. It invokes no hyperbolic initialization, numerical isometry, or canonical retriangulation. The original filled 16-tetrahedron table need not belong to this list: the independent run produced no direct match. The separate proto table supplied by the native-target audit matches exactly the three uniform diagonal choices 0000, 1111 and 2222.

For each match the script independently enumerates all exact face-table isomorphisms, starting with the 384 possible images of one tetrahedron and its four vertices, and propagates each choice over every affine face pairing. Each of the three targets admits 64 maps. Evaluating the transported source peripheral normal chains against the native integer graph cocycle gives 32 maps carrying all six source meridians into the primitive native beta kernels. The counts independently agree with `isomorphisms_to`.

The JSON certificate contains the complete source and target tables, all native face weights, one selected map's 16 tetrahedron images and 16 vertex permutations, and all transported meridian/longitude periods. Thus the proto-to-native comparison is directly checkable without geometry. The original-to-proto retriangulation still requires its separate PL provenance; the diagonal search itself does not prove that step.
