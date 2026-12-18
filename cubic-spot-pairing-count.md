# Counting all cubic amalgam subgroups by pairing spots

Merged return circulations give \(\log\#\le (a/3)\log(a+1)+O(a\log\log(a+3))\) for all the zero-Betti subgroups over every field. With a strictly exponential prefactor, the characteristic-two four-sevenths theorem gives \(C^a(a+1)^{(3a+11b)/7}\) and \(C^a(a+1)^{3a/7}\) for all sphere-producing subgroups. The \(4a/9\) estimate below applies over every field, including rational homology spheres with two-torsion. [Merged three-ended ports](worklogs/linear-combinations-recover-four-coloured-polygon-ports.md#three-ended-ports-in-the-cubic-amalgam) · [Four-sevenths theorem](cubic-four-sevenths-minors.md)

Let $\Lambda=S_3*_{C_2}S_3$, let $p=rs$, and let $R_H$ be the normal closure in an actual torsion-free index-$6a$ subgroup $H$ of all its intersections with conjugates of $\langle p\rangle$. Put
$$
 \alpha=\frac59,\qquad \kappa=1-\alpha=\frac49.
$$
For every field $F$, the number of these actual subgroups satisfying $b_1(H/R_H;F)=0$ is at most
$$
                       C^a(a+1)^{\kappa a}.                 \tag{1}
$$
This includes every sphere subgroup $H=R_H$, without a normality, orientation-sector, square-support or connected-cut-surface hypothesis. At fixed sewn surface genus $g$, the sharper bound is $C^a(a+1)^{\kappa g}$. The five-ninths selection improves the previous spot-pairing coefficient $511/1024$ and the earlier graph coefficient $127/191$. [Matrix theorem and Baste–Rautenbach–Sau reduction](cubic-five-ninths-minors.md) The comparison from the original tetrahedron count to $a$ changes size by a constant factor, so (1) does not improve the original-size bound $C^N N^{181N/570}$.

More generally, for every integer $b\ge0$, the entire torsion-free subgroup class satisfies
$$
 \#\{H:b_1(H/R_H;F)\le b\}
 \le C^a(a+1)^{\kappa a+(1+\alpha)b}.                       \tag{2}
$$
The unrestricted ambient bound $C^a(a+1)^a$ may be used when it is smaller. In particular, for a finite field of order $q\ge(a+1)^{1+\alpha}$,
$$
 \sum_H |\operatorname{Hom}(H/R_H,(\mathbb F_q,+))|^{-1}
       \le C^a(a+1)^{\kappa a}.                            \tag{3}
$$
All constants can be chosen independently of the coefficient field. [Subgroup and compression dictionary](cubic-peripheral-amalgam.md) · [Earlier full bound](bounded-block-four-entry-minors.md)

## Compression bodies and three-ended ports

The action gives two systems of $a$ disjoint curves on a connected oriented surface $\Sigma$, with precisely three crossings on every curve. Compressing on opposite sides gives the compact orientable manifold $X_H$ with $\pi_1X_H=H/R_H$. Its two families of boundary components are the surfaces obtained by cutting and capping $\Sigma$ along the two systems. The first family is precisely the collection of capped ribbon maps $(r,s)$; the other is obtained by exchanging the systems. These assertions do not assume that either disk system is complete.

For a compact connected orientable 3-manifold, the sum of the genera of its boundary components is at most its first Betti number over any field: the image of boundary first homology has dimension half that of the boundary. Thus if $b_1(X_H;F)=0$, every cut component on either side is a sphere. In the general case choose the side whose cut surfaces have smaller total genus $q_0$, so $2q_0\le b$.

Write $c$ for the number of cut components on this side. Each component carries its connected cubic ribbon map, with one spot for each side of a cut curve and one arc for each segment of an opposite-system curve. Altogether there are $2a$ spots and $3a$ arcs. A spot is a port with three strand ends. Sewing opposite spots uses an orientation-reversing cyclic bijection, of which there are at most six if extra local conventions are forgotten. The arcs supply the local strand matching. Sewing completes the opposite curves, each with three crossings. Record one bit to identify the original first system if the two sides were exchanged. The reconstructed oriented surface with its two ordered systems then recovers the original permutations $r,s,t$.

Define $J$ to have these $c$ components as vertices and the $a$ sewn spot pairs as edges, including loops. It is connected and has cycle rank
$$
                         h=a-c+1\le a.
$$
Its first Betti number is also the free graph factor in the compression body built from the cut surfaces by attaching these 1-handles. The other factors are the fundamental groups of the cut surfaces. Killing those surface factors gives a surjection onto $\pi_1(J)$. Attach the 2-handles along the opposite curves. Their projected walks in $J$ therefore present a quotient of $\pi_1(X_H)$, so their circulations span a subspace of codimension at most $b$ in $H_1(J;F)$.

Choose a spanning tree of $J$ and use the cotree edges as cycle coordinates. Each row has at most three nonzero entries, since its port has exactly three raw crossings. Each column also has at most three, since every opposite curve has three crossings. Repetitions of one curve, with either sign, are allowed. The matrix has a nonsingular minor of order at least $(h-b)_+$, coming from the connected bipartite raw incidence graph of degree three on both sides. The [five-ninths theorem](cubic-five-ninths-minors.md) selects at least $\alpha((h-b)_+-1)$ rows and columns in an invertible triangular matrix with diagonal blocks of order at most five. The loss of one unit contributes only a polynomial factor, absorbed into $C^a$ in all displayed counts.

When $b=0$ the cut surfaces are spheres and sewing gives $g=a-c+1=h$. Capping the negative spherical boundaries gives a handlebody with graph $J$ as spine; the opposite curves give its usual Heegaard presentation. In this case their rank is exactly $g$.

## Recording and recovering the pairs

The rooted oriented maps on the cut surfaces, with total genus $q_0$ and total size $O(a)$, admit at most
$$
                             C^a(a+1)^{2q_0}
$$
records. A tree--cotree code leaves $2q_0$ edges outside both trees; pairing their ends costs at most $(a+1)^{2q_0}$, while the plane tree, slots and remaining noncrossing arcs cost exponentially. Ordering components and composing their sizes and genera also costs exponentially. Rooted representatives give fixed local names and orders to the ports. At genus zero this is the ordinary exponential plane-map count. [Tree--cotree code](reciprocal-torus-knot-count.md#one-torus-knot-factor)

Record a rooted plane spanning tree of $J$ and give its vertex maps in depth-first order. Select the ports used by the tree, the parent port at every nonroot vertex, and the ports of the retained cotree pairs. These choices cost $C^a$: port subsets cost exponentially in their total number, and the product of vertex sizes bounds the parent-port choices exponentially. The tree determines its own mates. Freely pair the cotree ports outside the retained rows; this costs at most $C^a(a+1)^{h-\alpha(h-b)_+}$. Store the bounded cyclic identifications at all ports.

First take characteristic zero. Recover the retained pairs by the [signed-port decoder](signed-port-count.md#encoding-port-pairings), as follows. Orient the final strand circuits. At each open port temporarily match opposite-directed ends belonging to the same circuit, leaving its absolute signed incidence. There are only three ends per port, so all these choices cost $C^a$, without recording circuit names. Vertex arcs, temporary pairs and installed true pairs leave paths between open ports. Their partner graph has maximum degree three.

In the last surviving diagonal block of order $j\le5$, the chosen circuits have no residual ends outside its $2j$ ports. Every partner-graph component on those ports balances the circuit incidences. If $D$ is the invertible block, this balance is $D^{\mathsf T}z=0$, where $z_i$ is the difference of the two port-membership indicators for its $i$th true edge. Invertibility forces $z=0$. Hence the two ports of each true pair lie in the same component, at distance at most $2j-1\le9$ in the partner graph.

Queue all open-port pairs at distance at most nine in deterministic order, and record whether each is a true pair. Gluing a three-ended pair changes only constantly many endpoint partnerships. Degree three and fixed radius imply only constantly many queue additions, including reappearances. Total queue length and bit cost are $O(a)$. After earlier gluings, each diagonal block's remaining rows remain independent on its old columns; retain an equally sized nonsingular column subset. The block argument still supplies a true candidate until no pair remains. Thus the decoder recovers all spot pairings.

The vertex programs need not have bounded size or degree: the decoder's degree bound concerns the graph of **open ports**, each of which has three ends. This distinction is what permits using entire cut surfaces without partitioning them. Rooting one of the $6a$ flags costs only a polynomial and recovers the actual subgroup, not merely its conjugacy class.

## Coefficient fields and the final bound

The same decoder works in every odd characteristic here. For $a>1$, a first-system curve and an opposite-system curve have at most two crossings: three would exhaust the degrees of both vertices of the connected cubic curve-incidence graph, making them a whole connected component and forcing $a=1$. Thus every integer matrix entry belongs to $\{-2,-1,0,1,2\}$. An entry zero in odd characteristic is already zero over the integers, so the temporary cancellations remain valid. The component-balance equation can be reduced to $F$; its solution $z_i\in\{-1,0,1\}$ then vanishes as an integer. The finitely many $a=1$ inputs are absorbed in the constant.

In characteristic two, pair any two ends of the same circuit at a port, without using their directions. There are zero or one unmatched ends per circuit according to its incidence modulo two. The current paths are now unoriented. A component has an even number of endpoints on every circuit, which gives the same equation over $F$ with $z_i$ the parity of its two port-membership indicators. Invertibility again forces both true mates into the same component. All coding and queue bounds are unchanged.

Consequently the count at fixed $h,q_0,b$ is at most
$$
 C^a(a+1)^{2q_0+h-\alpha(h-b)_+}.
$$
If $h>b$, its exponent is $2q_0+\kappa h+\alpha b\le\kappa a+(1+\alpha)b$. If $h\le b$, the exponent is at most $2b$, which is again at most $\kappa a+(1+\alpha)b$ when $b\le a$; for $b>a$ use the ambient bound. This proves (2), and the genus-specific and full zero-Betti bounds follow with $q_0=b=0$. Summing exact Betti strata with weight $q^{-b}$ proves (3); the number of strata is $O(a)$.

This is an evaluated upper count for the full normal-generation target, through its necessary homology condition. It remains superexponential. An exponential estimate must use additional information about the normal closure or a stronger recovery theorem.
