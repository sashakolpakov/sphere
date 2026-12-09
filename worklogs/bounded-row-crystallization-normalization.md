# Linear normalization to opposite rows of at most four native slots

Every bipartite four-colour crystallization G on 2s native vertices has a same-manifold crystallization G' on 2s' vertices, with s<=s'<=2s, in which every 23 cycle has two or four native vertices. A finite marking of G' recovers G. Thus an exponential upper bound for this bounded-row class would give an exponential bound for all crystallizations, including the sphere class.

## Splitting one row

Take a 23 cycle of 2l>4 vertices. Choose three consecutive CURRENT vertices on it. The two edges just outside this path have opposite colours, one 2 and one 3. Insert a reverse proper 01 two-dipole at these two edges, adding two vertices joined in both colours 0 and 1. Attach their colour-2 and colour-3 edges so that one new vertex closes the selected three-vertex path, while the other closes the complementary path.

The two new 23 cycles have lengths 4 and 2l-2. Their added vertices have opposite bipartition signs. They lie in different 23 components, so the newly inserted 01 two-dipole is proper. This is the inverse of the same-manifold cancellation used in the [fixed-sheet decoder](fixed-sheets-in-planar-chart-registration.md). In each transposed planar chart, it cuts the old row disk by a chord and joins the two resulting disks with the new colour-0 or colour-1 edge. The other two planar residues receive the corresponding local digon insertion. Contractedness and the represented manifold are preserved.

Repeat on the larger child until its length is four. A starting row of 2l slots needs max(0,l-2) insertions. The word CURRENT matters: later cuts may use a vertex introduced by an earlier insertion. Summing over initial rows gives

    s' = s + sum_rows max(0,l-2) <= 2s,

because sum l=s. Rows initially of length two or four need no operation.

## The marked inverse has linear entropy

Mark the newly inserted vertices. Their 01 twin pairs are intrinsic: the two vertices are joined by both a colour-0 and a colour-1 edge, and later operations change only colour-2 and colour-3 attachments. Within each original 23 row, regard the final row pieces as vertices and the marked twin pairs as edges between pieces. Each insertion splits one piece into two and adds their connecting edge. This incidence graph is a tree.

Any marked pair may therefore be cancelled first: its two 23 components are distinct. Cancelling it contracts its tree edge, leaving every other marked edge proper. Repeating cancels all marks and recovers the original four-colour graph. Equivalently, smoothing all the marked pairs in each exterior colour gives the same final matching independently of order. No insertion times or parent addresses are part of the code.

There are at most 2^(2s') possible vertex subsets to mark, and the polynomial range of s' is absorbed into exp(O(s)). Hence this normalization and inverse preserve exponential-versus-superexponential counting after linear rescaling. Their multiplicity estimate does not depend on how one chooses the cuts.

## Scope for the nonabelian decoder

On G', each row has at most four slots. The within-row jump data in the [nonabelian registration decoder](nonabelian-row-registration-by-within-chart-jumps.md), or its [persistent extension](persistent-word-cancellation-row-code.md), therefore has only exp(O(s')) possibilities. This leaves the initial registration family as the only non-linear term in those particular certificates.

This is not a proof that the required initial family is small. Splitting a row also splits its generator into several row letters, tied by the new fixed-sheet relators. A free cancellation using two occurrences of one old unknown row need not remain a literal same-letter cancellation in the normalized words. Thus the normalization must not be used to claim that a specific old bootstrap history or seed count survives unchanged. Its unconditional conclusion is the reduction to a bounded-row counting class; a universally cheap registration history in that class is still required.

The upper agent independently checked the native split, the two/four-slot lengths, the bound s'<=2s, and the tree of marked twin pairs giving arbitrary-order proper cancellation. Root independently derived these same steps from the actual two-dipole inverse.

## Simultaneously bounding both opposite families

Apply the first pass above, then apply the same construction with the colour pairs 01 and 23 exchanged. Each insertion in the first pass creates a complete new two-vertex 01 cycle consisting of its two joined twins. It leaves every old edge of colours 0 and 1 intact. The second pass therefore splits only originally long 01 cycles. Every insertion in this second pass contributes a new two-vertex 23 cycle and leaves every old colour-2 and colour-3 edge intact. The final chart has only two- and four-vertex cycles in both families. In terms of half-lengths in the ORIGINAL input,

~~~
s'' = s + sum_(23 rows) max(0,l-2) + sum_(01 columns) max(0,l-2) <= 3s.
~~~

Mark the added twin vertices by one of two phase types. First cancel the second-phase twin forest, using the arbitrary-order tree argument inside this phase. Then cancel the first-phase forest in the restored intermediate chart. Marks on first-phase vertices remain available throughout. This reconstruction costs $\exp(O(s))$ choices including the output-size field. The proof also shows the extra number of moves is $O(u)$ when in each family at most $u$ native slots lie on cycles whose length exceeds four.

Thus a universal exponential count on this one simultaneously bounded class would suffice for all sphere crystallizations. Its individual row degree and return word length are at most four; the joint identity of the two named planar maps remains to be recovered. The [transverse polygonal join](transverse-join-obstructs-linear-joint-row-tours.md) exhibits large simultaneous registration distances already in this class.

## Choosing the splits to preserve dual expansion

In a long original 23 cycle choose three consecutive original flags for the first split. The unfinished child consists of one new flag $w$ followed by a contiguous list $v_a,\ldots,v_b$ of the original flags. Whenever its length exceeds four, split off the consecutive triple $v_b,w,v_a$. Both cuts are old edges, between $v_{b-1},v_b$ and $v_a,v_{a+1}$. The next unfinished child again has just one new flag and the contiguous original list with its two end flags removed. Hence the construction only cuts original edges, each at most once. Apply the same rule on original long 01 cycles in the second pass. A first-pass twin bridge is a separate two-flag 01 cycle and is never cut.

Every cut old edge can be walked in the final native four-colour dual graph by three edges through the inserted twins. At each insertion there are two cut edges and two parallel twin bridges of the opposite colours. Give one bridge to each cut edge. The resulting replacement paths and the unchanged old edges are pairwise edge-disjoint. Each new flag retains two edges to original flags: at its own insertion all four external ends are original ones, and no later split cuts any new edge. Thus the original dual graph has an edge-disjoint length-at-most-three immersion in the final graph, and each new vertex has distance one to the original vertex set.

Here is an explicit edge-isoperimetric comparison, counting parallel edges separately. Assign each new flag to one immediately adjacent old flag, and each old flag to itself. Each old flag receives at most four other flags, since its degree is four. For a vertex cut $U$ of the final graph let $A$ consist of its old flags and let $b$ count its crossing edges. Any assigned new flag on the opposite side from its parent requires its own crossing parent edge. Consequently

~~~
min(|U|,|Uᶜ|) <= 5 min(|A|,|Aᶜ|) + b .
~~~

Every crossing edge of the original cut $A$ uses a crossing final edge, distinct for different old crossing edges by the immersion. If the original graph has edge-isoperimetric constant $h>0$, then $b\ge h\min(|A|,|A^c|)$. The final graph therefore has edge-isoperimetric constant at least $h/(5+h)$. This version of the two-phase normalization preserves a uniform expansion constant while keeping the same size and marked inverse costs.

Root independently checked the two-pass extension: the first pass creates only complete two-slot 01 cycles and never changes preexisting 01 edges, and the transposed second pass preserves the complete first-pass 23 cycles. Restoring the second phase before reading first-phase twin pairs is essential for the stated inverse. The bound uses the two ORIGINAL half-length sums, each equal to s, so the factor is three rather than four.

Root also checked the expansion-preserving choice. The residual original interval loses its two end vertices at every later split, so each cut really is an unused original edge. The two cut edges use different parallel twin edges, and the second phase leaves first-phase twin cycles intact. This verifies edge-disjointness in the FINAL graph. Every assigned new vertex that disagrees with its old parent's cut side supplies a distinct crossing edge, giving the stated +b error rather than a multiple of b. Substitution of the original isoperimetric inequality yields exactly h/(5+h).
