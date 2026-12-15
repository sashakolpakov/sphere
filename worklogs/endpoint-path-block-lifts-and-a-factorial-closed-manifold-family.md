# Two, three and four layers over an imprimitive path quotient

Use `L` blocks of `b` sites, with `b,L ≥ 2`. On block labels, \(R\) swaps consecutive pairs \((1,2),(3,4),\ldots\); \(V\) swaps \((2,3),(4,5),\ldots\). These swaps preserve the fibre position. Both fix their unmatched end blocks, except that \(V\) acts on block 1 by \(S=(1\,\cdots\,b)\). Set \(T=(\sigma_1,\ldots,\sigma_L)\) with each permutation acting within one block. Use black-to-white matchings \((R,TV,1,T)\) and compose from right to left. This gives actual imprimitive actions on \(Lb\) sites. The quotient action is transitive on the path. The rotations of the black tree act transitively upstairs.

Both shore graphs are trees for every one of the \((b!)^L\) choices. On black the unique marked hub has \(b\) arms of length \(L\). On white the conjugated blue rotation \(TVT^{-1}\) changes the bijections between consecutive levels, again producing \(b\) arms and one hub. For \(b\ge3\) any colour-preserving automorphism of the black map rotates its arms, and for \(b=2\) it can only reverse the path about its midpoint. Thus two tuples give the same named cover exactly when they differ by simultaneous conjugation by a power of \(S\). The further loss upon forgetting colours and shores is at most 48. [Two-tree dictionary](simultaneous-tree-shores-for-sphere-triangulations.md)

## Exact sphere counts for two and three blocks

Write \(C_b=\binom{2b}{b}/(b+1)\) and \(F_b=\binom{3b}{b}/(2b+1)\). **The exact successful transport counts are \(C_b^2\) for \(L=2\) and \(C_b F_b\) for \(L=3\)**. These are over all internal permutations with the stated base action. Dividing by at most \(b\) gives named counts; the small named counts below divide by the actual cyclic orbits. In particular the rates per site in these explicit growing families tend respectively to 4 and 3. Here the sizes are \(2b\) and \(3b\) sites and the tetrahedron counts are twice as large.

For three levels denote the internal permutations by \(X,Y,Z\), on sets \(A,B,C\) respectively. Eliminate the outer block \(C\) by dipoles. Colours 0 and 2 pair its black and white chambers with the same index. The complementary 13 circuit at black \(C_i\) also contains black \(B_i\); at white \(C_i\) the corresponding circuit index is \(Z^{-1}i\). Around each \(Z\)-cycle cancel all but the last of these 02 pairs. Each cancellation joins two distinct 13 circuits, since the chosen orbit edges form a forest, so it is a proper dipole. On the remaining pair in the orbit the colour-3 matching, originally \(Z\) on these sites, has first return equal to the identity. There are now three parallel edges 0,2,3, and its other exits go to the surviving \(B\) chambers. Cancel this proper three-dipole. Following each reconnected matching gives the following table on \(A\sqcup B\):
\[
 R_0=(A_i\ B_i)_{i=1}^b,\qquad V_0=(S,Z),\qquad T_0=(X,Y),\qquad
 (f_0,f_1,f_2,f_3)=(R_0,T_0 V_0,1,T_0).
\]
Here and below a pair of permutations in parentheses acting on different layers is their disjoint union. For example, colour 1 from \(B_i\) passes through the cancelled pair indexed by \(Zi\) and ends at white \(B_{YZi}\). The reduction preserves the represented space. The two-level family is the same reduced table with \(Z=1\). [Proper dipole criterion](two-planar-shore-maps-for-the-sphere-count.md)

Just two surfaces decide spherehood for this table. The 013 link is connected since its normalized generators are \(V_0\) and \(T_0^{-1}R_0\), the first cycling all of \(A\) and the second connecting every \(B\) site to \(A\). Include also the 123 link on \(A\), with permutations \(S,X^{-1}\). They intersect in exactly one 13 polygon, the disk on the \(S\)-cycle. If both surfaces are spheres their union is simply connected. It already contains every chamber and all graph edges except colour 2 on the \(B\) sites. Each missing edge lies once in its own 02 square on \(A_i,B_i\), whose three other edges are present. Adding each such edge and disk preserves simple connectivity. All remaining dual 2-cells can only quotient this group, so the [truncated-manifold criterion](mother-group-permutation-coordinates.md#the-exact-sphere-subset) gives \(S^3\). Conversely both surfaces are actual vertex links and must be spheres in any sphere output.

For a permutation \(U\) put \(|U|=b-c(U)\), the minimum number of transpositions needed for \(U\). Set
\[
 P=X^{-1},\qquad D=X^{-1}Y^{-1},\qquad E=X^{-1}Z^{-1}Y^{-1}.
\]
This is an invertible change of three variables. The \(A\)-link is spherical exactly when \(P\) is noncrossing in the cyclic order \(S\). For the 013 link the three bicolour circuit counts are \(1+c(Z), c(D), c(S^{-1}E)\). For instance the square of the alternating \(T_0^{-1}R_0\) returns on \(A\) by \(D\). Therefore its genus is zero exactly when
\[
               |D|+|ED^{-1}|+|S^{-1}E|=b-1.
\]
Equivalently the ordered points \(1,D,E,S\) lie on one minimal transposition path. Thus \(D,E\) are noncrossing with \(D\le E\) in the refinement order. There are \(F_b\) such pairs. Indeed, for each noncrossing \(E\), its refinements number \(\prod_{J\in E} C_{|J|}\). Decomposing the weighted noncrossing partitions at the block of their first point gives their generating function \(M(z)=\sum_{j\ge0} C_j(zM)^j=1+zM^3\), and coefficient extraction gives \(F_b\). For \(Z=1\) one has instead \(D=E\), giving \(C_b\) possibilities. The independent \(P\) contributes the other \(C_b\). [Full-cycle geodesics and noncrossing permutations](two-planar-permutation-maps-and-the-remaining-sphere-relators.md)

## A factorial family at the fourth level

Now take \((X,Y,Z,W)=(S^{-1},Y,Z,Y^{-1}Z^{-1})\) with \(Y\) any fixed noncrossing permutation in order \(S\) and \(Z\) arbitrary. Here the whole fourth-level group can be evaluated. Write \(\mathcal W(U)\) for the positive cycle words of a permutation. The vertex-truncated fundamental group is
\[
                 \langle c_1,\ldots,c_b\mid \mathcal W(Z),\mathcal W(ZY)\rangle .
\]
In particular, for \(Y=1\), all \(b!\) choices give closed manifolds. Their groups are free of rank \(b-c(Z)\), so exactly the identity gives a sphere. A single fixed pair of shore trees therefore supports at least \(b!/b\) inequivalent named triangulations of closed manifolds on \(8b\) tetrahedra.

For the group calculation label the four layers' generators \(a_i,b_i,c_i,d_i\). Use the four families \(T,TV,TR^{-1},TVR^{-1}\) of the [tree presentation](positive-cycle-presentations-on-tree-shore-maps.md). The \(A\) part of \(TV\) fixes its sites, killing all \(a_i\). The \(B\) part of \(T\) and the \(A,B\) part of \(TR^{-1}\) then give \(\mathcal W(Y),\mathcal W(YS^{-1})\) on \(b_i\). The ratio is a full cycle and the common surface has genus zero by noncrossing of \(Y\), hence all \(b_i\) die. The \(TVR^{-1}\) cycles are the quadrilaterals
\[
                       A_i,\ C_{Zi},\ D_{Y^{-1}i},\ B_i.
\]
Thus \(d_j=c_{ZYj}^{-1}\). In the \(C,D\) part of \(TR^{-1}\) every adjacent pair now cancels as \(c_i d_{Wi}=1\). The remaining \(T\) words give \(\mathcal W(Z)\) and, from the inverse \(d\)-letters, \(\mathcal W(ZY)\). The remaining \(TV\) words supply the same families or duplicates. This proves the presentation.

Gluing one polygon per \(Z\)-cycle to the oppositely oriented polygons for \(ZY\) gives one orientable surface per joint orbit of \(Y,Z\). Its vertex cycles are those of \(Z^{-1}ZY=Y\). The presentation identifies all those vertices to one vertex. Consequently its group is the free product of the orbit surface groups and a free group of rank \(c(Y)-o(Y,Z)\), where \(o\) counts joint orbits. It is trivial exactly when \(Z\) preserves each \(Y\)-cycle and restricts there to a noncrossing permutation in the inverse cyclic order. Thus on this entire fourth-layer slice the exact sphere count is \(\prod_{J\in Y} C_{|J|}\). The free rank measures exactly how many independent identifications remain from mixing different cycles.

To check the closed-manifold assertion at \(Y=1\), the 123 link on \(A\) is planar and the other 123 and 023 links are read on adjacent pairs. Their rotations are the neighbouring internal permutations; an identity rotation or a mutually inverse pair is planar on each orbit. In the global 013 link the \(V\)-circuits count \(2b+1\), the \(T^{-1}R\)-circuits count \(1+b\), and the 01 circuits number \(b\). The sum is \(4b+2\), giving a sphere since this link is connected. Finally the 012 components are indexed by cycles of \(Z\). Each component over a \(Z\)-cycle of length \(u\) has \(4u\) sheets, and its 02,12,01 circuit counts are \(2u,u+2,u\). Its Euler characteristic is two. Thus all links are spherical.

## Small counts

A named count below identifies simultaneous cyclic relabellings. The [verifier](verify_endpoint_path_block_lifts.py) checks every native tetrahedral gluing by Regina through \(b=4\) at two levels and \(b=3\) at three levels. At larger entries it counts the exact permutation criterion and its actual rotation orbits. It also tests manifoldness, spherehood and integral homology on the fourth-level slice at \(b\le4\).

| Fibre size \(b\) | Two levels, solutions | Two levels, named | Three levels, solutions | Three levels, named |
|---:|---:|---:|---:|---:|
| 2 | 4 | 4 | 6 | 6 |
| 3 | 25 | 11 | 60 | 24 |
| 4 | 196 | 60 | 770 | 218 |
| 5 | 1,764 | 356 | 11,466 | 2,298 |

For four levels, merely multiplying two independent length-two noncrossing-chain counts already disagrees with the full native census: at \(b=2\) it predicts nine and the actual count is ten; at \(b=3\) it predicts 144 and the actual count is 208. The fourth level first permits these additional solutions as well as the closed factorial slice. A count of sphere solutions growing faster than every fixed exponential in \(Lb\) would require additional cancellations beyond the independent Catalan or Fuss–Catalan counts proved here.

## How much can change along a longer path?

For any successful length \(L\), the neighbouring permutations satisfy
\[
              \sum_{i=1}^{L-1}|\sigma_{i+1}\sigma_i|\le3(b-1).
\]
The 013 and 012 link families are degree-\(b\) branched covers of their corresponding two-sphere links in the path quotient. The quotient links are connected plane surfaces because their two rotations come from the two alternating matchings of the quotient path (normalizing a different one of its rows merely reflects the map). Their branch points correspond to bicoloured return cycles. Over a point in the interior of a face connecting two colours the cover is ordinary. At a bicoloured vertex its ramification is the transposition index of the first return around the base circuit. Thus for a union of sphere surfaces upstairs the sum of these indices at all branch points is \(2b-2o\le 2b-2\), where \(o\) is the number of connected components. Equivalently this identity follows by subtracting the lifted face counts in the Euler formula.

The 03 circuits in the 013 family contribute \(|\sigma_{i+1}\sigma_i|\) on each odd-starting pair of levels, since the permutation after two steps is an inverse product up to conjugation. This family already spends \(b-1\) at the distinguished 13 cycle at level 1. The 12 circuits of the 012 family contribute the same indices on the even-starting pairs. Summing the two budgets proves the inequality. Thus making the quotient longer at *fixed* fibre size gives only polynomial growth in the length: encode \(\sigma_1\) and at most \(3(b-1)\) transpositions with their level indices, recovering the rest successively. At growing fibre size the bound leaves the distribution and cancellation of these changes open.
