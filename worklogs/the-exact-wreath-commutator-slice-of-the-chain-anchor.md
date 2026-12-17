# The exact wreath-product commutator slice of a symmetric chain anchor

Let \(k\ge2\), \(d=3k-1\). Take the \(k\) packets \((a_i,b_i,c_i)\), \(0\le i<k\), with \(c_{k-1}\) missing. Put
\[
 A=\prod_i(c_{i-1},a_i,b_i),\qquad C=\prod_i(a_i,b_i,c_i),
 \qquad B=AC ,
\]
omitting the missing \(c_{-1},c_{k-1}\). Products act right to left. The retained matchings \(I,A,B\) form a connected planar anchor and already generate \(S_d\). [Anchor and symmetric-generation proof](face-tree-packets-for-every-natural-symmetric-pair.md#sharpness-after-optimizing-the-ranking)

Take every \(h\) commuting with \(C\), and use the fourth matching \(X=AhA^{-1}h^{-1}\). There are exactly \(2\cdot3^{k-1}(k-1)!\) distinct candidates and exactly
\[
                              2k-1
\]
of them are spheres. Explicitly, the passing \(h\)'s are the identity and the following \(2(k-1)\) choices. Reverse the order of the first \(t\) regular packets, rotate each of those packets forward by one or each backward by one, and fix every other site. Here \(1\le t\le k-1\). This is an exact contribution from a specified subset of the fixed-pair conjugate sum.

## Native group and permutation length for arbitrary packet phases

Write \(h\) as a packet permutation \(\pi\in S_{k-1}\), a rotation \(\phi_i\in\{0,+1,-1\}\) on each regular source packet, and a possible final flip. The indicated group size is the centralizer order. If two commutators coincide, the ratio of the two \(h\)'s commutes with \(A\) and \(C\), hence with \(S_d\), proving distinctness.

Use the native cycle-word presentation with the three permutations \(X,A^{-1}X,B^{-1}X\). One may invert all three permutations in the usual row convention by simultaneously inverting the letters and reversing each relator. Conjugate the sheet names by \(h^{-1}\). The three positive rows are now the cycles of
\[
                      K=h^{-1}AhA^{-1},\quad A^{-1},\quad B^{-1}.
\]
Use the site names also for generators. The fixed \(B^{-1}\) rows give \(a_0=1\), \(b_{k-1}=1\), and \(a_{i+1}b_ic_i=1\). The \(A^{-1}\) row at packet \(i\) is \(a_ic_{i-1}b_i=1\) with the missing letter omitted. Thus on setting \(z_i=c_i,\ z_{-1}=1\), all fixed rows reduce exactly to
\[
             a_i=z_{i-1}^{-1},\qquad b_i=1,\qquad c_i=z_i.
\]
Indeed \(b_0=1\), and \(b_i=1\) gives \(a_{i+1}=c_i^{-1}\) and then \(b_{i+1}=1\). The terminal singleton is redundant. The entire remaining group has \(k-1\) generators with the cyclic words of \(K\) under this substitution. [Native sphere criterion](one-colour-sphere-switch-action.md)

Give each \(K\)-cycle a vertex, and each \(z_i\) an oriented edge from the vertex containing \(a_{i+1}\) to the one containing \(c_i\). The abelianized matrix is the transpose of its edge-vertex incidence matrix. Thus its free cokernel has rank the cycle rank of this graph, including loops and parallel circuits. If that rank vanishes, remove a leaf and its unique edge letter by that leaf's relator. Induction kills every letter in the full group. Consequently spherehood is equivalent to the graph being a forest.

Put \(p=\prod_{i<k-1}(c_i\ a_{i+1})\) and \(L=pA=\prod_i(a_i\ b_i)\). The forest criterion is
\[
        c(K)=c(Kp)+(k-1), \qquad W=hKph^{-1}=A hLh^{-1},
\]
where \(c\) is cycle count. Indeed the \(k-1\) transpositions of \(p\) all join different cycles exactly in the forest case. One can equivalently start with \(W\) and require that the transpositions of \(p'=hph^{-1}\) all split cycles. This holds precisely when they pair sites of the same \(W\)-cycle with noncrossing pairs in its cyclic order.

On each target regular packet the conjugate \(hLh^{-1}\) joins \(a_i,b_i\) at phase zero, \(b_i,c_i\) at phase \(+1\), and \(c_i,a_i\) at phase \(-1\), using the phase of \(\pi^{-1}(i)\). The last transposition is always \((a_{k-1},b_{k-1})\). If \(t\) of the regular phases are nonzero, the \(k-t\) internal transpositions each split their own \(A\)-cycle. Each remaining transposition joins the portions on two sides of a distinct edge \(i,i+1\) of the chain of \(A\)-cycles. These edges form a forest, so all \(t\) steps join. Hence \(c(W)=2k-2t\), and the signed forest test is equivalent to the one equality
\[
                             |K|=2t ,
\]
with \(|\cdot|\) the transposition length.

## A disk calculation classifying every passing \(h\)

Give each regular target packet the input and output ports \(h(a_i),h(c_i)\) from its source packet \(i\). Connect output \(h(c_i)\) to the next input \(h(a_{i+1})\) by the true matching \(p'\). The packet order starts at the unmatched input \(h(a_0)\) and ends at the input to the two-site packet. The last flip must be zero, since \(W\) fixes \(b_{k-1}\) and that site cannot participate in a split if used as the last input.

Draw each \(W\)-cycle as the boundary of its own disk. For a passing \(h\), the true matching edges are disjoint chords in those disks. A zero-phase packet \(j\) has ports \(a_j,c_j\) and \(W(b_j)=b_j\). Its input is in the disk on its left and its output is in the disk on its right. More explicitly, index the sites by their \(A\)-vertices before the internal splits. The zero-phase transposition at \(j\) cuts off the singleton \(b_j\). Nonzero transpositions join the surviving cycles at adjacent \(A\)-vertices \(j,j+1\). Thus every maximal run \(s,\ldots,e\) of nonzero target phases is inside the disk of \(A\)-vertices \(s,\ldots,e+1\), and different runs are separated by one-way zero packets. Consecutive zero packets have the intervening two-site disk \((c_{j-1},a_j)\). At the initial endpoint a possible missing \(c_{-1}\) makes \(a_0\) a singleton when packet zero has phase zero. Every packet must be visited and the path ends in the final disk. Therefore the zero packets are visited in increasing order, and a noninitial run is traversed from the incoming port \(c_{s-1}\) to \(a_{e+1}\).

The boundary between these two ports consists of two rails. In numerical order toward \(a_{e+1}\), each positive-phase packet on one rail has the adjacent ports **output, input**, and each negative-phase packet on the other rail also has adjacent ports **output, input**. Here are the arrows giving this directly:
\[
\begin{array}{c|ccc|cc}
 & W(a_i)&W(b_i)&W(c_i)&\mathrm{input}&\mathrm{output}\\ \hline
 +1 & b_i & a_{i+1}&c_{i-1}&b_i&a_i\\
 -1 & a_{i+1}&c_{i-1}&b_i&c_i&b_i .
\end{array}
\]
At \(i=0\) replace a missing right-hand side \(c_{-1}\) by \(a_0\). At a left end with \(s>0\), \(W(c_{s-1})=a_s\); at the right end \(W(a_{e+1})=c_e\). Thus the same two rails meet on the left when \(s=0\).

Join the adjacent input and output within each nonzero packet by its boundary segment. Together with the actual matching chords this gives a simple oriented path in the disk traversing each such segment from input to output. A simple path from boundary \(P\) to boundary \(Q\) visits its marked contacts on either boundary arc \(P\)-to-\(Q\) in that arc's order. Indeed a prefix ending at a later contact and a suffix starting at an earlier one would connect alternating boundary points by disjoint paths. One may push the unmarked parts of boundary segments slightly inward before applying this observation.

For an entered run both rails are oriented numerically toward the exit, so the path would visit output before input in each packet. This excludes every noninitial run. In an initial run the path starts at the unmatched input of one of its packets. Along its rail from the start toward the exit, every packet further to the right is again wrongly oriented. On the other boundary arc, after passing the left end, every packet on the opposite rail is wrongly oriented. Hence there are no packets on the opposite rail, and the start is the rightmost one on its own rail. The boundary-order rule on the remaining arc forces the packet order to be strictly decreasing. This gives precisely a single sign on a reversed initial run. Conversely, for either sign in that order, all true chords of the run connect consecutive selected contacts on the boundary arc from the starting input around the left end to the exit. They can be drawn disjointly there. The remaining zero packets use the isolated two-site disks in order. This verifies every listed solution.

The [verifier](verify_chain_wreath_commutators.py) independently tests the group dictionary, transposition length, and forest on every centralizer element through \(k=6\). It includes a direct check of the four-colour triangulation using Regina through \(k=4\).
