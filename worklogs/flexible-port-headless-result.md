I did not obtain a superexponential construction. I found a concrete restricted family worth isolating: **balanced stable partitions carried by disjoint pages**. It retains factorial-scale entropy while replacing arbitrary permutation routing by a specific geometric tangle. The remaining gap is a precise triangulation lemma for its complement.

The construction below is checked, including a fully paid but insufficient mesh. I do not claim the missing lemma.

**1. Restrict the permutations without losing the needed entropy.**

Put \(d=k^{2}\). Choose a word
\[
a=(a_1,\ldots,a_d)\in\{1,\ldots,k\}^{d}
\]
in which each symbol occurs exactly \(k\) times. Define
\[
\sigma_a(i)=(a_i-1)k+
 \#\{r\le i:a_r=a_i\}.
\]
Thus \(\sigma_a\) stably sorts the positions into \(k\) consecutive target blocks.

Different words give different permutations. Their number is
\[
L_k=\frac{(k^2)!}{(k!)^k},
\qquad
\log L_k=k^2\log k+O(k^2).
\]
Consequently this restriction retains \(\Theta(d\log d)\) entropy per theta block.

Use these permutations in the supplied transports \((\mathrm{id},c,\sigma_a)\). Connectivity still follows from \(c\). For an ordered chain of \(m\) blocks, the identity transports and bridges force a common sheet relabelling; preserving \(c\) restricts it to its centralizer of order \(d\). Hence at least
\[
\frac{L_k^m}{d}
\]
marked covers survive. This argument does not require the restricted set of permutations to be invariant under conjugation.

**2. An explicit page tangle.**

Inside the unrestricted \(S^2\times I\), take a ball
\[
B=D^2\times I
\]
away from the vertical cone strand. On its boundary choose a rectangular rim \(\rho\): its bottom and top sides are diameters in the two end disks, and its other sides run along the lateral boundary.

Place source sites \(s_1,\ldots,s_d\) along the bottom diameter and target sites \(t_1,\ldots,t_d\) along the top diameter, both ordered left to right.

Choose \(k\) disks \(P_1,\ldots,P_k\) spanning \(\rho\), with disjoint interiors, arranged in their natural order across \(B\). They divide \(B\) into \(k+1\) balls.

On page \(P_j\), join
\[
s_i\longrightarrow t_{\sigma_a(i)}
\quad\text{for every }a_i=j.
\]
These arcs can be disjoint: within a class, source order and target order agree. Around the boundary of a page, the target sites occur in the reverse boundary order to the source sites, so these pairings are noncrossing. Arcs on distinct pages have disjoint interiors and distinct endpoints.

This specifies an actual tangle. No crossing choices or unspecified routing remain. The cone strand stays vertical outside \(B\).

**3. A fully paid triangulation—and exactly where it wastes size.**

There is a direct \(O(kd)\) triangulation of this tangle and its entire complementary region:

- Subdivide \(\rho\) at all \(2d\) sites.
- Triangulate each page with its \(k\) arcs as subdivided edges. Each page requires \(O(d+k)=O(d)\) triangles.
- Triangulate the two exterior boundary disks bounded by \(\rho\) with \(O(d)\) triangles.
- Cone the triangulated boundary of each of the \(k+1\) complementary balls to its own interior vertex.

For genuine simplicial incidences, apply a fixed relative subdivision to the disks so that every non-rim simplex has a page-specific interior vertex. This prevents distinct pages from inadvertently identifying diagonals with the same endpoint names.

The face pairings are explicit: the two cones adjacent to \(P_j\) use exactly the same triangulated copy of \(P_j\). All cone vertices are distinct. The two exterior disks occur only on \(\partial B\). At \(\rho\), the consecutive sectors are the sectors of the chosen embedded disk arrangement. Thus the result is a triangulated ball, not a collection of abstract pieces with an unpaid filling.

A fixed subdivision gives regular strand tubes. The total number of flags involved is \(O(kd)\), so their exteriors, annular interfaces, and the subsequent polygon-handle boundary pieces are all paid within that bound. The complementary part of \(S^2\times I\), including the vertical cone strand, has an \(O(d)\) product mesh.

The expense is identifiable: **every full page carries every endpoint subdivision, although only \(k\) strands use that page**. The construction repeats the length-\(d\) rim \(k\) times.

This is not an improvement over the worklog’s binary routing.

**4. The one missing lemma for this candidate.**

Here is a sufficient statement with an absolute constant; it concerns only the explicit tangles above.

> **Sparse-page filling lemma.** There exists an absolute \(M\) such that, for every \(k\ge3\), \(d=k^2\), and balanced word \(a\), the pair \((B,A_a)\) consisting of the ball and its page tangle admits a triangulation with at most
> \[
> M(d+k^2)
> \]
> tetrahedra.
>
> The tangle is a subcomplex. The boundary triangulation agrees, after a fixed subdivision, with prescribed \(O(d)\)-size end charts and a prescribed lateral chart, independent of \(a\). The triangulated pair realizes the specified page embedding relative to the boundary.
>
> The spanning pages themselves need not be subcomplexes.

The last sentence is essential. Retaining all full pages as triangulated cutting surfaces recreates the repeated-rim expense.

A triangulation of the pair would pay for the complement: regular-neighbourhood subdivision has a dimension-dependent constant cost, and each resulting simplex flag is charged only boundedly often. It would also pay for tube interfaces and strand passages used by the polygon pieces. Thus the lemma does not assign zero cost to a hidden exterior.

This is more specific than asking for a cheap arbitrary-permutation router. Each page contains an order-preserving matching, its targets form one consecutive block, and the page embedding is fixed. Nevertheless, I have no construction that removes the unused page sheets near the rim while controlling the resulting seams and filling their complement. Merely deleting those sheets from the cutting description does not supply a triangulation.

**5. What the lemma would prove.**

Assume that lemma. Insert its triangulated ball into each unrestricted edge cylinder. All other supplied charts remain available, yielding
\[
N\le Kmd+B(d)
\]
for an absolute \(K\), including all boundary pieces and the fixed subdivisions needed for reconstruction.

The sphere verification is unchanged and does not depend on the pages being monotone:

1. Each square \(2\)-handle traverses its private lifted top-edge \(1\)-handle geometrically once; no other polygon uses that handle. Cancel these pairs.
2. Cancel the top-vertex handles with their vertical handles.
3. The surviving cone strand is vertical, so each cap \(2\)-handle cancels its base-edge \(1\)-handle.
4. Cancel the remaining cone-spoke tree.

The thickening is therefore a \(4\)-ball, and its triangulated boundary is \(S^3\).

For reconstruction, use only the supplied fixed handle-role colours; page numbers and word letters need no colours. The tangle exterior is connected: a path in the ambient three-dimensional block can be perturbed away from finitely many embedded arcs, and then pushed outside sufficiently small regular tubes. The monochromatic handle pieces and their actual facet interfaces therefore recover the cover exactly as in the supplied inverse.

With \(C\) fixed colours, the number of uncoloured triangulations of size at most \(N\) is consequently at least
\[
\frac{L_k^m}{d\,C^N}.
\]
For fixed \(k\), let \(m\to\infty\); the finite \(B(d)\) disappears from the asymptotic rate. The logarithmic count per tetrahedron is at least
\[
\frac{\log L_k}{Kd}-\log C-o(1)
=\frac{\log k}{K}-O(1).
\]
Letting \(k\to\infty\) would give unbounded exponential growth rates. Pigeonholing among the at most \(N+1\) sizes converts this cumulative count into exact-size counts along a sequence.

The result of this attempt is thus a concrete reduction: balanced stable partitions already supply enough distinct covers; their page tangles, handle cancellations, and inverse are checked. **The unresolved step is a linear-size triangulation of these specified page-tangle pairs with compatible end charts.** The explicit construction currently costs \(O(kd)\), and I have not justified the proposed \(O(d+k^2)\) replacement.