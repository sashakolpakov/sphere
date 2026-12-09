# The manifold group as common gradients on two plane graphs

Use the fan graph $G$ and path graph $G'$ of [the common-tree identity](native-homology-as-a-signed-common-tree-count.md), with the actual planar rotation of $G$. This applies before any opposite-cycle normalization. For an oriented connected graph $T$ and an arbitrary group $F$ define $\operatorname{Grad}_F(T)$ to be the set of edge labellings $g_e$ of the form $p_u^{-1}p_v$ on every directed edge $u\to v$. Fixing one vertex potential to the identity makes these potentials unique. The definition concerns a set of labellings; it requires no assumption that pointwise products of gradients are gradients.

Orient a path edge named $(Q,i)$ of $G'$ from $w_{i-1}$ to $w_i$. Orient the corresponding edge of the dual $G^*$ so a positive traversal about the primal vertex $v_i$ contributes its label, and the traversal about $v_0$ contributes its inverse. For loops distinguish the two sides of the oriented band. Use the common orientation of the spherical surface for all facial walks.

For every group $F$ there is a bijection

~~~
Hom(π₁(M), F)  ↔  Grad_F(G') ∩ Grad_F(G*)   in F^E.
~~~

In particular the three-sphere condition for a contracted orientable manifold chart is equivalent to having only the identity common gradient for every group. For the reverse implication one can take $F=\pi_1(M)$ itself and use its identity representation; no finite detection theorem is needed.

## Keeping the native relator order

Take $g_0=1$, $g_1=\tau$, $g_2=\sigma$, $g_3=\gamma$ on black dart names, and use $v(x),w(x)$ for the 02,13 returns at black $x$. A white dart named $x$ has row $v(x)$, column $w(\tau^{-1}x)$. Contract one edge of the native two-vertex graph of 13 generators; its root generator $z_{w_*}$ equals one. Traverse a 02 row from white $x$ across colour 0 to black $x$, then across colour 2 to white $\sigma x$. With white giving the negative crossing and black the positive crossing, its cyclic relator is

~~~
product of h_x in σ order,   h_x = z_(w(τ⁻¹x))⁻¹ z_(w(x)).
~~~

One can choose these orientations of the row traversals and generator edges simultaneously in the bipartite native presentation. Include all vertex relators, including the redundant one. The inputs to this presentation are precisely the opposite meridian systems of the crystallization. Replacing the words just by their exponent vectors would lose their cyclic order.

On a $\tau$-orbit write $h_i=h_{x_i}$ in the marked order. Ordinary group cancellation gives $h_1h_2\cdots h_{l-1}=z_{w_0}^{-1}z_{w_{l-1}}$, so $h_0=h_{l-1}^{-1}\cdots h_1^{-1}$. This identity holds in every group and uses no commutations. For $l=1$ it makes $h_0$ the identity.

To see the exact fan rotation, take the native connected bipartite map with one edge $x$ from its $\sigma$ vertex to its $\tau$ vertex, with rotations $\sigma$ and $\tau^{-1}$ respectively. Its face cycles count $c(\sigma\tau^{-1})$, giving Euler characteristic two by the 012 residue equation; transitivity follows from that residue. Contract one distinguished edge $x_0$ at every $\tau$ vertex. The contracted edges are a forest since each polygon vertex has just one chosen edge. This yields the same fan graph $G$, retaining its plane rotation. At $v_i$, $i>0$, the remaining half-edge for $x_i$ retains its old position in $\sigma$ order and contributes $h_i$. At $v_0$ the old $x_0$ position is replaced in order by $x_{l-1},\ldots,x_1$ around the contracted polygon vertex, contributing precisely $h_{l-1}^{-1}\cdots h_1^{-1}$. This also works when several of the $v_i$ denote the same vertex, since the half-edge positions remain distinct.

The $02$ relators are therefore exactly the oriented vertex products of these labels on the embedded $G$. They are the facial relations of $G^*$ with the specified edge orientations. A labelling of any connected cellular sphere map satisfies all facial relations precisely when it is a gradient: develop the potential from one fixed vertex along paths, using the trivial fundamental group after filling the faces to prove path independence. This proves the displayed bijection because the labels $h_i$ were already the gradients of the unique rooted $G'$ potentials. A nontrivial representation has a nonidentity common gradient, as connectivity of $G'$ recovers the normalized generators from all its edge differences.

## What changes when the group is abelian

For additive scalars this compares two ordinary cut spaces. A circle integral about each vertex of $G$ gives the signed incidence product of the common-tree formula. Integral triviality forces a unit cofactor; the signed common-tree examples show that this can involve cancellation even in a torsion-free contracted sphere.

The equivalence for arbitrary groups is a precise extra constraint from simple connectivity. It tests one *specified* edge correspondence, including its directions and plane rotations. It supplies no bound on how many edge correspondences pass all the tests and no simultaneous identification of tree edges from markings alone.

## Independent audit

Root checked the group-word order independently. The two-vertex Heegaard spine has one edge per 13 return; collapsing a chosen spine edge sets its generator to one. A 02 meridian crosses these edges with alternating white-negative and black-positive signs, so starting at white x gives exactly h_x and then h_(sigma x). Root also checked the simultaneous star-edge contractions in the bipartite map: one chosen edge per polygon vertex is a forest, and its tau^(-1) rotation inserts the remaining half-edges at the row vertex in descending order. This is precisely the noncommutative telescoping order, including repeated row names and singleton polygons. Flat face labels on the dual sphere integrate uniquely after basing. Thus the proof uses the actual relator words, not merely their exponent sums.
