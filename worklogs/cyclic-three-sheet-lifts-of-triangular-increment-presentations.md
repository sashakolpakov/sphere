# A cyclic three-sheet lift with arbitrarily many increment generators

For each \(r\ge4\) coprime to three there are at least \(3^r/(3r)\) nonisomorphic named transitive four-row actions on \(24r\) sites whose six-word stabilizer quotient is \(C_3\). Each admits a canonical three-sheet refinement with trivial stabilizer quotient. This gives at least
\[
                  \frac{3^r}{(3r)(72r)\,48}
\]
unmarked spheres with \(144r\) tetrahedra. There are \(r\) distinct increment classes before their relations are imposed. The count comes from choosing a tree centre independently at each class.

We use the [six-word criterion and its 48 possible named readings](a-single-imprimitive-target-for-sphere-triangulations.md#counting-on-one-block-with-six-words). A connected four-row action \((x,y,z,1)\) on \(d\) sites gives \(2d\) tetrahedra. Its test uses first returns of \(x,y,z,xy^{-1},xz^{-1},yz^{-1}\) in the point stabilizer of the free group on the three row names. The counting direction requires only transitivity. Induction to the mother group gives its system of 24 flag blocks.

## Items, rows and cyclic orders

There are \(m=3r\) items \(v=(i,h)\), for \(i\in\mathbb Z/r\) and \(h\in\{0,1,2\}\). Define \(s\) by
\[
 s(i,0)=(i+1,1),\qquad s(i,1)=(i+1,2),\qquad s(i,2)=(i-2,0).
\]
It has \(r\) cycles of length three. Write \(A_i\) for the items with first coordinate \(i\). Let \(\beta\) list the blocks \(A_0,A_3,A_6,\ldots\) cyclically, listing second coordinates in the order \(1,2,0\) inside a block. Both the \(A_i\) and the \(sA_i\) are cyclic intervals. Indeed \(sA_i\) starts at the last item of \(A_{i-2}\) and continues with the first two items of \(A_{i+1}\). The map \(s:A_i\to sA_i\) preserves cyclic order. Choose one of the three two-edge trees on each \(A_i\). Write \(E\) for their union, so \(|E|=2r\). The edges of \(E\) are noncrossing in \(\beta\), as are those of \(sE\).

A column is one cycle of \(z\). There are columns \(P_v,Q_v\) for each item, one column \(U_C\) for each cycle \(C\) of \(s\), and a common column \(V\). Write \(U(v)\) for the column of the cycle through \(v\). Introduce the following disjoint packets of sites. Repeated occurrences of a column in a packet are distinct sites.

* For each item \(v\) introduce a four-site packet with column list \((P_v,U(v),Q_v,V)\). Within it \(x=(12)(34)\) and \(y=(23)(41)\).
* For each edge \(\{i,j\}\) of \(E\), here using \(i,j\) as item names, introduce a six-site packet with column list \((P_i,P_j,U(j),Q_{s(j)},Q_{s(i)},U(i))\). Within it \(y=(12)(34)(56)\) and \(x=(23)(45)(61)\). Either orientation of the edge gives the same construction by renaming its six sites.

This gives \(4m+6|E|=24r\) sites. For an edge with end \(i\), its three sites at that end lie in \(P_i,U(i),Q_{s(i)}\), using their indicated positions in the six-site list. For each item \(i\), order its incident edges by the order of their other ends starting just after \(i\) in \(\beta\). The corresponding order at \(s(i)\) in \(sE\) is identical, since the three items in the original block and their images have the same cyclic order.

In \(P_i\) and \(Q_{s(i)}\), take the four-site packet occurrence first and then the six-site occurrences in reverse incident-edge order. In \(U_C\) list the four-site occurrences in \(s\)-order. Immediately after the occurrence at \(i\), list its six-site occurrences in forward incident-edge order. In \(V\) take the order \(\beta\). These lists specify the permutation \(z\).

## The stabilizer presentation

First kill the returns for \(x,z,xz^{-1}\) and for \(y,z,yz^{-1}\). Each subsystem has unique transport between any two sites of the same component. To check this for \(x,z\), killing each \(z\)-cycle identifies its transports with those of one column vertex. The \(x\)-involutions with their square returns become undirected edges. For each \(U_C\) this graph has a multistar with leaves \(P_i\), \(i\in C\). The parallel edges of each bundle are consecutive around \(U_C\) and have reversed cyclic order around \(P_i\). Successive two-edge returns identify all edges of the bundle. The other component has the star from \(V\) to all \(Q_i\), together with the edges \(sE\) on those leaves. The specified rotations give the order of the star and of the noncrossing chords in the complementary polygon. For \(y,z\), each multistar instead joins \(U_C\) to \(Q_{s(i)}\), and the component at \(V\) has the edges \(E\) on its \(P_i\) leaves.

For a star with \(e\) added noncrossing chords there are \(e+1\) return regions. Each chord splits its containing region into two. The graph on the final regions, with one edge for each separating chord, is a tree. Collapse the star in the presentation. A leaf region now has one chord letter, and its return kills that letter. Successive leaves kill all chord letters, proving the unique-transport assertion.

The two subsystems share only the \(z\)-columns, each already with unique transports. Their union therefore gives the free group of a graph. Its vertices are the components on the \(x\) and \(y\) sides, and each column is an edge from its \(x\)-component to its \(y\)-component. Indeed, contract transports within each component and keep one change-of-side letter at each common column. The \(z\)-transports identify all changes of side at sites of a single column. There are no other shared generator edges. In particular the whole action is transitive. A spanning tree consists of \(V\), all the \(U_C\), and one \(P_i\) from each \(s\)-cycle. Choose the item with second coordinate zero for this last choice.

Use \(p_i,q_i\) for the letters of \(P_i,Q_i\), setting the tree letters to one. A mixed \(xy^{-1}\) return on either packet reads its column list with alternating exponents. It alternates the transports in the two components, changing sides at each site. The two readings are inverse up to cyclic starting point. A four-site packet gives \(p_i q_i=1\). A six-site packet gives
\[
             p_i p_j^{-1}q_{s(j)}^{-1}q_{s(i)}=1 .
\]
Thus with \(t_i=p_i^{-1}p_{s(i)}\) the six-site relations are precisely \(t_i=t_j\) on edges of \(E\). Changing from the remaining \(p_i\) to the \(t_i\) on one \(s\)-cycle imposes exactly the ordered product relation on its increments. One recovers the \(p_i\) successively from the item normalized to one.

Writing \(a_i\) for the common increment on \(A_i\), the complete presentation is
\[
       \langle a_i\ (i\in\mathbb Z/r)\mid a_i a_{i+1} a_{i+2}=1
                                  \ (i\in\mathbb Z/r)\rangle .
\]
Consecutive relations give \(a_i=a_{i+3}\) by cyclically starting both at \(a_{i+1}\) and cancelling. Thus all letters coincide. The resulting relation is \(a^3=1\), and sending every letter to \(1\in\mathbb Z/3\) is onto. This proves the full quotient is \(C_3\).

## The refinement and its inverse count

Assign a potential \(\lambda\) to every site by its column. Use \(0\) on \(U_C,V\), \(h\) on \(P_{(i,h)}\), and \(-h\) on \(Q_{(i,h)}\), in \(\mathbb Z/3\). Refine sites to \((v,k)\) with \(k\in\mathbb Z/3\). The \(x\) and \(z\) moves keep \(k\). The \(y\) move takes
\[
                    (v,k)\longmapsto (yv,k+\lambda(yv)-\lambda(v)).
\]
The \(x,z\) transports have zero voltage. The \(y,z\) transports have voltage equal to the difference of endpoint potentials, since the potential is constant along \(z\). Consequently the comparison letter at a column reads its potential, up to reversing the common change-of-side convention. Every increment reads the same generator of \(C_3\). The child is connected and its point stabilizer is the kernel of the parent stabilizer's quotient map.

Let \(J\) be the parent stabilizer and \(N\) the \(J\)-normal closure of its six-word returns. Each return belongs to \(N\). In the regular refinement on \(J/N\), its first-return exponent stays the same. Taking the return from every fibre yields its conjugates by representatives for \(J/N\). Their normal closure in \(N\) equals their original \(J\)-normal closure, hence all of \(N\). This proves the six-word condition for the child of degree \(72r\).

The \(x,y\)-orbits of sizes four and six identify the two sorts of packets. The sole \(z\)-cycle of length \(3r\) is \(V\). A \(U_C\) has at most nine sites and a \(P_i\) or \(Q_i\) at most three. In a four-site orbit the \(y\)-neighbour of its \(V\)-site lies in \(P_i\), the \(x\)-neighbour in \(Q_i\), and the opposite site in \(U(i)\). Starting at one of the \(3r\) entries of \(V\) fixes the item numbering. Each six-site orbit recovers its \(E\)-edge from the two \(P\)-sites joined by \(y\). This proves the parent count.

A named child has at most \(72r\) automorphisms, since the image of one site determines an automorphism of a transitive action. A canonical parent is obtained by taking orbits of a cyclic deck subgroup of order three, so there are at most \(72r\) possible named parents per child isomorphism type. Forgetting the four row colours and the shore costs at most a further factor of 48. This gives the bound in the introduction.

The [Python checker](verify_three_cycle_increment_lifts.py) constructs both actions, checks their transitivity and the two parent marginal cycle equalities, and verifies that every six-word return lifts with its original length. It also computes the abelianization dimensions modulo two and three directly from the full Schreier return matrices. The parent dimensions are \(0,1\), and the child dimensions are \(0,0\). The full group conclusions use the presentations above. The default checks take three centre patterns for each \(r=4,5,7,8\).
