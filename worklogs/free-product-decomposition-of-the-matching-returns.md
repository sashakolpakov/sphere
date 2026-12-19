# A free product formula for every partial matching over the long return

In the [seven-block subgroup of the flag mother](seven-block-lifts-of-the-twisted-square.md) let $P^2=1$ on $n$ cosets, allowing fixed points. Take $K=hP$ full, $|h|+|P|=n-1$, and $w=k=K$. Write $G$ for the stabilizer modulo the based returns of a numerical solution $H$.

We give an exact reduction of the trivial-group test to smaller transitive actions of the **same** free product
$$
                 F=\langle u,j\mid j^2=1\rangle
$$
with three first-return words
$$
                  u,\quad j,\quad q=[juj,u]=j(uj)^2 j(uj)^{-2}.
$$
The last equality uses $[x,y]=xyx^{-1}y^{-1}$. Set
$$
     L=hH,\qquad U=PhP,\quad V=P,\quad J=P h^{-1} L h P,
     \qquad c=JV,\quad Q=[JUJ,U].
$$
Then $c^3=Q$. Compared with the [folded quotient calculation](folding-the-periodic-quotients-for-partial-matchings.md), our $U$ is its $b$, and $c,Q$ here are the inverses of its $c,Q$. On each orbit $D$ of $\langle U,J\rangle$ use $u\mapsto U$, $j\mapsto J$. Denote the point stabilizer in $F$ modulo all based first returns of $u,j,q$ by $R_D$.

## Three combinatorial tests

1. On each orbit of $\langle U,Q\rangle$ require equality in the permutation Euler bound for $(Q U,U^{-1})$. Call these orbits vertices. Within $D$ join two vertices for each pair of $Q$-cycles exchanged by $J$, one endpoint per cycle. This graph on $D$ is connected. Loops and multiple edges are allowed.
2. A $c$-cycle contains one or three $Q$-cycles. An invariant triple under $J$ uses a single invariant $Q$-cycle and one exchanged pair. Join its two incident $D$'s through a new vertex of degree two. Two triples exchanged by $J$ use three exchanged pairs. Join their three incident $D$'s through a new vertex of degree three. Require the resulting incidence graph on the $D$'s and new vertices to be a tree, counting every incidence.
3. Assign each degree-three vertex to one of its three neighbours $D$, selecting its corresponding edge within that $D$. Also select every edge arising from an exchanged pair of unmerged $c$-cycles. Require a choice for which the selected edges form a spanning tree within every $D$ on the vertices from test 1.

Let $s$ count the exchanged pairs of unmerged $c$-cycles.

**Theorem.** If any test fails then $G$ maps onto $\mathbb Z$. If all three pass, the full group is
$$
                 G\ \simeq\ \left(\mathop{*}_{D} R_D\right)
                             *\left(\mathop{*}_{i=1}^{s} C_3\right).       \tag{1}
$$
In particular triviality requires and suffices that the tests pass, $s=0$, and every $R_D$ be trivial. Finiteness allows at most one nontrivial factor and that factor must be finite. If every $c$-cycle is $J$-invariant then (1) holds with $s=0$ even without the tests when the incidence graph is a tree, by the direct path argument below.

## A presentation with three permutations

The equation in the seven blocks says that $HKH^{-1}$ conjugates $L$ to $P$. Keep the coefficient permutations unlabelled and give the $H$ arrows arbitrary group labels. The lifted equation therefore makes $L$ involutory and gives label one on every fixed site of $L$ by conjugacy to $P$. The same is true for $J$.

Conversely, with $L^2=1$ the permutation calculation works over any group of labels. With $a=h$, $S=PLh$, $d=S^{-1}U=c^{-1}$, the [two-bank calculation](an-arbitrary-parity-exchanging-matching-over-the-long-return.md) reads
$$
 (HKH^{-1})L=P(HKH^{-1})
   \ \Longleftrightarrow\ S a S^{-1}=d^2 a d
   \ \Longleftrightarrow\ d^3=[U,d^{-1}a d].
$$
Here $d^{-1}a d=JUJ$, giving exactly $(JV)^3=[JUJ,U]$. The labels of $H$ and $J$ determine each other by fixed permutations. Thus $G$ has the following presentation.

* Use the Schreier graph on the names with letters $U,V,J$. Impose first returns of each of those three letters. In particular an involution step has inverse label on reversal and trivial label at a fixed site.
* Equate the two paths for $(JV)^3$ and $J W$ at each name, with $W=(UJ)^2 J (UJ)^{-2}$.
* Choose a spanning tree and set its arrows to one.

Indeed $UV=Ph$ is full and $|U|+|V|=n-1$. Erasing one arrow of each $U,V$ cycle leaves a spanning tree, and their first-return relations set the remaining arrows of these two letters to one. This recovers the original presentation exactly. More generally changing tree just changes the paths used to base words.

## Why a spanning-tree assignment is necessary

Assume $G$ has zero rational first homology. Tests 1 and 2 follow from the [folded quotient](folding-the-periodic-quotients-for-partial-matchings.md). Conjugating its orbit partition by $J$ gives our vertices, with the same edges as unordered pairs. Recall the quotient with one potential per vertex, one fixed to one in each $D$. Its oriented edge values are potential differences in additive notation, zero on invariant $Q$-cycles.

Write $t_0,t_1$ for the numbers of new vertices of degrees two and three. There are $e=t_0+3t_1+s$ edges in test 1. Euler equality gives $e+1$ vertices, and test 2 gives $1+t_0+2t_1$ orbits $D$. Hence there are exactly $t_1+s$ potential variables. The rows in the quotient are

* three times the edge difference at each unmerged exchanged pair,
* a signed sum of the three incident edge differences at each degree-three vertex.

The square matrix must have nonzero determinant. Expand multilinearly, picking one edge from each sum. A nonzero term is a reduced incidence matrix invertible over the rationals, up to nonzero row factors. This is precisely test 3. Thus if any of the tests fails, the finitely generated group $G$ has positive rational rank and maps onto $\mathbb Z$.

## Killing the first returns of $Q$ inside $G$

Assume the tests pass. In the presentation above, $J,W$ are involutions with trivial fixed-site labels, since $W$ is conjugate to $J$. For two such involutions the joint graph, omitting fixed loops, consists of paths and alternating circuits. The product has one cycle on a path and two on a circuit. The return word on a path reduces freely. On a circuit the two return words agree up to conjugacy and inversion. Apply this to $Q=JW$. Thus we only have to kill one word per edge in test 1.

These words are already trivial on the edges at degree-two joins. Indeed on a $J$-invariant $c$-cycle, $J,V$ form a path. Since $Q=c^3$ as labelled paths, every constituent $Q$ return is trivial there. At a degree-three join the three incident words agree up to conjugacy and inversion. On one of the two merged cycles a first return of $Q$ walks once around the entire $c$-cycle, from any of the three constituents.

We use the following consequence of test 1 within one vertex. If every $Q$ return there except possibly one is trivial, so is that last one. In fact use the permutations $A=QU$ and $B=U^{-1}$ with their induced labels. All their first returns are trivial since $QU=(JUJ)U(JUJ)^{-1}$. In their connected bipartite incidence graph put potentials along each $A$ and $B$ cycle by integrating these labels. The changes of potentials between the two descriptions of a name give edge labels. The products around the walks of $AB=Q$ are precisely the $Q$ returns up to conjugacy, by telescoping. Set tree edges to one by choosing the integration constants at the graph vertices. By Euler equality the remaining edges form a tree on the $AB$ walks. Indeed if they failed to connect, a nonempty cut of walks would give an even subgraph of the first spanning tree by adding the boundary walks modulo two. The full walk adjacency graph is connected by transitivity. Root the second tree at the exceptional walk. Elimination at its leaves kills all remaining letters, proving the claim.

At each degree-three join direct the incidence from the assigned orbit towards the join and from it to the other two orbits. Process the orbits in this partial order, possible since the incidences lie in a tree. When processing $D$, every edge outside its selected tree has trivial word, either by the path argument or from a previous orbit. Remove leaves of the selected tree. At a leaf all $Q$ returns except the one on its incident tree edge are known to be trivial, so the preceding claim kills it. This proves triviality on the whole selected tree. It also transmits triviality across each outgoing join, completing the induction.

## Splitting after the eliminations

We can now impose the first returns of $Q$ as redundant relations. Introduce $W$ as a separate letter with the two defining equations
$$
           W=(UJ)^2J(UJ)^{-2},\qquad W=VJVJV.
$$
Their equality is exactly the original equation after cancelling $J$. Impose the first returns of $W$ as well, automatic by conjugacy. Separate the presentation into two lists of connected Schreier graphs.

* On the $U,J,W$ side each component $D$ gives precisely $R_D$ on eliminating $W$.
* On the $V,J,W$ side eliminate $W$ using the other equation. A $J,V$ path has trivial group. An alternating circuit has one generator, its circuit word. If its two $c$-cycles have length $l$, a first return of $Q$ is the circuit word raised to $3/\gcd(3,l)$, up to conjugacy and inversion. The factor is therefore trivial for an exchanged pair of triples and $C_3$ for an exchanged unmerged pair.

The common graphs use exactly $J,W$ and their first returns together with those of $Q=JW$. Every connected common graph has trivial group by the path and circuit calculation. Its incidence between the two lists is exactly one edge per $J$-orbit of $Q$-cycles. Thus the incidence graph is the tree of test 2 with an extra leaf for each unmerged $J$-orbit of $c$-cycles. Choose spanning trees in all common graphs and extend their union to a spanning tree within each member of both lists. The resulting union is a spanning tree globally, by the incidence tree. Every common arrow then has label one by the common relations. The remaining generators and relations of distinct members are disjoint, proving (1).

When every $c$-cycle is invariant, the argument killing $Q$ returns uses only the $J,V$ paths. In this case the last splitting applies directly under test 2 alone.

[Independent finite-target check](verify_matching_free_product.py). For the 1,243 numerical inputs of degrees two through eight at a prescribed long cycle, the 215 graph-test failures had rank deficiency modulo 1009. On the 1,028 passing the graph tests, the numbers of homomorphisms into $S_3$ computed from the original rows and from the free product agreed, including 61 inputs with a degree-three join. These comparisons check the calculation. The group isomorphism follows from the eliminations above.
