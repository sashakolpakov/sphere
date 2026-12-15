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

## The full fourth-level reduction to three positive families

For arbitrary internal permutations \(X,Y,Z,W\) put \(K=WZ\). As in the three-level calculation, require the 123 link on \(A\) and the global 013 link to be spheres. The same Euler counts apply with \(K\) in place of \(Z\): the 013 marginal has \(2b+1\) cycles of \(V\), \(c(X^{-1}Y^{-1})+c(K)\) cycles of \(T^{-1}R\), and \(c(S^{-1}X^{-1}K^{-1}Y^{-1})\) cycles of their return. This surface is connected since the 013 generators give the full cycle when one stays on the first block, and the parent generators are transitive. With \(P=X^{-1},D=X^{-1}Y^{-1},E=X^{-1}K^{-1}Y^{-1}\), its Euler test and the test on \(A\) are exactly \(P\) noncrossing and \(D\le E\) noncrossing. Therefore, before testing the remaining relators, the data consist of the same \(C_bF_b\) triples as at level three and **one arbitrary new permutation** \(Z\). Explicitly \(Y=D^{-1}P, K=P^{-1}DE^{-1}P\) and \(W=KZ^{-1}\).

Under these two required link conditions, the exact fundamental group of the vertex-truncated output is
\[
  \langle c_1,\dots,c_b\mid \mathcal W(Z),\ \mathcal W(ZY),\ \mathcal W(ZK^{-1})\rangle,
\]
where \(\mathcal W\) lists one positive word for each permutation cycle. To prove this, collapse the simply connected 013 link in the dual spine. It contains all chambers and all non-2 edges. With the remaining edges oriented consistently, the 02,12,23 polygons now read the cycle words of \(R,TV,T\), respectively. Write the surviving generators in the four layers as \(a_i,b_i,c_i,d_i\). The \(X\) and \(XS\) cycle words kill all the \(a_i\), since their two positive word families present the one-vertex surface group of genus \((b+1-c(X)-c(XS))/2=0\). The 02 squares give \(b_i=a_i^{-1}=1\) and \(d_i=c_i^{-1}\). The 23 words at levels 3 and 4 therefore become \(\mathcal W(Z)\) and \(\mathcal W(W^{-1})\), the latter by inverting the relators. The 12 cycles on levels 2 and 3 read \(B_i,C_{Zi},B_{YZi},\ldots\). Erasing the \(B\) letters gives \(\mathcal W(ZY)\). The level-4 12 words repeat the level-4 23 words. This proves the presentation and the exact criterion that its group be trivial.

## A factorial family at the fourth level

Now take \((X,Y,Z,W)=(S^{-1},Y,Z,Y^{-1}Z^{-1})\) with \(Y\) any fixed noncrossing permutation in order \(S\) and \(Z\) arbitrary. Here the whole fourth-level group can be evaluated. Write \(\mathcal W(U)\) for the positive cycle words of a permutation. The vertex-truncated fundamental group is
\[
                 \langle c_1,\ldots,c_b\mid \mathcal W(Z),\mathcal W(ZY)\rangle .
\]
In particular, for \(Y=1\), all \(b!\) choices give closed manifolds. Their groups are free of rank \(b-c(Z)\), so exactly the identity gives a sphere. A single fixed pair of shore trees therefore supports at least \(b!/b\) inequivalent named triangulations of closed manifolds on \(8b\) tetrahedra.

Indeed \(P=S, E=S, D=SY^{-1}\) pass both link tests because \(Y\) is noncrossing. In this case \(K=Y^{-1}\), so the third positive family coincides with the second.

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

The full fourth-level counts below include choices outside the explicit factorial subfamily. The closed-manifold column requires all four vertex-link families to be spherical. The positive presentation then distinguishes spheres among them. The native recognition and residual group tests are independent. The verifier supports both, including a full native replay with `--native-four`.

| Fibre size | All four-block transports | Closed-manifold transports | Sphere transports | Named sphere covers |
|---:|---:|---:|---:|---:|
| 2 | 16 | 11 | 10 | 10 |
| 3 | 1,296 | 270 | 208 | 76 |
| 4 | 331,776 | 10,277 | 6,386 | 1,692 |

For reproducibility, after passing the \(P,D,E\) tests the remaining local two-level links are planar exactly when \((Y,Z)\) and \((Z,W)\) are planar on each orbit. The \(A,B\) link is also planar: since \(X=P^{-1},Y=D^{-1}P\), its rotations give the three cycle counts of the noncrossing pair \(P,D\) relative to their separate orbit components. One can see this directly by drawing the noncrossing blocks of \(P\) above the original cyclically ordered sites, the blocks of \(D\) below, and joining the two copies of each site. The rotations reverse on opposite sides, and \(Y=D^{-1}P\) gives the face cycles. For the global 012 family put \(a=XS, j=YZ,h=Z^{-1}K,f=YKXS\). Its component count is \(o(a,j,h)\): implicit 02 matching pairs identify \(A_i\) with \(B_i\) and \(C_i\) with \(D_i\); the 12 move from \(B_i\) identifies the second pair at \(Zi\) with the first at \(i\). Its Euler test is
\[
                  c(a)+c(j)+c(W)+c(f)=2b+2o(a,j,h).
\]
The three bicoloured cycle counts are \(2b, c(a)+c(j)+c(W), c(f)\), respectively. These tests enumerate exactly the closed sector.

Multiplying two independent length-two noncrossing-chain counts already disagrees with the full census: at \(b=2\) it predicts nine versus ten, and at \(b=3\) it predicts 144 versus 208. The fourth level first permits these additional solutions as well as the factorial family of closed-manifold triangulations. A count growing faster than every fixed exponential in \(Lb\) would require enough of the additional permutations to pass the three-family test.

## How much can change along a longer path?

For any successful length \(L\), the neighbouring permutations satisfy
\[
              \sum_{i=1}^{L-1}|\sigma_{i+1}\sigma_i|\le3(b-1).
\]
The 013 and 012 link families are degree-\(b\) branched covers of their corresponding two-sphere links in the path quotient. The quotient links are connected plane surfaces because their two rotations come from the two alternating matchings of the quotient path (normalizing a different one of its rows merely reflects the map). Their branch points correspond to bicoloured return cycles. Over a point in the interior of a face connecting two colours the cover is ordinary. At a bicoloured vertex its ramification is the transposition index of the first return around the base circuit. Thus for a union of sphere surfaces upstairs the sum of these indices at all branch points is \(2b-2o\le 2b-2\), where \(o\) is the number of connected components. Equivalently this identity follows by subtracting the lifted face counts in the Euler formula.

The 03 circuits in the 013 family contribute \(|\sigma_{i+1}\sigma_i|\) on each odd-starting pair of levels, since the permutation after two steps is an inverse product up to conjugation. This family already spends \(b-1\) at the distinguished 13 cycle at level 1. The 12 circuits of the 012 family contribute the same indices on the even-starting pairs. Summing the two budgets proves the inequality. Thus making the quotient longer at *fixed* fibre size gives only polynomial growth in the length: encode \(\sigma_1\) and at most \(3(b-1)\) transpositions with their level indices, recovering the rest successively. At growing fibre size the bound leaves the distribution and cancellation of these changes open.
