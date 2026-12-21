# Two involutions in the four-permutation test of the flag mother

Use the notation and rightmost-first products of
[four permutations and a commutator equation](four-permutations-and-a-commutator-equation-in-the-flag-mother.md).
The letters A,B below are permutations of the **indices**, distinct from the role permutations there. Write k=2r+1. Consider the case where s and π are involutions, each with one fixed index. A plane pair is transitive and satisfies
\(c(X)+c(Y)+c(X^{-1}Y)=k+2\).

## Two fixed reflections and independent centralizers

On indices modulo k choose ℓ and write
\[
 N(i)=i+1,\qquad B(i)=-i,\qquad A(i)=ℓ-i,\qquad
 K=N^{(ℓ-1)/2},
\]
with division modulo k. Choose D commuting with A and E commuting with B.
Set
\[
 H=DK,\quad ρ=EK,\quad
 X=Bρ^{-1}B,\quad Y=AHA,\quad π=A,\quad s=XBX^{-1}.
\]
Require (H,ρ) plane.

Give the indices group labels b and a with
\[
 b_{A i}=b_i^{-1},\quad a_{B i}=a_i^{-1},
\]
and set b to the identity at the A-fixed index and a to the identity at the B-fixed index. The test requires that the only solution in any group to
\[
                  b_i a_i=b_{H i}a_{ρ i}                           \tag{P}
\]
is trivial. The binary test uses the additive group of the field of two elements. Even for this group the two fixed labels must vanish.

This is an exact parametrization up to simultaneous relabelling of the passing cases specified above. In particular it inherits the full lower transfer with at most 192 readings at 8k tetrahedra. A simultaneous relabelling between two displayed tuples respects both N and B, so is the identity for odd k.

To prove this first start with s,π,X,Y in the cited test. Write
\[
 O=sXs^{-1},\quad A=π,\quad B=X^{-1}sX,\quad
 ρ=X^{-1}O^{-1}X=BX^{-1}B,\quad H=AYA.
\]
The commutator condition is \(YX=Hρ^{-1}\), or equivalently
\[
 UV=AB,\qquad U=H^{-1}AH,\qquad V=ρ^{-1}Bρ.
\]
Indeed substituting Y and X gives \(UAB=V\).
The matching edges of s,π form one alternating path by transitivity and the two fixed points. Their product πs is a full cycle. Also \(s=BVB\), so \(N=πs=UB\). Each of U and B inverts AB, hence N commutes with AB. Thus \(AB=N^ℓ\), and naming indices along N starting at the B-fixed site gives exactly A,B above. Now \(U=NB\), \(V=UAB\). Direct substitution gives
\(KUK^{-1}=A\) and \(KVK^{-1}=B\). These say exactly that D,E commute with the indicated reflections. Conversely the displayed parametrization gives all these identities, including \(πs=N\), so s,π form the required path and are plane.

Conjugating \((O,XY)\) by \(X^{-1}\) gives \((ρ^{-1},Hρ^{-1})\), equivalent in both transitivity and plane equality to (H,ρ). The numerical equality for \((X,Y^{-1})\) follows by the same cycle counts since \(c(X)=c(ρ),c(Y)=c(H),c(XY)=c(Hρ^{-1})\). Its transitivity is forced even by binary rank. In fact a label u constant on X,Y components satisfies (3) of the cited test. To see this directly in the original two-letter equations put every auxiliary label v,z,w at i equal to \(u_i^{-1}\). All equations hold, and the elimination gives (3) without requiring transitivity in this direction. A nonconstant u can be normalized to vanish at the pin in the binary case.

For the actual word calculation set
\(b_i=T_i\) and \(a_i=L_{sXi}\) in (3) of that test. With its u pinned, all the b and a subject to the inversion rules and fixed labels are independent, since they give the differences along the path of π and s, with one orientation chosen arbitrarily on each edge. The identity \(Xρ=O^{-1}X\) gives
\(a_i a_{ρ i}^{-1}=b_i^{-1} b_{H i}\), precisely (P).

## A second factorization

Let \(C=ρH^{-1}\). Before imposing the two inversion rules, the solutions to (P) over any group are exactly
\[
 b_i=x_i^{-1}y_i,\qquad a_i=y_i^{-1}z_i,
 \qquad xH=x,\quad yC=y,\quad zρ=z.                             \tag{F}
\]
The three potential lists are unique up to common left multiplication. Indeed write \(d_i=b_i a_i\). The incidence graph of H and ρ has one edge i from its H cycle to its ρ cycle. Use rotations \(H^{-1}\) and ρ, so each alternating circuit runs forward on i, backward on ρ i, then forward on \(H^{-1}ρ i\). The product of the d labels on each circuit is trivial, since
\[
 d_i d_{ρ i}^{-1}=b_{H i} b_{ρ i}^{-1}.
\]
The right sides telescope. Hence \(d_i=x_i^{-1}z_i\) with x,z as in (F). To recall the combinatorial reason, assign the potentials on a spanning tree of the graph. The remaining edges connect the circuit list, since a cut of this list supported only on the tree would be an even subgraph of a tree. They number one less than the number of circuits by plane equality, so they form a tree there. Remove leaves in that second tree, using the circuit product to verify each remaining edge. Finally \(y_i=x_i b_i=z_i a_i^{-1}\) and (P) gives \(y_{H i}=y_{ρ i}\), proving (F). Substitution verifies the converse.

Binary rank forces both (A,H) and (B,ρ) transitive. For instance a constant-on-orbits a on (B,ρ) vanishing at the B-fixed site, with b zero, solves (P). In particular E=1 requires K full, since B inverts K and the number of K cycles is odd. Then the plane test gives \(|D|+|DK|=k-1\), where \(|X|=k-c(X)\). Thus D is a shortest prefix of \(K^{-1}\). As A inverts K and commutes with D, D is also a prefix of K, hence a noncrossing partial matching. There are only exponentially many possibilities. The argument with D and E interchanged gives the same bound for D=1.

## The case H full

Only binary rank is needed from here on. Let
\[
       F=CAC^{-1},\qquad J=AF,\qquad M=FB.
\]
Then the following hold.

1. A is a forest on the cycles of C. More precisely take these cycles as vertices and one edge per two-cycle of A. Write α for the resulting number of trees.
2. The orbits of A,F are exactly the vertex sets of these trees expanded to indices. In the component with the fixed site of A their two matchings form an alternating path, and on all other components alternating cycles. Hence \(c(J)=2α-1\).
3. The pair \((ρ,J^{-1})\) is transitive and plane, with
   \(ρJ=MρM^{-1}\). For fixed A,C,ρ there are at most k possibilities for B.

For (1), set x equal to zero in the additive version of (F) using H full. Then b=y is C-constant. The A rule and fixed site leave exactly \(α-1\) variables, where at first α denotes the component count. There are \(c(ρ)\) free variables z. At most \(r+1\) equations on these variables come from B. Triviality implies
\[
 α\le r+2-c(ρ)=c(C)-r,
\]
using \(c(C)+c(ρ)=k+1\). The reverse bound is just the vertex and edge count, and equality requires a forest, excluding loops and parallel edges.

For (2), the A-fixed site and its C-image are the two path ends. To see connectivity inside each tree, remove a leaf with a single site i, whose A mate is j. Choose a leaf away from the fixed site, when the latter is present. Unless the component is just one edge with no fixed site, j lies at a vertex with at least two sites. Write p and q for its predecessor and successor in C. After removing i,j, the old F edge to j from \(CAp\), the A edge from j to i and the F edge from i to q are replaced by a single F edge from \(CAp\) to q. If p was A-fixed, j was F-fixed, and q becomes F-fixed instead. This shortens the alternating walk without changing its connectedness. The one-edge case without fixed site and the isolated fixed site are immediate. Induction proves (2), since a product of the two matchings gives one cycle on the path and two cycles on each alternating circuit, including a doubled edge.

For (3), rearranging \(UV=AB\) and using \(C=ρH^{-1}\) gives
\[
                     BρB=CAHA=FρA,
                   \qquad MρM^{-1}=ρJ .
\]
Take a binary function f invariant under ρ and J. Put
\[
             b=f+fF,\qquad z=f+fM,\qquad a=b+z.
\]
Since \(fA=fF\), b is invariant under A and F, hence under C by (2). It vanishes at the A-fixed site. The identity for M makes z invariant under ρ. Finally \(a=fF+fFB\) is B-invariant and vanishes at the B-fixed site. Formula (F) with x zero gives (P), so rank forces b=a=0. Consequently f is invariant under F and M and therefore B. Transitivity of B,ρ forces f constant. This proves transitivity of ρ,J. Also
\[
 c(ρ)+c(J)+c(ρJ)=2c(ρ)+2α-1=k+2,
\]
which is the stated plane equality in the difference convention.

For fixed A,C,ρ the permutation B interchanges ρ and the known \(FρA\) by conjugation. The joint orbits of these last two permutations are permuted transitively by B since B,ρ are transitive. Thus there are one or two joint orbits of equal size, and odd k forces one. The image of a single index determines B by propagation. In particular if C is a near-perfect matching, then the count is exponential. In this case \(α=1\), so A and C form one path. Then \(J=(AC)^2\) is full, C inverts J, and AC is the unique square root of J. Naming along J leaves a noncrossing choice of ρ, at most k reflections C, and at most k choices of B.

## When H has several cycles

Again assume only binary rank. Keep the definitions of C,F,J,M and write
\[
 d=o(A,C),\quad p=o(A,F),\quad u=o(ρ,J),
\]
where o counts joint orbits. The graph of the A pairs on C cycles has cycle rank
\(w=r-c(C)+d\). The rotation defect of \((ρ,J^{-1})\) over all its components is
\[
 g=\frac{k+2u-2c(ρ)-c(J)}2.
\]
Indeed \(ρJ=MρM^{-1}\) still holds. This defect is a nonnegative integer by the permutation cycle inequality on each component. We have
\[
 \boxed{\quad u-1\le p-d\le w,\qquad
 w+g+\big((p-d)-(u-1)\big)=c(H)-1.\quad}                        \tag{G}
\]
In particular \(g\le c(H)-1\) and \(u\le c(H)\).

First, A,F each have a single fixed index, so their graph always consists of one alternating path (possibly an isolated site) and alternating circuits. This gives \(c(J)=2p-1\). Each orbit lies in one A,C orbit. For a binary function t constant on the A,F orbits, the function \(v=t+tC\) is A-invariant since \(CA=FC\), and it sums to zero around each C cycle. At the A-fixed index i it is zero because i and Ci are the two ends of the path. Therefore v is a binary cycle on the A pairs with vertices the C cycles, also when loops are present. The kernel of the map from t to v is precisely the A,C-invariant space. This gives \(p-d\le w\).

Next take f invariant under ρ,J and apply the preceding H-full construction of b,z,a. The resulting b is A,F-invariant. Asking that it be C-invariant costs at most \(p-d\) linear conditions on f. On that subspace all equations and both fixed-site requirements hold by (F) with x zero. As before, binary rank forces f constant. This proves \(u-1\le p-d\). Finally substitute \(c(J)=2p-1\) and \(c(C)+c(H)+c(ρ)=k+2\) to obtain the equality in (G). Thus the H-full result also follows by putting \(c(H)=1\). The bound of k choices for B does not require H full.

## Comparison with the matrix and commutator ranks

Let \(e_A(i)\) have value zero at the fixed point of A and opposite unit columns on the two ends of each A pair, using independent coordinates for the r pairs. Define \(e_B(i)\) similarly using r further coordinates. The matrix with columns
\[
         e_A(i)-e_A(Hi)+e_B(i)-e_B(ρ i)                              \tag{R}
\]
is the abelian test on the \(2r\) free letters b,a. Its columns sum to zero. After one column deletion the absolute determinant equals the absolute cofactor of the matrix in the four-permutation note. Indeed the change from pinned u values to oriented b,a values is the difference map of a tree, hence unimodular by leaf elimination, and the equations are precisely the same signed equations. Each of the two row blocks has rank r at a binary pass, in fact over any field by transitivity of A,H and B,ρ with the fixed sites pinned.

To compare with (5) of that note, its commutator, distinct from F here, is
\[
         Y^{-1}A Y A=A U=N^{ℓ-1}=K^2.
\]
The joint orbit counts for \((s,X)\) and \((π,Y)\) are both one. The first pair is conjugate via \(X^{-1}\) to \((B,X)\), hence via B to \((B,ρ^{-1})\), and the second via A to \((A,H)\). The two cycle intersection matrices have ranks \(c(ρ), c(H)\), respectively. For example for A,H, the singleton of A gives a unit row at one H cycle and the A pairs give the unsigned edge incidence rows of a connected graph. Propagating along a spanning tree gives full column rank even over the integers. Thus (5) is always an equality in this path case, with
\[
 β=c(K)-1,\qquad
 δ_1=(k-c(K))/2+1-c(ρ),\qquad
 δ_2=(k-c(K))/2+1-c(H),\qquad
 β+δ_1+δ_2=c(C)-1 .
\]
In contrast (G) uses a second permutation J and controls the number of its circuit pairs, including
\[
             d\le r+2-c(ρ)=δ_1+(c(K)+1)/2.
\]

## Two counts for the unrestricted number of cycles

Set \(h=c(H)-1\). For fixed \(k,h,p,c(ρ)\) the number of passing
actions is at most
\[
    \exp(O(k))\,k^{O(h)}
              \min\big\{(2p-3)!!,\ c(ρ)!\big\},                  \tag{D}
\]
where \((-1)!!=1\). This includes the binary test.
For \(H\) full one has \(p+c(ρ)=r+2\), so the smaller of these
two factorial costs is at most \(\exp(O(k)) k^{k/4}\).
More importantly, \(h+\min(p,c(ρ))=O(k/\log(2k))\)
suffices for an exponential bound.

We give the counting details. In any factorization \(XY=Z\)
on \(k\) names with
\[
                   |X|+|Y|\le |Z|+2j ,
\]
at most \(\exp(O(k)) k^{O(j)}\) choices of \(X\) occur for
a prescribed \(Z\). Indeed concatenate reduced transposition
lists and retain just those edges of a greedy spanning forest.
The forest has at least \(|Z|\) edges since its components are
preserved by \(Z\). At most \(2j\) deletions produce a shortest
factorization of a permutation \(Z'\) at transposition distance
at most \(2j\) from \(Z\). A deletion costs one transposition
by conjugating through the suffix. Thus \(X\) is within the same
distance of a shortest prefix of \(Z'\). The latter prefixes are
noncrossing on the cycles of \(Z'\), costing at most \(4^k\)
possibilities. Both balls have size \(k^{O(j)}\) for \(k\ge2\).

Next the joint type of \(ρ,J\) costs at most
\(\exp(O(k))k^{O(g)}\) choices. Use the bipartite rotation graph
with rotations \(ρ,J\), whose circuits read \(ρJ\). In each
component encode a rooted plane spanning tree with the slots for
remaining ends indicated at its corners, in linear bits. After
contracting the tree the remaining ends have a known cyclic order
\(L\). A matching \(T\) of them satisfies
\[
                   |T|+|T^{-1}L|=|L|+2g_i
\]
by the component cycle equality, since tree contraction preserves
the circuit count and \(g_i\) is its rotation defect. Apply the
preceding bound. With no remaining ends there is just one choice.
Ordering components, marking colours and indicating sizes costs
at most linear bits. The \(g_i\) add to \(g\le h\).

Fix these two permutations on a representative set of names.
Once \(A,F\) are known, \(C\) costs at most
\(\exp(O(k)) k^{O(h)}\) choices by
\[
            J=(ACA)C^{-1},\qquad
            2|C|-|J|=2(w+p-d)\le4h .
\]
Also \(H=C^{-1}ρ\). For each \(A,B,C,ρ\) there is at most one
tuple in the original normalized coordinates, by the prescribed
origin on \(N\).

One option is to give \(F\) directly. Its fixed index lies on
the path cycle of \(J\); the other \(2p-2\) cycles are exchanged
in pairs by \(F\), by the alternating circuit description.
Choose the path cycle and match the rest in \((2p-3)!!\) ways.
Since \(F\) inverts \(J\), the remaining offsets cost at most
the product of the positive lengths, hence an exponential factor.
Now \(A=JF\), and after specifying \(C\) we have at most \(k\)
choices of \(B\).

The second option is to give \(M\). This costs at most
\(\exp(O(k))c(ρ)!\) since it conjugates \(ρ\) to \(ρJ\).
We claim
\[
                       o(M,J)\le 1+2(p-d).                       \tag{E}
\]
Indeed any binary function fixed by \(A,C,B\) is constant.
Both fixed sites lie on the path of \(A,B\), so after subtracting
one common constant the function vanishes at both. Assigning it to
both \(a,b\) satisfies (P) by \(C=ρH^{-1}\), proving the claim
about functions. On the space of functions fixed by \(A,F,B\),
requiring \(C\)-invariance costs at most \(p-d\) dimensions.
Thus \(o(A,F,B)\le 1+p-d\). Adjoining \(F\) to \(M,J\) gives
the same group as \(A,F,B\). It inverts both generators and
therefore pairs or preserves their joint orbits, preserving
at least one since \(F\) has a fixed site. This proves (E).

One image of \(F\) per orbit in (E) now determines \(F\) by
propagation, since \(FM=M^{-1}F\) and \(FJ=J^{-1}F\).
This costs \(k^{1+2h}\) possibilities at most. It recovers
\(A=JF,\ B=FM\) and proves (D).

[Checks](verify_flag_path.py) compare the nonabelian equations and
the rank, orbit and length formulas.
