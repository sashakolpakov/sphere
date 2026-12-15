# A universal tree and four families of positive words for the sphere count

Write \(S_n\) for the number of unmarked \(n\)-tetrahedron triangulations of \(S^3\). Take the least prime \(p>24n+15\). Every input sphere can be encoded at this one size by a bipartite plane tree on \(p\) edges and a single permutation \(T\) of its edges. There are at most \(\exp(O(p))\) readings of an output that give an input. Write \(R,V^{-1}\) for the rotations of the two vertex classes. In the encoded trees **\(R,V\) already generate \(S_p\)**. Distinct \(T\)'s on one such tree give distinct named covers.

Let \(\mathcal W(A)\) denote one positive word per cycle of \(A\), listing the letters \(y_i\) in their order around the cycle. For a given tree, let \(L(R,V)\) count the \(T\)'s for which the following group is trivial:
\[
 \left\langle y_1,\ldots,y_p\ \middle|\
       \mathcal W(T),\quad\mathcal W(TV),\quad
       \mathcal W(TR^{-1}),\quad\mathcal W(TVR^{-1})
 \right\rangle .                                                     \tag{1}
\]
This is an ordinary presentation on \(p\) named letters. Each letter occurs exactly once in each of the four families, always with positive exponent. Taking the maximum over bipartite plane trees on \(p\) edges whose pair generates \(S_p\), one has
\[
          S_n\le \exp(O(p))\max L(R,V),\qquad
          \max L(R,V)\le48S_{2p}.
\]
In the lower-bound direction any prime sequence and any such trees suffice. In the other direction the stated choice of prime works for every \(n\). Consequently a superexponential sphere lower bound is equivalent to finding trees with \(\log L(R,V)/p\) unbounded. The number of trees and the loss in recovering unmarked inputs are both exponential. There is no division of \(L\) by \(p!\).

## Cutting to one tree

Use the first stage of the [connected planar pair construction](a-rigid-pair-and-one-free-permutation-for-the-sphere-count.md#splicing-the-two-returns-through-the-same-sheet). The rank-coloured flag subdivision has \(m=12n\) black sites, and \(R=f_2^{-1}f_0,\ V=f_3^{-1}f_1\) are fixed-point-free involutions. Its black map has one edge per black site joining its \(R\)-cycle to its \(V\)-cycle. Starting with its alternating polygons, perform the tree of shared-sheet substitutions and the extra digon if required, stopping before any melon insertion. This gives a connected black map after an even number \(r\le m/2\) of substitutions. There are \(m+r\) sites and still \(m/2\) cycles of each permutation. All these cycles have length at most five, at least one \(R\)-transposition survives, and there are no triple-parallel chamber pairs. All six pair returns have even sign.

Choose a spanning tree of the black map. Its number of complementary edges is
\[
                 k=(m+r)-m+1=r+1 .
\]
At the black chamber \(x\) for each such edge perform the following operation. Add a black chamber \(u\) and a white chamber \(z\). The black-to-white rows now have
\[
 f_0(u)=f_2(u)=z,\quad f_1(x)=f_3(x)=z,\quad
 f_1(u)=f_1^{\rm old}(x),\quad f_3(u)=f_3^{\rm old}(x).
\]
Every other old entry is retained. This is a proper \(02\)-dipole insertion. Its new black \(u\) and white \(z\) lie in different complementary \(13\) components, since \(x,z\) constitute a whole \(13\) component. Cancelling the \(02\) dipole restores the original matchings. Hence the operation preserves \(S^3\). [Proper dipoles, §2](https://link.springer.com/article/10.1007/s13163-022-00438-x)

On black sites \(R\) keeps all old arrows and fixes \(u\). In \(V\) the new letter \(u\) takes the former position of \(x\) in its cycle and \(x\) becomes a fixed point. Thus the old edge from the \(R\)-vertex to the \(V\)-vertex is cut into two pendant edges, one at either old endpoint. All of the chosen tree edges remain. The cuts use distinct old black sites and can be performed in any order. The resulting black map is a tree on
\[
                        s=m+2r+1\le24n+1
\]
edges, including the new leaves. All old nontrivial cycle lengths of both permutations survive. On the white shore each cut adds a one-edge component. Only the black shore is required to be a tree.

## Rigidity and the fixed imprimitive image

Place five colour-0 melons in a chain on the reserved \(R\)-transposition, bringing it to length seven. Place two colour-1 melons, no colour-2 melons, and \(F=p-s-7\) colour-3 melons. Here \(F\) is odd and exceeds five. Use distinct starting edges away from the interiors of other chains. Each insertion adds a leaf to the black map: it lengthens a cycle in one permutation and adds a fixed point in the other. The tree stays connected, \(R^{60}\) is a single 7-cycle, and \(R\) is odd. The transitive pair in prime degree is primitive. Jordan's theorem gives \(\langle R,V\rangle=S_p\). The total tetrahedron cost is \(2p<96n+60\). [Prime-cycle theorem](https://www.cambridge.org/core/journals/bulletin-of-the-australian-mathematical-society/article/primitive-permutation-groups-containing-a-cycle/BBF3021D8434AD2C0BB0D3D6CE637008)

There is also one fixed full flag image in each such degree. Write \(K=F_3\) for the index-24 kernel of the mother group's quotient to \(S_4\), and \(\chi_i\) for edge-\(i\) parity on its four-edge quotient graph. Each cut changes the matching sign vector by \(e_1+e_3\): identifying the two new letters with the same added index, each of rows 1 and 3 is its old row extended by one fixed index and precomposed with \((x\,u)\). The number \(k\) of cuts is odd. The final pads add \(e_0+e_3\), giving the fixed character \(\chi_0+\chi_1\). This accounts for the tree parity \(c(R)+c(V)=p+1\), which forces \(R,V\) to have the same sign in odd degree.

No cut creates a triple-parallel pair, since \(z\) meets each of \(u,x\) twice and \(u\) has only two old exits. Thus the four missing-colour counts in the completed graph are \(5,2,0,F\), all different. As in the [independence theorem](a-single-imprimitive-target-for-sphere-triangulations.md#independence-of-the-24-alternating-factors), the 24 projections of \([K,K]\) onto \(A_p\) have distinct kernels. Their image is \(A_p^{24}\). The \(S_4\)-orbit of \(\chi_0+\chi_1\) spans a two-dimensional character space: the even-weight vectors of \(\mathbb F_2^4\) modulo the all-ones relation. The quotient of the induced action by the alternating factors therefore has order \(24\cdot 2^2=96\). The full flag action of every encoded sphere is onto the inverse image of that fixed signed quotient in \(S_p^{24}\rtimes S_4\), of order \(96\,|A_p|^{24}\).

## Words and the counting inequalities

Label the white sites via colour 2. Then the four matchings are \((R,TV,1,T)\), where \(T\) is the only free permutation once \(R,V\) are fixed. To compute the fundamental group fill the \(02\) and \(13\) polygons first. Their intersection data form a graph with one vertex per polygon and one edge per chamber. Its black edges give precisely the encoded spanning tree. Collapse them to obtain the \(p\) generators corresponding to white chambers. Each remaining polygon alternates a colour from \(\{0,2\}\) with one from \(\{1,3\}\), crossing the surviving white edges in a single direction. Its word is a cycle from (1). These are all the remaining polygons of the dual spine. The resulting group is the fundamental group of the vertex-truncated triangulation, whose triviality is equivalent to \(S^3\). [Detailed positive-word derivation](positive-cycle-presentations-on-tree-shore-maps.md) · [Truncation and sphere recognition](mother-group-permutation-coordinates.md#the-exact-sphere-subset)

Two label choices at a fixed representative of the tree can identify two completions only through a permutation centralizing both rotations. The centralizer of \(S_p\) in its natural action is trivial. There are at most 24 colourings and two choices of shore on a connected unmarked sphere. This proves the upper comparison with \(48S_{2p}\).

For the converse, rooted plane trees are encoded by balanced parentheses on \(2p\) symbols and a choice of colour at the root. This bounds the unrooted template count by \(2\operatorname{Cat}_p\). To recover an input, contract the recognizable melon chains. Mark the new black \(u\) at every cotree cut with one bit per surviving black site. Its common \(02\) neighbour gives \(z\), whose common \(13\) neighbour gives \(x\). Restore the two exits at \(x\) and remove \(u,z\), independently for all marked cuts. The original shared-sheet substitutions cost \(\exp(O(n))\) inverse marks by the connected planar construction; the rank-coloured flags then recover the input. Together these facts prove the lower comparison. The choices certify an encoding of all input spheres, with a bounded loss on the logarithmic scale, without assuming any frequency of trivial groups in (1).

For the question of a thin gain, the first and fourth families alone present a closed surface group of genus \((p+1-c(T)-c(TVR^{-1}))/2\). Its genus-zero cases already give \(\operatorname{Cat}_p\) successful \(T\)'s per tree. The second and third families may kill the remaining surface group at positive genus. The outstanding estimate is a superexponential count of successful \(T\)'s after these attachments. [Surface presentation](positive-cycle-presentations-on-tree-shore-maps.md#two-closed-surfaces-in-the-presentation) · [Exact count when the star incidences agree](exact-sphere-transports-between-two-double-stars.md)

The [native verifier](verify_universal_tree_presentation.py) checks the matching substitutions, the sign character, the pure 7-cycle, and recovery of all original matchings from the marked cuts.

## Exact stock when the white shore must also be a tree

For any fixed black tree let the red degrees be \(d_1,\ldots,d_l\) and the blue degrees \(e_1,\ldots,e_b\), so \(l+b=p+1\). Among *all* \(p!\) permutations \(T\), exactly
\[
                 (l-1)!(b-1)!\prod_i d_i\prod_j e_j
\]
give a white tree. In particular a uniform \(T\) does so with probability at least \(1/(p\,2^{p-1})\). This count is before applying (1).

Indeed, the \(p\) red slots in the \(R\)-stars are individually named, as are the \(p\) blue slots in the \(V\)-stars. White edge \(Te\) connects the red slot \(Te\) to the named blue slot \(e\). Thus \(T\) is exactly a matching between the two sets of slots. For a fixed labelled bipartite tree of the prescribed degrees there are \(\prod_i d_i!\prod_j e_j!\) such matchings. The number of these trees is
\[
 \frac{(b-1)!(l-1)!}{\prod_i(d_i-1)!\prod_j(e_j-1)!}.
\]
For a short derivation give the \(ij\) edge of the complete bipartite graph weight \(x_i y_j\). The matrix-tree determinant is \((\prod_i x_i)(\prod_j y_j)(\sum_i x_i)^{b-1}(\sum_j y_j)^{l-1}\). To compute it, delete the last blue row and column and eliminate the red diagonal block \((\sum_j y_j)\operatorname{diag}(x)\). The remaining block is \((\sum_i x_i)(\operatorname{diag}(y')-y'y'^{\mathsf t}/\sum_j y_j)\), where \(y'\) omits the last blue variable. The rank-one determinant formula gives the stated polynomial. Extract the coefficient of the prescribed degrees and multiply by the slot factorials. Finally \((l-1)!(b-1)!/p!=1/[p\binom{p-1}{l-1}]\), which proves the probability estimate.

## A noncrossing partition and one free permutation

The [simultaneous tree construction](simultaneous-tree-shores-for-sphere-triangulations.md) proves that one can require **both** shore maps to be trees in the equivalence with unrestricted sphere growth, still at linear cost. Its prime-degree construction makes \(R\) odd and a power of \(R\) a single prime cycle fixing at least three sites. For those black templates every white tree counted by the slot formula above also has full symmetric rotation group. Indeed it is transitive, has prime degree, and has the very same \(R\) after normalizing colour 2. Thus at least \(p!/[p2^{p-1}]\) distinct completions have both rigid trees before imposing (1).

There is a version using only permutations of a standard cyclically ordered set. Put \(C=(1\,2\,\cdots\,p)\) and relabel the black tree so \(VR^{-1}=C\). This is possible because the tree has a single face. Then \(V=CR\) and \(c(R)+c(CR)=p+1\). Equivalently \(R\) is a noncrossing partition read in the order \(C^{-1}\). Conversely every such \(R\) gives a black tree: the face permutation is full, and there is one more vertex than edges. The white incidence graph is a tree precisely when \(RT R^{-1} C^{-1}T^{-1}\) is a full cycle, by the same vertex count and the white rotation pair. For a fixed such \(R\) with \(\langle R,C\rangle=S_p\), count the \(T\)'s satisfying that full-cycle requirement and
\[
 \langle y_1,\ldots,y_p\mid
       \mathcal W(T),\ \mathcal W(TCR),\ \mathcal W(TR^{-1}),\ \mathcal W(TC)\rangle=1.
\]
The maximum of this count has unbounded logarithm divided by \(p\) along a sequence of primes if and only if the original sphere count has unbounded logarithm per tetrahedron. The extra relabelling used to name \(C\) chooses a representative of the black template. Once \(R,C\) are fixed their joint centralizer is trivial. Actual positive-genus successes in these coordinates include [exponentially many distinct vertex bijections with both surface genera linear](extensive-surface-genus-in-successful-star-bijections.md).
