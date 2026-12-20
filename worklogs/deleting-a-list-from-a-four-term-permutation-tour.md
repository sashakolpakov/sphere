# Deleting a list from a four-term permutation tour

Consider the four-list form of the [two matching problem](paired-shortest-flags-and-minimal-positive-tours.md#reading-flags-on-uniform-blocks).
Take fixed permutations $K_0=1,K_1,K_2,K_3$ on $n$ names, jointly
transitive, with subscripts cyclic and
$$
     \sum_i |K_i^{-1}K_{i+1}|=2n-2,\qquad |P|=n-c(P).
$$
Vary $g$ and put $Q_i=gK_i$. Impose the positive products in
forward order around every cycle of each $Q_i$, with one letter
per name. In the estimates below a pass needs just full binary rank.

Write $c_i=c(Q_i)$, $v_i=o(Q_i,Q_{i+1})$, with $o$ denoting the
number of joint orbits. At corner $i$ use the following data.
$$
\begin{aligned}
 r_i&=o(K_i^{-1}K_{i-1},K_i^{-1}K_{i+1}),\\
 t_i&=o(Q_{i-1},Q_i,Q_{i+1}),\\
 e_i&=c_i-v_{i-1}-v_i+t_i,\qquad
 h_i=e_i+r_i-t_i .
\end{aligned}
$$
Then $e_i$ is exactly the rank lost by deleting list $i$. The number
of passes with $\min_i h_i\le h$ is at most $C^n h!$. In particular
the total number is at most
$$
            C^n \left(\min_i |K_i^{-1}K_{i+2}|\right)! .          \tag{1}
$$
The factorial uses either diagonal. The count applies even if the
group is only tested through the two-element quotient.

## All row dependencies

Make a graph with $v_i$ vertices of type $i$, the orbits of
$Q_i,Q_{i+1}$. Each $Q_i$ cycle joins its containing vertices of
types $i-1,i$. This graph is connected because the four edges at
one name form a square and all the $Q_i$ generate a transitive group.
The latter contains $Q_0^{-1}Q_i=K_i$. Each vertex gives a dependency
on the binary rows by summing both incident lists. These dependencies
have dimension $\sum v_i-1$ by connectivity. The cycle inequalities
$$
          c_i+c_{i+1}\le |K_i^{-1}K_{i+1}|+2v_i
$$
sum to $2\sum c_i\le 2n-2+2\sum v_i$. Full rank therefore forces
equality everywhere. In particular both rotations $Q_i,Q_{i+1}^{-1}$
give a plane incidence graph on every orbit, and there are no other
independent dependencies.

Restrict the dependency space to its coordinates at list $i$.
This is the cut space of the subgraph of the $c_i$ edges on
$v_{i-1}+v_i$ vertices. Its components are the $t_i$ orbits.
Thus its dimension is $v_{i-1}+v_i-t_i$, giving exactly $e_i$
independent rows of list $i$ modulo the other three lists.

## Opposite lists

Take $x$ constant on the $r_i$ parts. With
$s_j=x_{Q_i^{-1}j}-x_j$, the products in additive notation at
$i-1,i,i+1$ vanish. Indeed $x_{Q_i^{-1}Q_a j}=x_j$ at any of
these three indices $a$. The kernel of this assignment consists
precisely of the $t_i$ orbit constants. This proves
$$
                  0\le r_i-t_i\le e_{i+2}.                      \tag{2}
$$

For $j=i+2$, one sum per joint orbit of $Q_i,Q_j$ agrees on
the two lists. Hence $e_i\le c_i-o(Q_i,Q_j)$ and likewise at $j$.
The cycle inequality on this pair, without assuming equality, gives
$$
               h_i\le e_i+e_j\le |K_i^{-1}K_j| .                  \tag{3}
$$

## Recovering the registration

Fix $i$. Only the three lists around $i$ are used. Consider their
two plane pairs with common permutation $Q_i$. The graph on
$v_{i-1}+v_i$ vertices above has cycle rank $e_i$. Its edges give
the entire identification between the two recorded pairs, once
each shared cycle has a specified rotation offset.

Choose a spanning forest in this graph. Root each tree at a vertex
of type $i-1$ and record an ordered list of the rooted trees. At each
vertex record its connected plane pair up to naming. This costs a
linear number of bits in its orbit size by a rooted plane spanning
tree, counts of unused ends in corners and a noncrossing matching
of these ends in contour order. In these working coordinates every
incident $Q_i$ cycle has a definite slot. Mark the parent slot if
present and all slots outside the spanning forest. Visit the children
in the remaining slot order given by the code. The forest traversal,
sizes and marks take $O(n)$ bits. Match the omitted slots by a
bijection with $e_i!$ choices. For a shared cycle of length $d$
there are at most $d$ alignments respecting $Q_i$ in both copies.
The product of all these lengths is at most $2^n$. This recovers
the three permutations in working coordinates on each component.

Order the $t_i$ trees by the least original name on each. Both
$Q_i^{-1}Q_{i-1}$ and $Q_i^{-1}Q_{i+1}$ are known in the working
and the prescribed coordinates. Their $r_i$ joint orbits refine
these trees. Mark the least original name of each tree in the
working coordinates and give the ordered list of these names by
an $n$-bit subset in the original coordinates. This fixes one orbit
per tree by propagation. Match the remaining orbits with at most
$(r_i-t_i)!$ choices. On each, the image of one point fixes all
names, with at most $2^n$ choices in total by the product of orbit
sizes. Now $Q_i$ is known on the original names and $g=Q_iK_i^{-1}$.

The two factorials cost at most $h_i!$ in product. All other
data, including which corner was used, cost $O(n)$ bits. This
proves the count and (1).

[Checks of ranks, both diagonal estimates and the two orbit counts](verify_four_term_deletion.py)
