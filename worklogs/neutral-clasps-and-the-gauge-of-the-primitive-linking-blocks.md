# Neutral local clasps in the four primitive linking blocks

Write \(R_i,G_j\) for the red and green probe halves and \(M_k,N_\ell\) for measuring halves, with their specified returns. The marked sphere must supply independently indexed closed cycles and disjoint representatives between the two measured families. Use
\[
 A_{ik}=\operatorname{lk}(R_i,M_k),\quad
 B_{i\ell}=\operatorname{lk}(R_i,N_\ell),\quad
 C_{jk}=\operatorname{lk}(G_j,M_k),\quad
 D_{j\ell}=\operatorname{lk}(G_j,N_\ell).
\]
For a true assignment \(j=\pi(i),\ell=\pi(k)\), the primitive comparison concerns the sum of these four entries for \(i\ne k\). The [disjoint-minor criterion](the-rank-of-the-residual-comparison-matrix-controls-permutation-ambiguity.md) applies to the full matrix, including a symmetric residual after its alternating part has canceled.

## Which changes are invisible for every pairing?

Suppose an enrichment changes the blocks by four fixed matrices \(a,b,c,d\) over any field. Assume its total change vanishes for every distinct donor pair for every permutation in a family. It suffices that two fixed, distinct red stations can realize every ordered pair of different spatial ranks to conclude
\[
                    d_{j\ell}=u_j+v_\ell\quad(j\ne\ell).
\]
Indeed fix those red stations \(i,k\). For any such pair of ranks the vanishing sum gives \(d_{j\ell}=-a_{ik}-c_{jk}-b_{i\ell}\). In particular, the rank of every disjoint minor is at most two.

On the full permutation family with \(m\ge3\) the entire ambiguity has the form
\[
 a_{ik}=-r_i-s_k,\qquad b_{i\ell}=r_i-v_\ell,\qquad
 c_{jk}=s_k-u_j,\qquad d_{j\ell}=u_j+v_\ell .
\]
The red and green diagonal entries of \(a,d\) are unrestricted in this off-diagonal test. To see the other claims, compare two columns of \(b\) at fixed red row using a spatial probe rank distinct from both columns. This makes \(b_{i\ell}+v_\ell\) constant in \(\ell\). Comparing rows in the other mixed block gives the corresponding constant \(c_{jk}+u_j\). Substitution proves the formula, and the four displayed terms sum to zero.

If the correction matrices are fixed after \(t\) specific matched pairs have been supplied and the other assignments range freely, apply the same argument on the free ranks. A disjoint minor uses each of the \(t\) exceptional ranks in at most one row or column. Its rank is at most \(t+2\); this also covers a free complement of size less than three. A green-only local Hopf clasp produces exactly its spatial correction in the matched total. Subtracting that known contribution changes neither the residual nor the compatible pairings.

## A clasp which leaves the primitive total unchanged

Suppose a spatially registered oriented loop \(\mu_j\), disjoint from all probe cycles, bounds a disk which meets precisely the red probe of the true partner and the green probe at \(j\), with signs \(-1,+1\). A fixed small ball with exactly these two transverse probe strands supplies such a loop. Then
\[
 \operatorname{lk}(R_i,\mu_j)=-[\pi(i)=j],\qquad
 \operatorname{lk}(G_s,\mu_j)=[s=j].
\]
To put a unit at green row \(j\), column \(\ell\), add \(\mu_j\) to the green measuring cycle \(N_\ell\). Integral measuring chains suffice. If the original chart instead provides \(N_\ell\) as a nearby physical strand in the ball, one local band sum gives a single representative with the same linking changes. The four-block change is
\[
             \delta D_{s\ell}=[s=j],\qquad
             \delta B_{i\ell}=-[\pi(i)=j],\qquad
             \delta A=\delta C=0 .
\]
The two terms cancel for every true pair. With disjoint marked balls and constant-size local ports the extra cells and marks are bounded per event. For each of \(k\) disjoint consecutive green pairs use the two opposite ordered events. This adds a symmetric green off-diagonal matrix whose odd-row/even-column minor is the \(k\)-dimensional identity, and the corresponding mixed row pullback has the opposite sign. The conclusion about residual rank uses an initially canceling unsigned green block, or an additional reading that separates the changes from the old measurements. If the loops themselves are recoverable on the sphere, their red evaluations already identify the corresponding partners.

There is a variant requiring only one colour's piercings. A spatial loop around a transverse disk that is pierced once by the matched red measuring limb and missed by every green measuring limb can be added to a neighbouring green probe. Its full change is now a *known spatial* adjacency matrix, with all of that change in the mixed block. A compensating green-only clasp of the opposite sign restores the original primitive total. Either version needs a spatial registration for the disk which does not require specifying its red partner.

More generally a loop for a spatial bin \(S\) with evaluations \(-[\pi(i)\in S]\) and \([j\in S]\) gives the red membership list of that bin. Equal disjoint bins of size \(m/b\) yield \(m!/((m/b)!)^b\) distinct lists, of log size \(m\log b-O(m)\). This trades individually marked pairings for joint algebraic flux through spatial collars. The geometric cost of producing the registered loops remains a separate condition.

## The side of a private cuff

In a complementary private tube, let \(U,L\) be the upper and lower cap disks oriented in the same through direction, and orient the sidewall annulus \(W\) so the oriented tube boundary is \(U-L+W\). For every transverse closed half \(Z\),
\[
       \operatorname{lk}(\partial U-\partial L,Z)
       = I(U,Z)-I(L,Z)=-I(W,Z).
\]
This is the intersection number of a closed curve with the oriented boundary of the tube. A local deformation supported inside the tube and fixing its ports preserves the net flux through its sidewall. Hence parallel upper and lower meridians give equal readings on any half whose return avoids that sidewall. Moving between the two cap positions transfers the desired unit only when the registered half or its return actually crosses the wall.

Before compression a thin horizontal strip of the punctured rectangle represents the sum of the private peripheral circles in its green interval. Its complete through-cycle evaluations give that spatial membership. To place the signal in the red mixed block one needs both a spatially registered representative and a spanning disk pierced by the red lower limbs while the green limbs and their returns miss it. A top cap with only the spatial upper arm supplies a green-only term. The ordinary paired repair already has a [pairing-free fixed corner table](immutable-red-archives-in-the-paired-meridian-chart.md), so a deterministic decoration of that repaired table cannot supply the missing mixed flux. The local constructions specify the required material incidence; its persistence in a linear-size sphere remains open.
