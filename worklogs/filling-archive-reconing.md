# Compressing the accumulated filling region

Final size, rather than the number of intermediate moves, is the counting constraint. Put every newly generated cell into an archive, keeping the surviving original cells outside it. For an initializer with n0=O(m) cells, the archive has at most 4n0 exterior triangular faces: each has a mate in an original outside cell. This remains true even when its internal volume grows.

Suppose k internal archive face pairings can be cut to produce parameter balls, apart from disposable sphere components. Coning their boundaries and reinstating every cut pairing replaces the archive using at most 4n0+2k tetrahedra, hence at most 5n0+2k including the outside. Fixed boundary maps preserve every reference-owner identification and live core. Thus a uniform k=o(m log m) for sufficiently many matchings would suffice even with a long construction history. A constant number of cuts per retired owner would give linear size. This uniform cut bound remains unproved. The [all-depth matching and forest invariants](owner-lookup-rims-and-red-spine.md) are now established for the guarded one-use bank. A different [sampled product-stack replacement](chronological-sampling-of-fan-sectors.md) gives a size bound in terms of total route length without requiring a full disk system for the archive.

## Two-pair audit

For crossing pairs (0,13),(2,16) in the 20-seed bank, the generated archive has 48 cells: a 26-cell component with an invalid boundary vertex, an 18-cell ball, and two disposable two-cell spheres. The invalid vertex is the first merged owner and has an annulus link.

The normalized boundary of the 26-cell component is a 24-triangle sphere. Coning it still gives sphere outputs, but splits owners 0 and 13. Sphere recognition alone would approve an output that has lost its matching record.

Exactly two single-face cuts turn this component into a ball. Each is an interface between the old two-cell fan and the new six-cell fan. The resulting boundary has 26 triangles. Coning it and reinstating the cut pairing preserves both owner records, all live seeds and the common access edge. The size is unchanged in this example; what is verified is a relative compression certificate, not a two-pair saving.

The [verifier](verify_archive_reconing.py) checks the lost-record counterexample, enumerates all one-face cuts, recognizes the sphere components and reads the actual passive reference germs and live apertures after replacement. Optional native-cell tags in the crossing builder change no face maps.

A retired owner's untouched original outside star has bounded size, so its archive link has boundedly many boundary components. This does not bound the lengths of connecting cut arcs. Under a later fan, a cut transversal can follow one of its two copies, but an uncut transversal can be isolated on a daughter direction with no exterior. Repair may then cost another edge. A useful induction must control these repeated separations, not merely count boundary components.

## Keeping the small owner caps outside

One can retain every 18-cell owner cap as fixed material, adding only O(m) outside cells. The two-pair archive then consists only of the old two-cell fan and the new six-cell fan. Their eight-cell union is a genuine solid torus with twelve boundary triangles. Either of the same two single-face cuts opens it into a ball. Reconing that ball and restoring its cut pairing preserves both records in the surrounding sphere. The verifier checks this variant too.

The general estimate uses the current outside size n_out: at most 4 n_out archive boundary faces and at most 5 n_out+2k total cells after ball replacement. It permits O(1) newly protected cells per pair, including small owner caps or [protected owner stars](paired-seed-owner-neighbourhood.md). This removes those records from the region being simplified, but does not supply a general short disk system for the remaining handlebody.

Run `PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python worklogs/verify_archive_reconing.py` from the repository.

## A certificate through ten successive pairs

The [iteration engine](iterated_owner_resets.py) carries the original seed charts,
owner reference corners, passive reference edges and guarded target stars through
successive resets and fillings. For the 20-owner schedule

```
(0,13), (2,16), (5,18), (1,14), (3,15),
(6,17), (4,12), (7,19), (8,10), (9,11)
```

the ordinary, unmaterialized filling lengths are
`2,5,6,10,8,8,8,5,2,6`. Every intermediate ideal main component is recognized as
a solid torus; every filled main component is recognized as a sphere. Every
prescribed owner class and all remaining seed and reference data are checked
after each step. These checks concern this finite schedule; the separate
[lookup induction](owner-lookup-rims-and-red-spine.md) proves existence at all depths.

Keeping the small reset caps outside, the final archive contains 60 tetrahedra
and has 72 boundary triangles. It is valid, has two components and first Betti
number six. Cutting three proper internal triangular disks lowers that number
to three, after which no further proper single-triangle disk exists. Three
proper disks of two triangles each cut the remainder into balls of 52 and eight
tetrahedra. Thus nine original face-pair cuts give a complete ball certificate.
The [certificate search and relative replacement](fan_archive_compression.py)
reproduce the calculation. A two-face candidate has one common interior edge,
four other boundary edges and four distinct vertices; its union is an embedded
proper quadrilateral disk. All trial cuts must leave a valid triangulation.

The replacement checks the complete vertex and edge equivalence relations on
the retained exterior, as well as the owner's full audit. Merely recognizing the
output as a sphere would not verify these data. Coning uses `72+2*9=90` cells,
so this particular replacement **increases** total size from 424 to 454. Each
table includes ten disposable two-tetrahedron sphere components; the main
sphere sizes are 404 and 434. This is a relative certificate and an algorithm
to probe a general cut bound, not a finite-size saving.

The search is deliberately incomplete: it considers only proper disks of one
or two existing triangles, and reports a partial certificate if it stalls.
Its success here does not prove that these disks suffice for every history,
or that the total number of required cuts is linear.

## The rate that would finish the counting argument

Let a family of matchings on `m` indexed owners have cardinality at least
`exp(alpha*m*log(m))` for some fixed positive `alpha`. Suppose the prescribed
resets and primitive fillings can be carried out for all members, retaining
`O(m)` exterior cells, and the resulting archives admit ball certificates with
at most `k(m)` original face-pair cuts. The relative replacement gives

\[
 N(m)\le C m+2k(m).
\]

The passive reference quotient reads the matching with at most exponential
ambiguity, and a fixed palette of roles has at most exponential multiplicity
on an uncoloured output, as in [the pairing count](paired-seed-lower-bound.md).
Consequently the number of sphere types of size at most `N(m)` has logarithm
at least

\[
 \alpha m\log m-O(m)-O(N(m)).
\]

Any uniform `k(m)=o(m log m)` therefore suffices. This includes
`k(m)=O(m log m / log log log m)`; a linear cut bound is stronger than needed.
Even a bound for a sufficiently large subfamily suffices. The finite
certificate above establishes neither the uniform cost bound nor the size of
such a subfamily.
