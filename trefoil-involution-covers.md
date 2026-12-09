# Covers of composite trefoils with local branching indices at most two

Fix a connected sum $J_m$ of $m\ge2$ trefoils of the same handedness. Its knot group is
\[
 G_m=\langle x,y_1,\ldots,y_m\mid xy_ix=y_ixy_i\ (1\le i\le m)\rangle,
\]
where the named meridian $x$ has infinite order. An arbitrary monodromy $\rho:G_m\to S_d$ need not factor through a finite-factor amalgam. The exact additional condition in this note is $\rho(x)^2=1$. Equivalently $x^2\in\ker\rho$, so the universal property of a quotient gives a unique factorization through
\[
 G_m/\langle\!\langle x^2\rangle\!\rangle
 =\langle x,y_1,\ldots,y_m\mid x^2=y_i^2=(xy_i)^3=1\rangle
 =W_m=S_3*_{C_2}\cdots*_{C_2}S_3.
\]
The conjugacy follows directly from the defining braid relation:
\[
 (xy_i)x(xy_i)^{-1}
 =xy_i x\,y_i^{-1}x^{-1}
 =y_i x y_i\,y_i^{-1}x^{-1}
 =y_i.
\]
This calculation takes place in the original knot group, before any order condition is imposed. Consequently $y_i^2=(xy_i)x^2(xy_i)^{-1}$, so all their squares are killed by the same normal closure. With both generators involutions the braid relation is equivalent to $(xy_i)^3=1$. The shared $C_2$ in $W_m$ is therefore a consequence of the imposed condition on the action, not a reason that arbitrary knot-group actions satisfy it. Conversely every action of $W_m$ pulls back to such a knot-group action.

On the sheets the actual permutation is $\rho(x)=(a_1\ b_1)\cdots(a_q\ b_q)$, with $s=d-2q$ fixed letters. Each two-cycle gives local branching index two and each fixed letter gives an unbranched sheet. If $q=0$, all meridian images are trivial, so a transitive action has degree one. For a counterexample outside the restriction, $\rho(x)=\rho(y_i)=(1\ 2\ 3)$ for every $i$ is a transitive degree-three action of $G_m$ but does not factor through $W_m$. Below, $x$ also denotes its image permutation when discussing its cycles.

Thus transitive actions of $W_m$ describe exactly connected covers branched along $J_m$ with all local indices at most two. Let $a_{i,j}$ count size-$j$ orbits of factor $i$, and put $A_j=\sum_i a_{i,j}$. The transitive $S_3$-sets have sizes $1,2,3,6$, one type for each size. On these four orbit types the distinguished meridian acts, respectively, as a fixed point, one transposition, a transposition with a fixed point, and three disjoint transpositions.

## Homeomorphism type

The total space is the connected sum of \(A_2\) copies of \(Y=\Sigma_2(\text{trefoil})\), the oriented double branched cover, and \(\beta\) copies of \(S^1\times S^2\), where
\[
          \beta=1-d+q+A_3+2A_6=1-d+(m+1)q-A_2-A_6 .
\]
The empty connected sum denotes \(S^3\). The single trefoil's degree-one and degree-three pieces give \(S^3\). For the latter, lift each ball of its two-bridge decomposition to a ball. Its degree-two piece is the lens space \(Y\), homeomorphic to \(L(3,1)\) up to orientation. The regular six-sheet action factors through the degree-two orbit via the normal alternating subgroup of \(S_3\). The intermediate degree-three cover of \(Y\) is unbranched, since at every point above the knot both maps to \(S^3\) have local index two. It is connected, hence universal since \(\pi_1(Y)=C_3\), and therefore has total space \(S^3\). [Three-sheet proof](sphere-vertex-deficit.md#the-manifolds-upstairs) · [Rolfsen, *Knots and Links*](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/rolfsen.pdf#page=325)

Cut along the \(m-1\) splitting spheres for the knot sum. Each meets the knot twice and lifts to \(d-q\) spheres, one per meridian cycle. The punctured components above summand \(i\) cap to \(a_{i,1}+a_{i,2}+a_{i,3}+a_{i,6}=d-q-a_{i,3}-2a_{i,6}\) single-trefoil covers, using balls covering trivial one-string tangles. The connected gluing graph thus has cycle rank \(\beta\) as in the first expression. The second follows from \(q=a_{i,2}+a_{i,3}+3a_{i,6}\). Gluing along a spanning tree gives the connected sum of the pieces, and every remaining pair of boundary spheres glued adds \(S^1\times S^2\) since the total space is oriented. Thus within this family the total space is \(S^3\) exactly when its first homology \((C_3)^{A_2}\oplus\mathbb Z^\beta\) vanishes.

On explicit permutation tables this homeomorphism classification takes \(O(md)\) operations. Check the involution and braid relations by scanning all letters for each colour. Check transitivity by traversing the graph on letters with the generator edges. Traversing the two-generator graph of \(x,y_i\) once for each \(i\) counts its orbits by size, and \(x\) supplies \(q\). The formula then returns the numbers of lens and \(S^1\times S^2\) summands, including the sphere test. This is linear in the number of table entries for these fixed-handed composite-trefoil covers.

## Trees and the possible degrees

Make a pair node for every two-cycle of \(x\) and a singleton node for every fixed letter. A size-three orbit of colour \(i\) gives a colour-\(i\) edge joining one pair and one singleton. A size-six orbit of that factor gives a colour-\(i\) node joined to three distinct pair nodes. Indeed the matchings of \(x,y_i\) in the regular action form an alternating six-cycle. Each pair and singleton is used at most once per colour. Missing colours at pairs and singletons represent size-two and size-one orbits, respectively. The incidence graph is connected by transitivity. It has \(q+s+A_6\) vertices and \(A_3+3A_6\) edges, so its cycle rank is exactly \(\beta\).

Consequently spheres are precisely the actions whose incidence graph is a tree with every colour present at every pair. Each size-three edge chooses which of the two paired letters is matched by \(y_i\) to the singleton. At a size-six node, each incident pair assigns its two letters bijectively to the other two pairs, specifying which letter of each will be matched by \(y_i\) across their common link in the six-cycle. These data determine \(y_i\), and every such choice gives a regular \(S_3\)-orbit. Tree isomorphisms preserving types and colours, together with independent renaming of the two letters in each pair, give exactly the isomorphisms of actions.

For \(q>0\), the possible sphere degrees with \(q\) transpositions are **exactly**
\[
       d=(m+1)q+1-h,\qquad 0\le h\le\lfloor(q-1)/2\rfloor.
\]
Here \(h=A_6\). The degree follows from \(A_2=\beta=0\). The incidence subgraph of pairs and size-six nodes is a forest with \(3h\) edges and \(q+h\) vertices, proving the upper bound on \(h\). Conversely, begin at a pair node. Take \(h\) successive steps that attach a size-six node to the current pair and two new pairs, using one new pair as the continuation. Take \(q-1-2h\) further steps in which a new singleton connects the current pair to one new pair. At each size-six node use the same colour at its three incident pairs, choosing one still available at the current pair. At each intermediate singleton use two distinct colours, with the first available at the current pair. Each next pair starts with just one used colour, so two colours suffice throughout this construction. At every pair, attach a new singleton leaf for each unused colour. This gives the required tree, including the cases with no steps of either kind.

Thus there are sphere actions with nonsaturated deficit, starting with \(q=3,h=1,d=3(m+1)\). For a \(k\)-vertex branch knot the deficit is \(kq\). For any connected action of the knot group the meridian length is at least \(\lceil(d-1)/(m+1)\rceil\), by the \(m+1\) conjugate generators. If \(q=\lceil(d-1)/(m+1)\rceil\ge2m+1\), the integer \(h=(m+1)q+1-d\) is at most \(m\) and fits the displayed range. Hence the minimum deficit among **all knot-branched sphere covers** in every such degree is \(k\lceil(d-1)/(m+1)\rceil\), achieved with local indices at most two. The stable minimum deficit divided by \(d\) is \(k/(m+1)\). This compares covers over this fixed branched locus. [General meridional lower bound and linear-size sphere triangulations](sphere-vertex-deficit.md)

## Counting all sphere actions over the fixed base

Mark \(q,s,h\) by \(z,t,u\), respectively. Write \(A,B,D\) for the unique formal series given recursively by
\[
       A=t(1+B)^{m-1},\qquad D=2A+uB^2,\qquad B=zD^{m-1}.
\]
Here \(A\) is a singleton reached via an edge of a prescribed colour. Each of its other \(m-1\) colours may have one child pair. \(B\) is a pair reached in a prescribed colour, with one of its two letters distinguished. In each of the other \(m-1\) colours a size-three edge chooses which parent letter is matched to a singleton child, giving \(2A\). Alternatively a size-six node connects to two child pairs: each of the parental letters is matched to a different child pair, both ordering those children and distinguishing the matched letter in each. Their two remaining letters are matched to each other. This gives \(uB^2\). The orientation of a pair reached from a singleton is fixed by the singleton's matched letter.

The series counting **actual subgroups** (one distinguished sheet) is therefore
\[
                  R=t(1+B)^m+zD^m .
\]
The first term roots at a fixed letter of \(x\), the second at a distinguished letter in a two-cycle. For the **ordinary projections** (conjugacy classes) put \(B_j=B(z^j,t^j,u^j)\). Their generating series is
\[
   U=t(1+B)^m+\frac z2\left(D^m+(uB_2)^m\right)
              -mAB+\frac{mu}{3}\left(B_3-B^3\right).
\]
The coefficients \([z^qt^su^h]R\) and \([z^qt^su^h]U\) give the respective counts in degree \(d=2q+s\). Both count the single trivial action as the term \(t\). Coefficients with \(u^0\) recover the saturated count. [Closed form in saturated degrees](sphere-vertex-deficit.md#counting-all-saturated-projections)

For \(q=1\), Baader and Kjuchukova established the maximum transposition degree \(m+2\) and exhibited a quotient attaining it. The relation to their permutation number and to standard Raney enumeration is detailed in the [discussion of earlier transposition quotients and tree enumerations](sphere-vertex-deficit.md#earlier-transposition-quotients-and-tree-enumerations).

For the ordinary formula apply tree dissymmetry. Types distinguish the endpoints of every tree edge, so no automorphism inverts an edge. The number of unrooted types is the number of vertex-rooted types minus the number of edge-rooted types. For example, the invariant centre gives the usual dissymmetry bijection; equivalently each automorphism group's quotient of its tree is a tree. The singleton-rooted term is \(t(1+B)^m\). A root at an unlabelled pair averages the two possible orderings of its letters under their interchange. A size-three incidence has no fixed choice under this interchange. At a size-six incidence the two oriented child branches must be equal, with fixed-term series \(uB_2\). Burnside therefore gives \(z(D^m+(uB_2)^m)/2\). A size-three edge root gives \(mAB\), which is subtracted.

It remains to compare a root at a size-six node with a root at one of its incidences. Temporarily cyclically order its three pair neighbours and in each pair distinguish the letter matched towards its next neighbour. Permuting the three labels cyclically preserves these choices. A transposition reverses the distinguished letter at all three positions. In a planted pair branch with one excluded colour the fixed series for reversal is \(F=z(uB_2)^{m-1}\). For a transposition on three branches its fixed series is \(B_2F\), since two exchanged branches must be mutual reversals and the third must itself be fixed. Burnside over all six permutations gives the node-rooted term \(mu(B^3+3B_2F+2B_3)/6\). With an incident edge distinguished, only the order-two subgroup fixing that position remains, giving \(mu(B^3+B_2F)/2\). Their difference is \(mu(B_3-B^3)/3\), as asserted. All colours represent fixed trefoil factors. The projections counted here are taken over this specified base.


Substituting $z=v^2,t=v,u=1$ counts by covering degree alone. The equation for $B$ becomes
\[
 B=v^2\bigl(2v(1+B)^{m-1}+B^2\bigr)^{m-1}.
\]
Its solution with $B(0)=0$ is algebraic and analytic near zero, since the derivative with respect to $B$ of the difference of the two sides is one at the origin. The finitely many substitutions $B(v^{2j},v^j,1)$, for $j=2,3$, appearing in $U$ preserve algebraicity and a positive convergence radius. Thus, for each fixed $m$, both the rooted and ordinary sphere counts are bounded by $C_m^d$ for some constant $C_m$. These are explicit algebraic generating functions for the entire family with local branching indices at most two, not only the saturated part.

When the branch knot is represented in a fixed triangulation with $N_m$ tetrahedra, the constructions give triangulations with $dN_m$ tetrahedra. Forgetting the projection loses at most a factor $12N_m$ in the ordinary count: an equivariant projection of connected oriented flag sets is determined by the image of one flag. No colours are then retained on the counted triangulations. This bounds an explicitly described family of sphere triangulations; it does not provide an exponential bound for all sphere triangulations.
