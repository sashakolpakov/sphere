# Recording any connected set in one new dihedral orbit

Use the [four-return mother](splicing-common-first-returns-in-the-mother.md).
Form a bipartite graph with the cycles of $A$ on one shore and
the cycles of $AX$ on the other. Its edges are the sites, joining
the two cycles that contain the site. Say that a nonempty set $S$
of sites is connected if these edges form a connected graph after
omitting isolated vertices.

For every passing action $J$ and every connected $r$-set $S$,
one can **add $4r$ sites in one new orbit of $\langle X,Y\rangle$**
so that the new action passes. Given the added orbit, the output
recovers $J$ and the exact unordered subset $S$. No marks in the
old action, orders on the subset or decomposition of $S$ into
cycles are needed for recovery. The action on the new orbit of
the two involutions is regular dihedral.

This characterizes the subsets that can be recorded by an
[arbitrary guest splice](arbitrary-guest-contacts-in-a-four-return-splice.md)
whose host has transitive $X,Y$. It applies, for example, to
every subset of a single $A$ cycle, to every subset of a single
$AX$ cycle and to every connected string of alternating incidences.

## Selecting two permutations of the marked sites

On $S$ let $P,Q$ be the first returns of $A,AX$. Connectivity
says that $P,Q$ act transitively together. Select
$$
       K\le P,\qquad L\le Q,\qquad c(K)+c(L)=r+1
$$
with $K,L$ transitive together, where $\le$ is the transposition
prefix order. Take $K=P$. Write $Q$ as a shortest product of
transpositions within its cycles. On the cycles of $K$ these
transpositions give a connected graph. Take a spanning tree and
keep just its transpositions in their original order, giving $L$.
Moving the chosen factors to the front by
$(a,b)\mapsto(b,b^{-1}ab)$ shows $L\le Q$. Every chosen
transposition joins two cycles when applied to $K$, even when
taken in reverse order. Thus both $C=K L$ and $K L^{-1}$
are full. Also $K,L\le C$ since their lengths sum to $r-1$.

## Four sites per mark

On $u_i,v_i,w_i,t_i$ for $i\in S$ put
$$
 \begin{aligned}
 X_H&=\prod_i (u_i\,v_i)(w_i\,t_i),\\
 Y_H&=\prod_i (w_i\,u_{K i})(v_i\,t_{L^{-1}i}),\\
 D_H&:\quad u_i\longmapsto v_i\longmapsto w_i
                   \longmapsto u_{C i},\qquad t_i\longmapsto t_i,\\
 A_H&=D_H Y_H .
 \end{aligned}
$$
The $X_H,Y_H$ polygon traces $u_i,v_i,t_{L^{-1}i},w_{L^{-1}i},
u_{K L^{-1}i}$, so it is connected. On $X_H$ pairs use letters
$x_i$ at $u_i,v_i$ and $y_i$ at $w_i,t_i$. The square rows at
$v_i,w_i$ respectively read
$$
    x_i y_{L^{-1}i}^{-1} y_{L^{-1}i} y_i^{-1}=1,\qquad
    y_i x_{K i}^{-1} x_{K i} x_{C i}^{-1}=1 .
$$
Thus all labels agree over every group.

Both $D_H,D_H X_H$ have $r+1$ cycles and induce $C$ on the
$u$ sites. For the two remaining permutations the paths are
$$
 \begin{array}{ll}
 A_H:\quad u_i\to u_{C K^{-1}i},
   & w_i\to v_{K i}\to t_{L^{-1}K i}\to w_{K i},\\
 A_H X_H:\quad u_i\to t_{L^{-1}i}\to v_{K L^{-1}i}\to u_{C L^{-1}i},
   & w_i\to w_{L i}.
 \end{array}
$$
Each has $r+1$ cycles as well, so the host passes.
Take $h_i=u_{C i}$ as contacts. The change of names by $C$
makes the induced returns of $A_H,A_H X_H$ on these contacts
$K^{-1}C,L^{-1}C$. Their complements in the splice criterion
are exactly $K,L$.

## Insertion and inverse

Use the disjoint union of matchings. Left multiply $A_H\sqcup A$
by $W$ sending $h_i$ to the old site $i$, and the old site $Ci$
to $h_i$, fixing the other sites. Since $K\le P,L\le Q$, the
arbitrary guest theorem proves passage. Conversely that theorem
requires both complements to be prefixes of $P,Q$, and with a
transitive host they act transitively on the contacts. This proves
necessity of connectivity.

To invert, take the first return of the new $D$ to the old sites.
It is the original $D$, since a step originally arriving at $Ci$
now enters $h_i$ and follows the host $D_H$ segment until returning
at $Ci$. This recovers $A=DY$. The old sites receiving a new
$A$ arrow from the host are exactly $S$.

## The available sites after the insertion

The new first returns on $S$ in order $A,AX$ are
$$
                           K^{-1}P,\quad L^{-1}Q.
$$
Indeed after the old $A$ path from $i$ to just before $Pi$,
the next site is $u_{Pi}$. The exit is at $K^{-1}Pi$.
For $AX$ the corresponding path is
$u_{Qi},t_{L^{-1}Qi},v_{K L^{-1}Qi},L^{-1}Qi$.
Thus the two old cycle partitions on all old sites refine, with
a total of exactly $r-1$ new classes. The $D,DX$ partitions on
those sites are unchanged.

There are also new incidences. For every cycle $F$ of $K$ there
is an $A$ cycle on $w_i,v_i,t_{L^{-1}i}$ for $i\in F$.
For each $i\in F$ it meets the new $AX$ cycles of $i$ and
$L^{-1}i$ through $v_{Ki}$ and $t_{L^{-1}i}$ respectively.
Both assertions follow from the same paths. Hence when choosing
another set, one may connect sites through these new cycles.

## Counting histories

Start at a fixed rooted passing action with $n$ sites and $d$
orbits of $X,Y$. At step $j$ choose any connected $r_j$-set and
use a deterministic tree selection with the old sites numbered
from the root by first visits in a fixed generator order. Allow
additional restrictions on the choices. Let $F$ count the resulting
histories of subsets of this fixed size sequence. At
$M=n+4\sum_{j=1}^b r_j$ sites the bound is
$$
                S_{2M}\ \ge\
                 \frac{F}{48 M\prod_{a} \bigl(m_a!/(m_a-b_a)!\bigr)}.       \tag{1}
$$
Here $m_a$ counts final $X,Y$ orbits of cardinality $a$, and
$b_a$ counts the inserted ones of this cardinality. The product
is over cardinalities present. Indeed from the marked root and
the list of added orbits in reverse order the inverse step gives
the preceding action and chosen set, up to rooted isomorphism.
The choices of these lists give the displayed falling factorials.
The $48$ comes from the four named coordinates
$(1,A,AY,X)$ on $2M$ tetrahedra. In particular if every added
orbit has a different size, absent in the initial action,
the denominator is just $48M$.

For instance, let $g$ tend to infinity and take $b=g$ rounds,
each selecting $r_j=\lfloor n/g\rfloor$ sites. Suppose $d$ is
bounded, $g\le\sqrt n$, and every admitted history has at least
$g^{\epsilon r_j}$ continuations at each step including the
initial choice, for some fixed $\epsilon>0$. Then the loss
from orbit ordering is $O(g\log g)$ in the logarithm and (1)
would give $\log S_{2M}=\Omega(M\log g)$. The same conclusion
holds whenever the total logarithmic count has this scale.
The hypothesis on continuations requires a lower bound for
connected subsets of the evolving incidence graph. The one-step
theorem does not assume its persistence.

[Tree choices, signed returns and recovery](verify_connected_site_recorder.py)
