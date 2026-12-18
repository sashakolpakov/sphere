# Counting nearly involutive returns on the universal Schreier path

In the [universal path count](the-universal-two-rail-involution-path-in-the-mother-group.md), \(t\) is the full numerical cycle on \(3m\) sites, \(p\) consists of triples decreasing the residue modulo three, and \(q=tp\). Define
\[
 d(q)=\sum_{\text{cycles of }q}\left\lfloor\frac{\ell-1}{2}\right\rfloor,
\]
where \(\ell\) is the cycle length. The number of sphere-producing path registrations with \(d(q)\le d\) is at most
\[
                      C^m(d+1)^{O(d)}. \tag{1}
\]
In particular this is exponential if at most \(O(m/\log(m+1))\) sites of \(q\) lie in cycles longer than two. The estimate directly uses the native group, and imposes no planar braid comparison on the path. It extends the [involutive return bound](the-natural-braid-chart-on-the-universal-involution-path.md#inventory-of-the-involutive-return-sector).

More generally consider any connected four-matching table with \(m\) black sites. Choose any one of its matching colours to identify the shores. Write \(Q_1,Q_2,Q_3\) for the remaining matching permutations and \(b\) for the binary first Betti number of the filled point stabilizer. Up to simultaneous sheet relabelling, tables with \(\sum_i d(Q_i)\le d\) and \(b\le b_0\) have inventory at most
\[
                    C^m(b_0+d+1)^{O(b_0+d)}. \tag{2}
\]
A choice between the four reference colours changes the bound by a constant factor. This version explains where the fixed group type enters the estimate.

## Switching to involutions

An \(\ell\)-cycle can be split into transpositions and at most one singleton by \(\lfloor(\ell-1)/2\rfloor\) exchanges of successors. Applying this on the three colours produces involutions \(J_1,J_2,J_3\) in at most \(d\) exchanges. Let \(c\) count components of the four-colour graph and let \(s\) be the binary rank of its bicoloured circuit rows on the \(4m\) black-labelled edges. The first Betti number summed over components is \(2m+c-s\). Indeed the graph has \(2m\) vertices and the return circuits are the attaching relators.

An exchange in one colour affects only the three colour pairs containing it. In each it splits one old row into two whose binary sum is the old row, or merges two into their sum. To see this with fixed columns, a row for colours \(i,j\) has the same set of black site indices on both colours, the cycle support of \(f_j^{-1}f_i\). Thus \(s\) drops by at most three. If the two edges belong to one component, deleting the first cannot disconnect it, because it belongs to a two-colour circuit. Deleting the second creates at most one additional component. If they belong to different components, neither deletion disconnects its component. Rewiring therefore raises the component count by at most one, and the reverse exchange gives the matching upper bound on the decrease. At the involutive endpoint the sum of the binary Betti numbers is at most \(b_0+4d\).

## Encoding the endpoint and the changes

At the endpoint contract the identity matching. The returns of \(J_i\) identify opposite directed traversals of every transposition and kill all fixed-site loops. The returns of \(J_j^{-1}J_i\) then go around the alternating two-colour circuits; on an alternating path the return retraces itself after the fixed-site steps are erased. Equivalently make one triangle at every site, pairing sides of colour \(i\) according to \(J_i\), leaving fixed sides on the boundary. Each corner link is a path or a circle. The triangle-centre graph and its alternating circuit relators therefore present exactly the groups of these compact surface components. Their total Euler genus is at most \(b_0+4d\): on a connected surface with boundary its binary first Betti number is the Euler genus plus the number of boundary circles minus one, and on a closed surface it equals the Euler genus.

Rooted triangle maps on these components have an exponential code apart from at most \((2e-1)!!\) choices, with \(e\le b_0+4d\) the total Euler genus and one choice at \(e=0\). Cap the boundaries by marked faces. In each resulting map choose a spanning tree and a disjoint dual spanning tree. Removing the dual-tree edges leaves a one-face map with exactly the Euler genus many edges outside the primal tree. Encode the rooted tree, the ordered positions of the loose ends in its corners, the pairings of these exceptional ends, and a sign per edge for twists. The dual-tree edges are recovered as noncrossing pairs on the one-face boundary. Side colours, root choices, identification of the triangle faces and caps, and the ordered list of component sizes all cost \(O(m)\) bits in total. Multiplying the exceptional-pair counts over the components is bounded by \((2e-1)!!\). Decoding supplies canonical sheet names without an \(m!\) charge.

For each of the three colours record a bitmap of all sites in its original cycles of length greater than two. Their total size is at most \(4d\), since \(\ell\le4\lfloor(\ell-1)/2\rfloor\) for every \(\ell\ge3\). Outside these sets the endpoint already gives the original permutations. Filling in the three permutations on the marked sites costs at most \((4d)!\) possibilities in total. This proves (2).

For the universal path, contract the \(p\)-triples and read \(q\) on the three residues as the three permutations \(Q_i\). Their combined cycle lengths are exactly those of \(q\). On the successful stock the resulting four-colour table is connected with \(b=0\). Choosing an origin in the reconstructed full circuit recovers all numerical names with at most \(3m\) choices, absorbed into \(C^m\). This proves (1). In particular any superexponential successful subfamily must have \(d(q)\log(d(q)+1)/m\) unbounded. The universal encoding allows cycles up to length nine, so this conclusion concerns how often the longer cycles occur.

For the universal encoding the frequency can also be read exactly. Before circuit repair, the original return permutation has (4N) three-cycles and (12N) transpositions. Let (j=m-12N) be the number of circuit mergers and (a) the number of distinct original transpositions enlarged by them. Each merger adds two sites to old cycles and introduces one fixed site. Thus the total number of sites on cycles of length at least three is (12N+2j+2a=m+j+2a). In particular it is at least (m) among (3m) sites. The sublinear-exception estimate alone cannot bound the universal injection. [Flag and merger construction](the-universal-two-rail-involution-path-in-the-mother-group.md#linear-cycle-rank-and-bounded-vertex-degrees-on-every-encoded-input)

[Check of the switch and endpoint rank identities](verify_nearly_involutive_path_returns.py)
