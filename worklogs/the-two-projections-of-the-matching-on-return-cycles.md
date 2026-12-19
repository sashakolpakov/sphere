# The two projections of the matching on return cycles

Fix the [four ordered ports](one-permutation-and-its-square-on-four-ordered-ports.md) in the flag mother. On $4m$ ports put
$$
 S=\prod_i(0_i\,3_i\,2_i\,4_i),\qquad T=\psi^{-1}S.
$$
Use the two coefficient conditions there. For a candidate $t$ put
$$
 \pi=t^2,\quad E=\prod_i(0_i\,2_{\pi i}),\quad
 H_t=\prod_i(4_i\,3_{ti}),\quad
 \lambda=E\psi,\quad C=H_t\lambda.
$$
Write $\ell=c(\lambda)$ for the cycle count, including fixed points. On the $\ell$ cycles put one edge per $H_t$ transposition, giving the graph $G_t$. Include isolated vertices. The known graph $G_1$ uses $H_1$ on the **same** $\lambda$ even if $\pi\ne1$. Put
$$
          \theta=H_1\lambda,\qquad q=\tfrac12(m+c(\theta)-\ell).
$$
Thus $q$ depends only on $\psi,\pi$. It is the number of cycle splits when applying the $m$ switches of $H_1$ to $\lambda$ in any order.

**Count.** For any fixed $\psi,\pi$ the number of passing $t$ with $t^2=\pi$ and at least $f$ fixed points is at most
$$
                 C_0^m m^{O(q+|\pi|-f)}                        \tag{1}
$$
when the exponent budget is nonnegative, and zero otherwise. Here $|\pi|=m-c(\pi)$. For involutions this is exponential whenever the cycle rank of $G_1$ is $O(m/\log(2m))$, even with no bound on the number of components or the distribution of the two port types.

In the involution case we also give a tree known before $t$, with one edge per $\lambda$ cycle. Every component of $G_t$ must be a matching of these tree edges, and both endpoint projections must preserve the entire binary cycle space of $G_t$.

## A rank test before registering the components

Let $e_i$ be the binary boundary column of the $i$th edge of $G_t$. For every pass,
$$
     \operatorname{span}\{e_i+e_{ti}\}_i=\operatorname{span}\{e_i\}_i.
                                                                    \tag{2}
$$
Indeed set $g_i=g_{ti}$ on the original $t$ arrows in the [free substitution](one-permutation-and-its-square-on-four-ordered-ports.md#eliminating-the-two-arrow-labels), taking additive values modulo two. The $E$ labels are zero. The remaining cycle words are the sums around $H_t\lambda$ of the moving edge labels. Every gradient on the $\lambda$ vertices has zero sum on these words. If a potential annihilates $e_i+e_{ti}$ for every $i$, its gradient obeys the required equalities of arrow labels, so passing forces it to vanish. This proves (2) by annihilators.

In particular if $r$ is the graphic rank of $G_t$, then
$$
                             r\le |t|.                            \tag{3}
$$
One may even delete one edge per $t$ cycle simultaneously without reducing the rank. Indeed the cycle space of $G_t$ maps onto the space of edge sums on the $t$ cycles. A functional contradicting surjectivity would give a nonzero gradient constant on these cycles. Take one cycle-space vector for each unit image. The matrix of the sums has determinant one, so by multilinearity some choice of one edge per cycle already gives a nonsingular minor. The cycle-space vectors can then remove arbitrary coefficients on these edges while keeping any specified boundary.

There is a known partition every candidate respects. Draw edges from $4_i$ to both $3_i$ and $3_{\pi i}$ on the $\lambda$ vertices. Each $e_i+e_{ti}$ is the sum of two known edge columns, from $4_i$ to $3_{\pi i}$ and from $4_{ti}$ to $3_{ti}$. By (2), every $G_t$ edge stays inside one component of this fixed graph. For involutions it suffices to use $G_1$ itself.

## From graphic rank to the count

The matching equality $c(\psi)+c(C)=2m+2o(\psi,EH_t)$ implies
$$
                         c(C)=\ell+m-2r.                       \tag{4}
$$
In fact apply the $2m$ disjoint transpositions to $\psi$ with $E$ first. A join of two previously distinct graph components necessarily merges cycles. The equality says that there are exactly $c(\psi)-o(\psi,EH_t)$ merges, so **every** merge joins components. When adding $H_t$, endpoints in different current components of the graph on $\lambda$ cycles must merge cycles. Endpoints in one such component are already joined in the coarser graph starting with $\psi,E$, so must split a cycle. This proves (4).

The permutation $P=H_t H_1$ acts by $t,t^{-1}$ on the $3,4$ lists and satisfies $C=P\theta$. Its excess in the factorization $\theta=P^{-1}C$ is
$$
  \frac{|P|+|C|-|\theta|}{2}
       =|t|+r+q-m
       \le q+2|t|-m\le q+|\pi|-f .
$$
The last inequality follows cycle by cycle since squaring splits each even cycle in two and preserves each odd cycle as one. When $G_1$ is a forest, $q=0$ because every switch merges components. More generally $q$ is at most its cycle rank for the same reason.

For completeness, given $\theta$ on $N=4m$ names, a first factor with excess at most $a$ costs at most $4^N(N+1)^{O(a)}$ choices. Write both factors minimally in transpositions. Keep a spanning forest of the entire list of transpositions in its original order. Its size is at least $|\theta|$ since each cycle of the product lies in a component. Thus at most $2a$ transpositions are dropped. The retained product is shortest since every new edge merges components. This product differs from $\theta$ by at most $2a$ transpositions by conjugating past the other letters. Record the difference, the retained first factor as a prefix of the retained product (at most $4^N$ choices), and the correction back to the original first factor by at most $2a$ transpositions. This proves (1), since $P$ recovers $t$.

## The tree at $\pi=1$

Now $E=(0_i\,2_i)_i$ and $R=ES=(0_i\,3_i)_i(2_i\,4_i)_i$. Use as two vertex sets the orbits
$$
               U=\operatorname{Orb}(R,T),\qquad V=\operatorname{Orb}(E,\psi).
$$
Each $\lambda$ cycle lies in one vertex on each side by $\lambda=RT^{-1}=E\psi$. Use the cycle as an edge between those vertices. This is a tree. Indeed the incidence graph is connected since together $E,\psi,R,T$ generate a transitive group. Write $u,v$ for the two vertex counts. The permutation Euler inequalities give
$$
  2m+c(T)+\ell\le 4m+2u,\qquad
  3m+c(\psi)+\ell\le 4m+2v .
$$
Adding gives $\ell\le u+v-1$ by the coefficient equality. Connectivity forces equality throughout.

Project each $G_t$ edge to its $U$ endpoints and separately to its $V$ endpoints. If $t$ passes, the two projected graphs both have rank $r$.

* For $V$ this follows from the merge argument for (4).
* For $U$, $P_t=H_tR$ combines two $R$ pairs into one four-cycle per index. If the projection has rank $r_U$, then $o(P_t,T)=u-r_U$. On a pass the [other necessary cycle equality](how-many-new-relations-can-a-coarser-prefix-supply.md#how-the-new-cycles-join-two-orbit-partitions) gives $m+c(T)+c(C)=4m+2(u-r_U)$. Indeed $P_t=D_tY^{-1}$ on these ports and $P_t T^{-1}=C$. Comparing with the first equality for the tree and (4) gives $r_U=r$.

Projection can only enlarge the binary cycle space. Equal ranks show it preserves it exactly. Consequently the tree edges belonging to any one $G_t$ component have distinct endpoints on each side. A path between two edges sharing an endpoint would become a closed walk on projection, contradicting equality of cycle spaces.

This gives a second counting refinement. Write $s$ for the smaller of $u,v$. For fixed $\psi$, the number of passing involutions is at most
$$
                         C_1^m (2s)^{O(s)}.                      \tag{5}
$$
Indeed $r\le s-1$. Mark the $\lambda$ cycles belonging to nonsingleton vertex components of $G_t$. There are at most $2r$ such vertices, since a component on $b\ge2$ vertices costs $b-1$ in rank. All other moving edges are noncrossing pairs on individual cycles by (4), so they have exponential inventory. On the marked cycles the graph of moving edges is a union of plane rotations, since the circuit count (4) is the maximal one.
These rotations have exponential inventory before naming their vertices. In each connected component record a plane spanning tree, the unused half-edge counts in its corners and their noncrossing matching after contraction of the tree. Use a composition to separate components. Naming the marked vertices costs at most $(2r)!$, and matching the cyclic phases costs at most the product of the $\lambda$ cycle sizes, bounded by $2^{4m}$. This proves (5). The same coding bound with $(2r)!$ applies at arbitrary prescribed $\pi$, using the $V$ projection alone.

[Checks of the rank, excess and both projections](verify_two_matching_projections.py)
