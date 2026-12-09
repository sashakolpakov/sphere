# Pooling cost when the working link is restored exactly

This is the quantitative consequence of the
[four-face restoration and exact-link reset](four-face-restoration-and-exact-working-link-reset.md).
Its geometric premise is the exact relative face-table statement in
that lemma, including legal cleanup and preservation of archive pages.
An isomorphic abstract working tree alone would not suffice.

## The maintained data

Start with completed, exported one-sided extraction, keeping its
ORIGINAL pole A and its uncontracted working tree. Every working
node is a distinct true vertex, separate from A, all archive vertices
and all previously finalized bins. The pending archive pages, marked
source spokes and passive source index are retained. The A-corner
face table is the initial table, with working-node names replaced by
their current copies and archive names possibly identified within
already completed bins.

For one bin choose a connected working subtree S containing the
parents of all its r archive leaves. The union of their original
root paths is an admissible choice. Put s=|edges(S)| and let

    R(S) = sum_(v in S) degree_initial(AU_v).

Contract the s working-tree edges at pole A. The endpoints are
distinct when contracted, since S is a tree of distinct working
vertices. The resulting common AR has degree

    D = R(S) + 4s.

Degrees count parameter occurrences. Every old occurrence of a
selected A-radial remains; each two-cell helper contributes four
additional occurrences of AR. No unselected A-radial is identified.

Perform the midpoint replacement AR -> AU + UR, then merge each
selected archive into R with pole U on its actual U R T_i page.
The new U is disposable; R becomes the permanent bin vertex. The
archive spokes retain their other, source endpoints.

Use the helper four-face circuits to split U back into working
copies, and remove the two At pillows for each helper, as in the
exact-reset lemma. This returns the complete A-corner face table
and each pending archive's parent page, with its original degree.
New working copies are distinct from the frozen R and from working
nodes outside S. No later bin merges R or an earlier permanent bin.
Thus the same invariant is available at the next bin.

## Explicit cost

The working contractions cost 2s tetrahedra. Midpoint clipping costs
at most 14D. Archive mergers cost 2r. The s four-face splits add 4s,
and their two degree-two cleanups remove exactly 4s. Consequently

    added tetrahedra <= 2s + 14D + 2r
                     = 14 R(S) + 58s + 2r
                     <= 72 R(S) + 2r.

The last inequality uses s<=R(S). This estimate pays every new cell,
including the material deposited outside A. It does not apply a
compression theorem to that material.

Because the working link is exactly reset, summing over bins uses
the INITIAL degrees, with no term for old deposited cells. With
R_initial as defined in the
[initial radial inventory](initial-radial-degrees-in-the-extraction-tree.md),
and M<=m archives in total, the resulting size is at most

    N_initial + 72 R_initial + 2M.

The previously proved balanced-word estimate and Markov selection
therefore retain at least half the balanced m=gr words with a total
raw sphere construction of O(m log(g+1)) tetrahedra. Their indexed
bin partitions are recovered from the protected source spokes and
true equality of their archive endpoints. Forgetting bin names
loses at most g!. Source indexing is retained by the untouched
passive cells and export witnesses.

## The remaining lower-bound theorem

This raw O(m log g) construction has not beaten the information scale
m log g. The useful change is that historical radial degree is no
longer an additional routing cost, PROVIDED the cited exact-reset
lemma holds with its full stated boundary data.

To reach the target via shared-fan shortening, the deposited off-A
material still needs a decomposition with O(m) fixed cells, mixed
rows and actual compatible bank runs, and bounded physical blue-edge
multiplicity. One cannot count the O(m log g) local helpers as fixed
and obtain a saving. Long degree-two corridors of a connector are a
candidate for a joint relative remeshing; that remeshing and its
cross-stage interfaces are not proved here. The source-to-bin inverse
must survive it as well.

Root derived this all-stage cost implication. Its geometric premise
was independently checked against the full relative statement in the
linked exact-reset note, including the two successive cleanup moves
and the three link-face permutations. Root also ran the final native
fixtures, which agree with that argument. No general superexponential
sphere bound is asserted here.
