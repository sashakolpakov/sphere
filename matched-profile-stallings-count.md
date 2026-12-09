# Exact sphere count and factorial free-group count over the same four planar residues

Fix a split trefoil and unknot in a simplicial $S^3$ parent with the two link components in its edges. This parent is independent of $q$. It can have edge degrees at most nine and marked edges of degree nine by the [bounded-degree link construction](bounded-edge-retriangulation.md#a-smaller-fixed-quotient-and-preservation-of-a-knot). Consider degree $n=9q$ covers, $q\ge1$, with fixed cycle type on **every** native return: off the link it is the identity; on the trefoil it has $3q$ fixed points and $3q$ transpositions, and on the unknot it has $q+2$ fixed points and $4q-1$ transpositions. These are counts over the fixed oriented parent. A based cover counts an actual subgroup.

Every such connected cover is a closed manifold. Its fundamental group is $C_3^{*b}*F_r$, with $b,r\ge0$ and $b+r\le q$. Every one of those parameter pairs occurs. At fixed $b,r$ the unbased and the based counts both have logarithm
\[
                         r\log(q+1)+O(q)
\]
uniformly. All the $r=0$ terms admit the following exact count of based covers:
\[
 A_b(q)=
 \frac{9q(5q)!\,9^b}{(3q-2b)!\,b!\,(2b)!\,(q-b)!\,(q+2)!},
                       \qquad 0\le b\le q .
\]
Consequently the based sphere count over this parent is exactly $A_0(q)$, exponential in $q$, whereas the same profile contains $\exp(q\log q-O(q))$ covers with free group $F_q$. Summing the reciprocal homology weight $(q+1)^{-b_1(Y;\mathbb Q)}$ over the *entire* profile costs only $\exp(O(q))$. So does the reciprocal homomorphism weight for any finite group of order at least $q+1$.

After barycentric subdivision all four separate three-colour residue maps are identical across the profile up to colour-preserving isomorphism, complete component types and their multiplicities included. These are unmarked individual maps, without the common sheet identifications between them. The factorial distinction therefore persists after fixing all four planar constellations. We give the exact sphere count with the original projection retained; forgetting that projection costs only a bounded number of choices on unrooted face tables for this fixed parent, and does not change the factorial distinction.

## Source topology over the full profile

Killing all off-link meridians recovers the link exterior group, and both remaining meridian squares act trivially. The trefoil braid presentation gives the order-two orbifold group $S_3$, with a meridian a transposition. The split unknot gives $C_2$, so the whole profile is precisely the specified part of the transitive actions of $S_3*C_2$. The transitive trefoil orbits have sizes $1,2,3,6$, one isomorphism type each. Their meridian fixed counts are respectively $1,0,1,0$. The possible capped total spaces are respectively $S^3$, a lens space with fundamental group $C_3$, $S^3$, $S^3$. For example the six-sheet cover is the universal ordinary triple cover of the two-sheet lens space. Every degree-one or degree-two unknot piece caps to a sphere. [Meridian presentation and local covers](trefoil-involution-covers.md#homeomorphism-type)

Cut along the sphere splitting the link. It lifts to $n$ ordinary spheres. The components over the two sides are the corresponding capped local covers minus balls. Their incidence graph has one vertex per local orbit and one edge for each sheet. Transitivity is connectedness of this graph. Gluing along a spanning tree forms the connected sum of all the capped pieces; each remaining edge adds an $S^2\times S^1$ summand. Writing $a,b,c,d$ for the numbers of $S_3$-orbits of sizes $1,2,3,6$, one has
\[
 a+c=3q,\qquad a+2b+3c+6d=9q,\qquad
 r=9q+1-(a+b+c+d)-(5q+1)=q-b-d.
\]
Thus $(a,c,d)=(3q-2b-3r,\,2b+3r,\,q-b-r)$. The $C_2$ side has $5q+1$ orbits, $q+2$ of size one and $4q-1$ of size two. This proves the asserted homeomorphism and group formulas whenever the data are realized.

## Matching coefficients

For the exact $r=0$ result the incidence graph must be a tree. On named sheets a factor with actual transitive counts $t_j$ and orbit histogram $h_j$ has $n!\prod_j (t_j/j)^{h_j}/h_j!$ actions. If the two lists have $h,w$ orbit vertices, with fixed individual port counts $d_i,e_j$ and $h+w=n+1$, the probability that an independent uniform matching of their $n$ sheet ports gives a tree is
\[
 \frac{(h-1)!(w-1)!\prod_i d_i\prod_j e_j}{n!}.
\]
Indeed the bipartite Prüfer tree formula with these degrees has denominator $\prod_i(d_i-1)!\prod_j(e_j-1)!$ and each tree admits $\prod_i d_i!\prod_j e_j!$ port assignments. Multiply the two labelled action counts by this probability and divide by $(n-1)!$ for the actual-subgroup count. On the $S_3$ side the four $t_j$ are $1,1,3,1$; on the involution side both are one. Substitution with $h=4q,w=5q+1$ yields the displayed $A_b(q)$. In particular $A_0(q)=9q(5q)!/((3q)!q!(q+2)!)$. [Tree identity with actual normalization](two-split-involution-count.md#local-paths-and-the-exact-coefficient)

For all $r$, suppress the size-two involution-orbit vertices to see its transpositions as edges on the $h=a+b+c+d=4q-r$ trefoil-orbit vertices; involution-fixed ports need no edges. Each vertex has at most six ports. Encode an unbased connected action by a rooted plane spanning tree on these vertices with its orbit types and local port numbers. The tree, port marks and local labelled models cost $\exp(O(q))$, since each local group action has bounded size. The $2r$ ends of the remaining transpositions can be paired at cost at most $(2r-1)!!$. Rooting the result costs at most $9q$. This gives the upper bound at every $b,r$. We use $(-1)!!=1$.

Conversely, take the indicated $h$ trefoil-orbit vertices, of total capacity $9q$. Each has at least one port, and $9q\ge2(h-1)$. Assign positive tree degrees bounded by these capacities summing to $2(h-1)$, then realize the degrees by a tree on those vertices (ordinary Prüfer codes). Fix its ports and use the $h-1$ paired transpositions along the tree. Among the remaining $9q-2(h-1)=q+2+2r$ ports install $r$ arbitrary disjoint transpositions, fixing the other $q+2$ letters. Loops or parallel edges in the orbit incidence graph are allowed; the paired letters themselves are distinct. There are
\[
 \frac{(q+2+2r)!}{(q+2)!\,2^r r!}\ \ge\ (q/2)^r
\]
choices for $r\le q$. An unbased output has only exponentially many preimages in this construction. Mark which of its transpositions belonged to the fixed spanning tree; a rooted isomorphism from that tree to the prescribed named template is determined by bounded-degree child permutations, up to at most $h$ root choices. Each at-most-six-sheet orbit has at most $6!$ choices of internal names. This bounds the entire inverse by $\exp(O(q))$. The two-sided logarithmic count follows. For a finite target the exact number of homomorphisms is $|\{z:z^3=1\}|^b |A|^r$, giving the stated reciprocal bound.

## What information the four maps retain

Over a vertex away from the link each lifted link is an unchanged copy. At a link vertex the incident link sphere is marked at two points. Every transitive covering of its open annulus is the unique degree-one or degree-two cyclic cover prescribed by the local meridian cycle, with lifted triangulation and orientation determined over the parent. The multiplicities are constant at every named vertex. The same statement for the links of edges follows from the edge cycle profile, and the links of faces and tetrahedra are fixed. Hence, after barycentrically subdividing each cover, its entire four-colour residue of each triple is fixed up to isomorphism: those triples are the dimension-coloured links of the corresponding face barycentres. For an old simplex that link is the join of its subdivided boundary with its subdivided old link, so the data just listed determine the entire map. The canonical five passports, the sixth cycle histogram, and the four complete individual triple maps all agree. Each cover gives exactly $9q$ times the parent tetrahedron count upstairs. Two projections from a given connected table to this fixed parent agreeing on one source flag agree everywhere, so forgetting the projection costs at most the fixed number of target flags; forgetting rank colours costs at most 24 when inverting the subdivision.

Thus the separation between exponential and factorial counts occurs at linear triangulation size, even after all these standalone charts are specified. Rational homology already detects the factorial family exhibited here. The estimate does not bound the global sphere count, and the example gives no factorial family of integral homology spheres.
