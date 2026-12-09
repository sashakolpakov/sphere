# Audit of two planar banks and an intrinsic melon enrichment

The native two-bank theorem passes an independent audit. Its elementary melon enrichment gives, for the number S_N of uncoloured generalized sphere triangulations,

\[
 \liminf_{m\to\infty} S_{2m}^{1/(2m)}\ge 2+\sqrt5>4.
\]

This improves an exponential constant only. The enriched family still has a tree of common disks and a planar jacket. It does not advance the superexponential lower bound.

## The original native inverse and the graph J

In [the two-bank note](two-planar-permutation-maps-and-the-remaining-sphere-relators.md), contract the actual colour-zero matching. These edges have pairwise disjoint endpoints, so this operation preserves each of the two three-colour surfaces. The A,B and A,C surface subcomplexes remain physically distinct even when two permutation rows agree. Their intersection is exactly the A-edge circles with their A-cap disks. In particular, a full A-cycle gives one actual disk, not merely a contractible homotopy image with unidentified boundary incidences.

Two spherical banks joined along that disk have trivial fundamental group. The other dual disks only quotient this group. The full dual two-complex is a spine of the compact orientable manifold obtained by truncating all vertex links. If its fundamental group is trivial, Poincare--Lefschetz duality gives H_2(Y,partial Y)=H^1(Y)=0, and the exact sequence then gives H_1(partial Y)=0. Every connected boundary surface is a sphere. Capping gives a simply connected closed orientable three-manifold, hence S^3.

For the counting inverse, a connected uncoloured face table admits at most 24 propagated assignments of the four vertex colours, and at most two shores. This does not require a choice of sheet root. With the identity matching normalized, renumbering the sheets is simultaneous conjugacy. Fixing the full A-cycle leaves its centralizer of order s. Consequently Cat(s)^2/(48s) is a valid native bound; there is no additional factorial or factor s lost here.

For general A with componentwise planar banks, form J exactly as in the primary note. It is a graph of simply connected vertex spaces, with one contractible edge space for each A-disk. The inclusions are subcomplex inclusions, so the usual graph-of-spaces van Kampen argument applies. Joint transitivity makes J connected, and the union has free fundamental group of rank

\[
 r=|E(J)|-|V(J)|+1.
\]

The mixed return disks are all remaining dual two-cells. Thus their normal generation of this free group is both necessary and sufficient for the native table to give S^3. No assertion that abelian generation suffices is being made.

## An explicit form of the mixed words

Suppose both banks are connected, and let [x] denote the A-cycle containing x. Orient every edge e_a of J from the B-bank to the C-bank. Choose one A-cycle a_0 as the tree edge, put t_(a_0)=1, and name the other k-1 free generators t_a. For every cycle W of B^{-1}C, the mixed relation is

\[
             \prod_{x\in W} t_{[x]}t_{[Cx]}^{-1}=1,
\]

where x is read in the cyclic B^{-1}C order. Indeed a C-edge goes from the disk [x] to [Cx] inside the C-bank, and the following inverse B-edge returns to the B-bank and reaches the next sheet. All interior paths in either bank are unique up to homotopy. Reversing every convention changes the presentation by the corresponding inversions and conjugacies.

This gives an immediate, scalable necessary test: the vectors

\[
 \sum_{x\in W}(e_{[x]}-e_{[Cx]})
\]

must generate the full integral sum-zero lattice on the k disk names. Full rational rank, or full rank modulo one prime, is insufficient. In the sphere case the number of mixed cycles is exactly r-1+p+q, where p and q are the numbers of components of the other two three-colour links. This follows by equating the Euler characteristics of the four links, or of the truncated spine. In particular there are at least r+1 mixed disks.

## A native enrichment with a completely intrinsic inverse

Start with s>=2 and A one full s-cycle, with B and C independently noncrossing. At each of the s B-edges insert an arbitrary chain of colour-B melons, and do the same at each of the s C-edges. A colour-B melon replaces one B-edge by two B-edges through two new opposite-shore vertices, with the new vertices joined by the other three colours. It is the usual proper three-dipole insertion: geometrically the two new tetrahedra form the triangular pillow placed at the old paired face. It preserves the sphere and adds exactly two tetrahedra.

After normalizing the identity matching, a B insertion introduces one new sheet z, fixes z under A and C, and inserts z in the old B-edge. The C insertion is symmetric. These are literal native face operations, not abstract changes of a presentation. Since the B- and C-chain interiors use disjoint new sheets, all the insertions can be made in any order.

The original sheets are precisely the unique nontrivial A-cycle. Every new sheet is A-fixed. A new B-chain sheet is fixed by C and moved by B; a C-chain sheet is fixed by B and moved by C. First returns of B and C to the old A-cycle recover the original pair. The intervening chain lengths recover every decoration. The only source renamings are the s rotations of the old A-cycle, followed by their forced extensions along the chains. Different s give disjoint output classes at any fixed total size.

If m-s new sheets are distributed among these 2s chains, there are

\[
 \binom{m+s-1}{m-s}
\]

choices. Therefore

\[
 S_{2m}\ \ge\ \frac1{48}\sum_{s=2}^{m}
       \frac{\operatorname{Cat}(s)^2}{s}
       \binom{m+s-1}{m-s}.                                      \tag{1}
\]

The independent word-agent audit checked this inverse and the weak-composition factor. The geometric hypothesis in that audit is supplied above by the actual three-dipole insertion.

For clarity, the exponential rate in (1) can be obtained without a singularity-transfer assumption. Cat(s)^2/s is 16^s times a polynomial factor for s proportional to m. The generating series of the corresponding terms with that polynomial factor omitted is

\[
 \sum_{s\ge0}16^s\left(\frac{x}{(1-x)^2}\right)^s
   =\frac{(1-x)^2}{1-18x+x^2}.
\]

Its coefficient has exponential rate 9+4sqrt(5). A Stirling saddle, or the maximum-term bound in this positive sum, has s/m tending to 2/sqrt(5), so the Catalan polynomial factor changes only a power of m. Taking square roots for the 2m tetrahedra gives 2+sqrt(5). The old explicit chamber and paired-bipyramid bounds in [the lower-bound programme](../normal-generation-lower-bound-programme.md#completed-baseline-and-exclusions-from-the-review) are below this rate. No best-known-constant or priority claim is intended.

## The lower bound at odd sizes

The same lower rate holds over **all** sizes. Stellarly subdivide one tetrahedron of an even-size output in its interior, increasing the count from 2m to 2m+3. This operation makes the cone on the four boundary faces inside the parameter tetrahedron and respects all pre-existing boundary identifications. Its new vertex has a tetrahedral sphere link and four distinct incident tetrahedra. Once the centre is chosen in the output, the inverse recovers the old tetrahedron by flattening this cone, with its boundary maps inherited. There are at most 4(2m+3) candidate vertices; even allowing a fixed number of corner readings costs only a polynomial. Thus odd sizes have the same liminf lower rate and, for the raw generalized count,

\[
                    \liminf_{N\to\infty} S_N^{1/N}\ge 2+\sqrt5.
\]

## Many common disks

Every added B-melon gives an isolated component in the A,C bank and attaches its new A-disk as a leaf of J; C-melons behave symmetrically. Thus J remains a tree even when the number k of A-disks is proportional to m. Merely arranging k much larger than m/log(m) does not supply the desired entropy. For connected banks, in contrast, r=k-1 and the explicit mixed words above are essential.

The existing [uniform jacket map count](../reduced-tensor-schemes-sphere-count.md#uniform-degree-range), applied directly to the jacket of genus r, bounds the entire two-bank family of that rank by C^m(r+1)^{2r}, independently of whether its mixed words normally generate. Hence r=O(m/log(m+1)) is still an exponential regime. This is a scoped restriction on the candidate mechanism, not an upper bound for arbitrary spheres.

At linear r the problem is already universal up to linear size: [the connected plane-map registration construction](connected-plane-map-edge-registrations.md) encodes every sphere using A a fixed-point-free involution and both planar banks connected. Here k is proportional to the sheet number. The present audit finds no scalable normally-generating family with additional superexponential entropy in this regime. It isolates the exact words to be controlled and rules out treating the common-disk registrations as independent free choices.
