# Simultaneous cuts on both generators of the free mother

Use the [opposite-arrow bound](cutting-opposite-arrows-of-a-free-mother-return.md)
with $K=q^{-1}p^{-1}qp$, $M$ from (1) there and $[i]$ the
$K$-cycle of $i$. The owners are the cycles of $p$ and $q$.
The incidence graph $D$ has an edge $i$ between its two owners.

Choose at most one adjacency per owner, on **either** side of $D$,
with all chosen pairs of positions disjoint. On $p$ use $i,pi$
and on $q$ use $j,qj$, with distinct ends. Stack the following
rows in a *single* matrix $H$, one for each adjacency on the
respective side.
$$
           w_{[i]}-w_{[q^{-1}i]},\qquad
           w_{[j]}-w_{[p^{-1}j]} .
$$
An owner is cut if it has a chosen adjacency. At each uncut
owner count the positions that are not endpoints of any chosen
adjacency. Call it large if this count is at least three.

**Criterion.** In each connected component of the subgraph of $D$
induced by the uncut owners, require that all large owners be on
the same side. Different components may use different sides.

With this rule the same bound $\exp(O(n))d!$ holds up to
simultaneous renaming when
$$
 d\ \ge\ n-c(p)-c(q)+1-
           \operatorname{rank}\begin{pmatrix}M\\H\end{pmatrix}
                        +\operatorname{rank}H .
$$
One may minimize over the choices. Thus cuts can shorten a
neighbouring owner for free, and dependencies between the two
lists of cuts count just once.

## Proof

In the four-port construction of the linked proof, cut both
arrows of every chosen adjacency. At each endpoint join the
two corresponding ports locally on the opposite side. For a
$q$ adjacency $j\to qj$, the forward coefficient is
$w_{[p^{-1}j]}$ since the preceding step was a forward $p$
arrow. The reverse coefficient is $w_{[j]}$ since the next
step starts a commutator at $j$. Thus the two lists in $H$
are exactly the equalities needed for the cuts. On $\ker H$
the joins preserve coefficients and directions and cancel
opposite contributions at the removed crossings. Multiple joins
can be concatenated. No endpoint loses more than two crossings,
and a string closed without crossings has zero column. So the
new span contains $M(\ker H)$ before splitting.

At every position that is not a cut endpoint choose one of two
splits. One groups the forward ports together and the reverse
ports together on the $p$ side, giving groups by predecessor
and successor on the $q$ side. The other exchanges those roles.
This follows from the transition order $p^+,q^+,p^-,q^-$.
At an uncut owner use a constant choice at all such positions.
Each component in the criterion can choose the split giving
predecessor and successor groups at all of its large owners.
Propagate this choice to the remaining positions incident to that
component, including edges to cut owners. Such requirements
never conflict. On edges with both owners cut either choice works.
Use the added fixed links and their two-step column at each
split as in the linked proof.

Here are the fixed graphs. At a position cut on the opposite side,
one directed strand passes straight through the local join. The
other passes through the bivalent site. Suppression therefore
preserves the two strands separately. A closed strand with no
remaining sites can be dropped.

* On an uncut owner the predecessor and successor groups give a
  cyclic chain with alternating single and doubled links. With
  the other choice at most two split positions remain, giving
  two loops joined by a link, two digons with corresponding ends
  joined, or just disjoint strands. These cases have no $K_4$ minor.
* A cut owner has two strands on a path, joined at the two
  bivalent endpoints of its cut. Each predecessor and successor
  split puts a single link between the parts on its left and
  right. This link is a bridge. Removing those bridges leaves
  open ladders whose two rails meet at a common site at each
  end. Suppress an end, remove parallel copies and repeat to
  exclude $K_4$ minors there as well.

Everything inside an original owner still has a linear-bit
description in its original cyclic order with the choices
marked. Keep that owner even when it splits into components.
Each original incidence of $D$ survives as one or two registrations,
so the owner graph stays connected. Each added split contributes
one independent difference column and one additional registration.
The signed rank and seed-forest argument of the opposite-arrow
bound now gives the claimed estimate. Reading the registrations
identifies the positions in the two original orders, including
all endpoints.

## A graph formula for the charge

Let $U_i$ be the orbit of $i$ under $\langle p,K\rangle$ and
$V_i$ its orbit under $\langle q,K\rangle$, with $u,v$ orbits
respectively. Make a graph $J$ on the disjoint union of the
two sets of orbits. For a $p$ cut at $i$ add the edge
$U_i,U_{q^{-1}i}$. For a $q$ cut at $j$ add the edge
$V_j,V_{p^{-1}j}$. Make a second graph $J'$ on the $K$-cycles
using the same positions and replacing **both** kinds of orbit
labels by brackets. Retain loops and multiplicities. Write
$\beta(G)$ for the cycle rank of a graph.

**Corollary.** At full return rank the exact right hand side
of the bound on $d$ is
$$
                         \beta(J)-\beta(J').
$$
In particular any two forests of cuts on the two orbit sets
have zero charge. More generally one can use
$b+\beta(J)-\beta(J')$ as an upper bound, with
$b=n+1-c(p)-c(q)-\operatorname{rank} M$.

Indeed $\ker M$ always contains all potentials
$$
                  w_{[i]}=x_{U_i}+y_{V_i}.
$$
A $q$-invariant function gives $h_i=0$ in (1) of the linked
proof. For a $p$-invariant one, $K$ invariance gives
$w_{[q^{-1}p^{-1}i]}=w_{[p^{-1}q^{-1}i]}=w_{[q^{-1}i]}$
since $K(p^{-1}q^{-1}i)=q^{-1}p^{-1}i$. Thus $h_{p^{-1}i}=h_i$.
The potentials have dimension $u+v-1$, since the bipartite
incidence graph of the two orbit sets is connected by
transitivity of $p,q$.

The cycle inequality on each orbit gives
$$
       2c(p)+c(K)\le n+2u,\qquad
       2c(q)+c(K)\le n+2v .
$$
For the first, use $p,q^{-1}p^{-1}q$, which generate
$\langle p,K\rangle$ and whose product in reverse order is
$K$. For the second exchange $p,q$. To see the inequality
directly, expand the two permutations and the inverse of
their product into shortest transposition words. The total
product is the identity. At least $n-u$ transpositions in
the first case join different components of the edges so
far, hence merge cycles. Just as many steps split cycles.
This gives the first inequality, and likewise for the second.
Consequently
$$
 u+v-1\ \le\ \dim\ker M
 = c(K)+c(p)+c(q)-n-1+b\ \le\ u+v-1+b .
$$
At $b=0$ both cycle inequalities are equalities and the
potentials exhaust the kernel, over any field of full rank.

Finally $H$ on these potentials is the difference map for
$J$. For instance the $y$ terms agree on the ends of a $p$
cut because $V_i=V_{q^{-1}i}$. On unrestricted $w$ it is the
difference map for $J'$. Their ranks are the respective edge
counts minus the cycle ranks. Since the two edge counts agree,
the claim follows by subtracting the restricted rank from the
unrestricted rank and adding $b$.

[Checks of both directions, rank and the fixed graphs](verify_simultaneous_generator_cuts.py)
