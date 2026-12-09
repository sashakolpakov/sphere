# Face bands and one missing pair per cyclic packet

This is an exact criterion in the [plane-map packet model](cubic-plane-edge-triples-and-the-sphere-group.md), valid for arbitrary packet sizes. It does not yet bound all successful registrations.

## The remaining genus

Let `A` rotate a connected plane map with `m` edges, let `U` reverse its `2m` darts, and let `T` be an involution allowing fixed points. Set `C=UT`, `F=A^-1 U`, `f=c(F)`, let `r` count nontrivial T-pairs, and let `q` count closed alternating U/T packets. Composition is from right to left. There are `m-r` open packets, so `c(C)=m-r+2q`.

Make an orientable ribbon graph `R` with a vertex disk for each original F-face, and an untwisted band for each T-pair, attached in the literal F-corner order. A fixed T-dart is an unused marked corner. The corner convention is that of the [open-packet theorem](open-alternating-components-are-planar-face-forests.md). Its boundary permutation is `FT`. If `c` counts its components, including isolated disks, and `h` sums their genera, then

```
f-r+c(FT) = 2c-2h,
j := (f+r-c(FT))/2 = f-c+h.                 (1)
```

The number `j` counts face-joining steps when the disjoint T-transpositions are applied to F, independent of their chosen order. Let K have rotations `A^-1,C`. If it is connected, the original plane-map Euler equation gives

```
g(K) = j-q = (f-c-q)+h.                    (2)
```

If K has `k` components, replace the right side by `k-1+f-c+h-q`. The surface of R is literally the remaining native three-colour surface: its Euler count is `c(A^-1 U)+c(A^-1 C)+c(U^-1 C)-2m=f+c(FT)-r`. Thus this describes a native link condition, rather than an additional ambient surface.

## Why the group makes both terms nonnegative

Let B be the integer exponent matrix of the facial packet presentation P, with f rows and q columns. For a cyclic packet orient its darts by signs epsilon, positive on its chosen traversal and negative on the U-reverses. Every T-pair joins opposite signs. Consequently

```
B_a = sum_{T-pairs {x,y} in packet a}
            epsilon_x (e_face(x)-e_face(y)).    (3)
```

Indeed a packet written `T x_i=U x_(i+1)` contributes the sum of `e_face(x_i)-e_face(U x_(i+1))`; cyclic reindexing gives its actual exponent column. Thus `image(B)` lies in the full incidence lattice L_R of R, the primitive rank `f-c` lattice of integer vectors whose sum on each component is zero.

Suppose P has zero rational abelian rank, equivalently `rank(B)=q`. Then `q<=f-c`. Also K is connected: the component-potential argument maps P onto a free group of rank `k-1`. Therefore

```
g(K) = (f-c-q)+h,   with both summands nonnegative.  (4)
```

Under P=1, the following are equivalent: the native table is a sphere; K is planar; R is planar and has exactly `f-q` components. The first equivalence invokes the proved native van Kampen and truncation theorem. Zero rational abelian rank alone gives the equivalence of the surface tests, but does not imply P=1 or spherehood.

If the abelianization is actually trivial, `B^t:Z^f -> Z^q` is onto, so the column lattice of B is primitive. At success its rank is `f-c`, and hence

```
image(B)=L_R.                              (5)
```

This follows by Smith normal form; equal rank alone would not suffice. In the universal cubic sector, `f=2n+2` and `q=n+1`, so success requires exactly `n+1` planar band components.

## The missing pairs give a static chord test

Delete one T-pair per cyclic packet, obtaining T0 with only open packets. Let R0 have `c0` components and total genus `h0`. Its boundary permutation is `FT0`. The all-path K0 is connected and

```
g(K0)=f-c0+h0.                             (6)
```

Restore the q pairs. If `j_close` join two current boundary cycles and the others split one, then, for connected final K,

```
g(K)=g(K0)-q+j_close.                      (7)
```

This boundary calculation does not require paired white stars to be adjacent in K.

For a static test choose a spanning forest of R0, then a forest of missing bands joining its components exactly as in R. The latter has `c0-c` edges. Contract both forests in the ribbon sense. Each final component becomes one vertex disk with paired boundary endpoints: a chord diagram. R is planar exactly when no two remaining chords alternate on any one circle. This tests old chords against missing chords as well as missing chords against each other. Forest contraction preserves genus; an alternating pair already has positive genus, whereas a noncrossing pairing can be removed by successive innermost chords without creating genus.

Under P=1, success is exactly `c=f-q` together with this nonalternation test. At success R0 is planar, since adding bands never decreases its genus. Exactly

```
q-(c0-c)=f-c0=g(K0)
```

distinguished missing bands survive as chords. They repair the genus of K0 by boundary splits; the other missing bands join components. The criterion permits nonplanar K0, going beyond the earlier planar all-path sector.

For a triple the opened packet is an actual alternating path on three U-edges; its missing closing pair is uniquely its free endpoints. Distinguishing pairs costs at most `3^q`. Long-range entropy must be in the actual path registration or in the membership of original face disks in band components, not an arbitrary closing permutation once T0 is known.

## Scope of an upper bound

An abstract planar-map code for R does not specify which original F-face disks occupy its vertices. These disks are located in the fixed first plane map. Their matching or grouping across components can be factorial. Forgetting component order does not permit forgetting their attachments. Conditions (3)--(5), packet sizes, and nonabelian facial equations restrict this assignment, but none of the identities bounds its number. A global exponential argument still needs a code for that assignment. A positive construction can target the same recoverable assignment while arranging planar R with `c=f-q` and trivial P.

The words agent independently checked the genus identities, the explicit T-pair sign summation in (3), and the primitive-lattice assertion.

## Stronger specialization: universal sources have dipole components

For the rank-one flag construction of a closed orientable one-vertex triangulation with n tetrahedra, the `2n+2` F-faces are exactly the two endpoint directions of each of its `n+1` physical edges. Even when an edge is a loop at the sole vertex, its two parameter endpoint directions are distinct: validity excludes identifying an edge with itself in reverse.

Before the dual-tree openings, the R-component of one old edge is a planar dipole. Its two vertices are these endpoint directions, and its bands are the physical triangle-edge incidences around the edge-link circle. Each band joins the two vertices. The endpoint cyclic orders are opposite. This description follows directly by varying flag ranks two and three while fixing the old vertex-edge incidence, and then applying the rank-zero crossing.

Opening a selected old face removes exactly one of its three bands, at the chosen old edge incidence. No dipole loses all its bands. For if all bands around some old edge were removed, their old face names would be distinct: a selected dual-tree face removes only one band. Reading the edge-link circle would then give a nonempty closed walk in the tetrahedron dual graph using distinct selected tree edges. A tree has no such walk. This proof also covers repeated old edge appearances in one face: at most one such occurrence was deleted. Thus all dipoles remain connected, with the same two endpoint faces. They remain planar by deletion.

It follows that every universal source has a perfect matching of its original F-face cycles, and all its T-bands run across the matched pairs, in opposite cyclic order. The fixed T-corners are the gaps left by tree openings. This assertion also holds for nonsphere manifold controls; it is not using P=1 to prove those sources spherical.

**Exact counting reduction.** Fix G and fix a perfect matching of its F-face cycles. There are at most `2^(3m)` possible T tables whose band graph consists of planar nonempty dipoles on those pairs. To see this, choose the fixed/nonfixed status of all `2m` corners in at most `2^(2m)` ways. In each paired pair of disks the two active counts must agree, say equal k>=1. A planar dipole matching is determined by one cyclic offset, at most k choices, since the orders must be opposite. As the sum of the k's is the number r of bands and `k<=2^k`, all offsets cost at most `2^r<=2^m`. Requiring the prescribed path/cycle triples and trivial packet group only removes tables from this count.

For `m=6n`, every one-vertex sphere therefore lies in a universal subclass where the only possible unbounded logarithmic multiplicity is the matching of the `2n+2` original F-faces. The elementary upper bound on those matchings is `(2n+1)!!`, which is still factorial. Bounding admissible matchings exponentially would prove the desired global upper bound, because the existing universal decoder recovers every source. Conversely a superexponential universal source must retain superexponentially many such matchings for some fixed G. The planarity of each separate dipole does not itself control this matching; the actual alternating triples and nonabelian face relators remain the coupled constraints. This is an equivalence/reduction, not a proof that either count occurs.

There is a native control showing that the nonabelian condition cannot be replaced just by (5). Apply the same universal flag/tree construction to the five-tetrahedron Poincare homology sphere `fvPQcdecedekrsnrs`. It has one vertex and trivial integral homology, so its packet columns form the entire band incidence lattice. Both planar-map tests and the dipole matching condition hold. Nevertheless its packet group is the nontrivial fundamental group of that manifold, and the resulting table is not S3. This is not a counting counterexample to an exponential bound; it identifies the exact logical insufficiency of the lattice conditions.

## Executable checks

[verify_face_band_genus.py](verify_face_band_genus.py) independently builds R, the signed packet exponent matrix, and the full and opened surface genera. Its ordinary run tested 63,796 tables: every involution for every connected plane chart through three edges, plus path/star/cycle fixtures at four and five edges. It checked the exact incidence-column equality, rational rank bound, both genus formulas, connectivity at full rank, and the missing-pair identity. Exactly 43,786 tested tables had full exponent rank, of which 15,726 passed the planar test.

With `--native` in the documented Regina runtime it checks every named tree/corner choice through three source tetrahedra and eight choices each at four through six, together with lens-space, sphere-bundle and Poincare homology-sphere controls. All 154 source outputs retained exactly the original two-face dipole partition, with no loop bands and genus zero. The eight Poincare outputs also passed the full exponent-rank test. This checks the all-size flag proof rather than extrapolating it from small examples.

The words agent also independently audited the universal dipole proof, including repeated face incidences and loop edges, and the `2^(3m)` count after the endpoint-face matching is specified.
