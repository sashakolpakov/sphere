# A moving bridge tuple with acyclic two-colour graphs

For every even $m\ge4$, one fixed six-plat of one fixed hyperbolic knot admits at least $8^{m-2}/2$ inequivalent degree-$d=26m+4$ covers from $S^3$ with the following properties. The monodromy is $S_d$, the lifted bridge surface has genus $m$, and **every pair of the three initial meridian involutions has an acyclic sheet graph**. In particular the component graph of the initial chart has first Betti number $m$. The whole braid restores the paired meridian tuple. Its two end layers change exactly $16(d-1)$ sheet entries in the box convention specified below.

The same change of chart works on the old matching family with surplus $t$. For $0\le t\le\lfloor(m-4)/4\rfloor$, this gives at least $t!/2$ degree-$26m+4-t$ covers of the same knot with component graph rank $m+t$ and source $\#^t(S^1\times S^2)$. The chart change explains how the gap between component rank and actual first Betti number can grow linearly. The proven sphere count comes from the path family. [Original covers, topology and counts](positive-genus-sphere-covers-of-one-fixed-hyperbolic-knot.md) · [Component graph and its fixed-box bound](counting-plat-covers-by-changes-of-the-meridian-tuple.md)

## Changing both tangle charts

Let $W$ be the original thirteen-row braid. Pair endpoints $1,2$, $3,4$, and $5,6$. Read braid letters from top to bottom, with positive Hurwitz action $(x,y)\mapsto(xyx,x)$ on involutions. Set
$$
                        P=(\sigma_3\sigma_4)^3 .
$$
This is the full twist on the third, fourth and fifth endpoints. On $(b,b,c)$ it acts by conjugation of each entry by the product $b^2c=c$. Explicitly the three successive positive $\sigma_3\sigma_4$ pairs give
$$
 (b,b,c)\longmapsto(b,bcb,b)\longmapsto(c,b,b)\longmapsto(cbc,cbc,c).
$$
Thus $P$ and $P^{-1}$ both exchange the old triple $(A,B,C)$ and the new one $(A,B',C)$, where $B'=CBC$, on the paired six-tuples.

The homeomorphism of the punctured bridge sphere representing $P$ extends over the trivial three-string tangle. With its strings in bridge position near three disjoint boundary arcs, surround endpoints $3,4,5$ by a boundary disk that contains the entire second bridge arc and crosses the third bridge arc once. Push the disk just past the bridge strings while keeping its rim fixed. The resulting properly embedded disk misses the first two strings and meets the third transversely once. Take a product neighbourhood of this disk in which the part of the third string is the interval through its centre. Rotating the disk slices through one full turn gives a disk twist fixing that interval whose boundary map is $P$, choosing the sign of the rotation accordingly. Its inverse also extends.

Now take the plat read as $P,W,P^{-1}$. From the new paired tuple the three stages give the old tuple, the same old tuple, and the new tuple in turn. The disk twist and its inverse identify the end tangle pairs with those for $W$. Extending the corresponding changes of coordinates over the two balls identifies the bridge presentations as pairs, including their bridge spheres. Therefore the knot remains the original hyperbolic knot, and pulling a cover through this pair homeomorphism preserves its completed source and lifted bridge genus. The old monodromy group is recovered from the new triple by $B=CB'C$. The transformation commutes with every simultaneous conjugation on the sheets and is involutive, so all original counts of inequivalent covers survive. [Original thirteen-row plat](positive-genus-sphere-covers-of-one-fixed-hyperbolic-knot.md) · [Purcell and Zupan, Lemma 3.2](https://arxiv.org/pdf/1512.03869#page=4)

## The three forests and the rank

In the original sheet graph there is an alternating $AB$ cycle of length eighteen at each module. Its vertices alternate between centres and joints. Every centre $p$ has an original $C$-leaf, which is identified with a sink joint precisely when $p$ is used as a source contact. Only sink joints receive such contacts. The extra tripod has its $B$-leaf welded to a designated sink's private $C$-leaf. Keep the tripod in this construction.

The original $A,C$ subgraph is a forest. Before the welds its nontrivial components in the modules are two-edge paths through the centres. Each intermodule weld joins the leaf end of a source path to the joint end of a sink path, with at most one weld per constituent path. The tripod contributes a separate two-edge $AC$ path because its welded tip is the $B$-leaf. The original $B,C$ subgraph is likewise a forest, with the welded tip extending one four-edge path to six. Conjugating the pair $B',C$ by $C$ gives $B,C$, so the second forest survives in the new chart.

Every module $B'$-edge has endpoints $C(p)$ and $C(Bp)$ for one centre $p$. If $p$ is not a used source, then $C(p)$ is a private leaf fixed by $A$, including the welded private sink leaf. Such a $B'$-edge cannot occur in an alternating $A,B'$ cycle. The additional $B'$-edge coming from the tripod likewise ends at its private $C$-leaf, which is fixed by $A$.

For a used source centre $p$, the surviving candidate edge joins the sink joint $C(p)$ to the source joint $Bp=C(Bp)$. Across its source end, $A$ leads to a source centre $q$. If $q$ is unused, its private leaf $C(q)$ is fixed by $B$, so $B'$ fixes $q$. If $q$ is used, $C(q)$ is a sink joint, $BC(q)$ is a sink centre, and $CBC(q)$ is a private sink leaf fixed by $A$. In either case the alternating walk stops. This excludes every $A,B'$ cycle, including doubled edges.

Write $\Gamma'$ for the sheet graph of the new triple. It is connected since the group generated by the triple is unchanged. Each involution contributes $9m+1$ transposition edges, so $\operatorname{rank}\pi_1(\Gamma')=3(9m+1)-d+1=m+t$, including $t=0$. In the component graph $J$ the nodes are the components of the $A,B'$ and $B',C$ graphs and the edges are the $B'$-orbits where they overlap. Each node space is a tree, and each overlap is a point or an interval. The connected graph of spaces therefore has $\pi_1(\Gamma')\cong\pi_1(J)$. This gives the asserted rank for the *incoming* tuple.

On this tuple any mixed box that fixes its two entries lifts on the completed bridge surface to a homeomorphism supported on disks and fixed on their rims, hence isotopic to the identity. Equal-pair boxes extend over a tangle handlebody. Thus a braid all of whose boxes fix this tuple would produce the genus-$(m+t)$ handlebody double. The whole-word construction above produces $S^3$ when $t=0$ even though $m$ is arbitrarily large. [Lift of a box on paths and annuli](positive-genus-sphere-covers-of-one-fixed-hyperbolic-knot.md)

## Exact extent of the tuple change

Count the sum of the Hamming distances of all six boundary permutations across each box. In each end layer count the six displayed single letters of $P$ or $P^{-1}$ separately. For either sign of a Hurwitz half twist on involutions $x,y$, the Hamming change in each of its two entries is $|\operatorname{supp}(xy)|$. Of the six positive steps displayed above two act on equal pairs. In each of the other four the product of the two current entries is conjugate to $bc$ or its inverse. This support size is the same with $b=B'$ as with $b=B$.

The old $BC$ paths have two, four or six edges, except for the isolated private $A$-leaf of the tripod. The product $BC$ is a full cycle on the vertices of each nontrivial path and fixes just that isolated sheet. Each end layer thus costs $8(d-1)$ changes. Every middle box fixes the old tuple, giving $16(d-1)$ in total. The verifier checks the three forests on all sheets, counts the nodes and edges of $J$, and replays both end layers independently. [Permutation verifier](verify_positive_genus_hyperbolic_plat.py)
