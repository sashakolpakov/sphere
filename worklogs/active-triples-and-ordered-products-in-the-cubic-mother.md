# Active triples and ordered products in the cubic mother

Work in the [index-six free subgroup](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md)
of the cubic mother. Fix permutations $Y,Z$ on $n$ names, with products acting
rightmost first. A numerical extension is a permutation $K$ satisfying
$K^2=YKZ$. Put
$$
                (T_K u)_x=u_x+u_{Kx}+u_{Zx}
$$
over $\mathbb F_2$. Write $\delta_K=\dim\ker T_K$. A trivial native group
$\langle x_i\mid x_i x_{Ki}=x_{Zi}\rangle$ implies $\delta_K=0$.
With [several coefficient orbits](counting-cubic-extensions-with-several-coefficient-orbits.md)
a pass after the tree relations gives $\delta_K=b-1$ for $b$ orbits.

## A single list

Let $\mathcal L$ be any nonempty set of numerical extensions, and let $S$
be the set of names where their images vary. Write
$$
       s=|S|,\qquad a=|S\cap K^{-1}S|,\qquad t=2a-s,\qquad
       \delta=\max_{K\in\mathcal L}\delta_K .
$$
The number $a$ is independent of the choice of $K\in\mathcal L$ because
$K(S)$ is the complement of the common image of the fixed part.

**Theorem.** Each extension has exactly $t$ rows $(i,Ki,Zi)$ with all
three occurrences in $S$. The number of distinct named extensions satisfies
$$
             |\mathcal L|\ \le\ \exp(O(s))\,\min(s,t+\delta)! .       \tag{1}
$$
In particular the factorial is at most $t!$ when all native matrices
are invertible. The argument extends the [two-extension local rule](mixing-two-extensions-in-the-cubic-mother.md)
to arbitrary lists. It uses neither an order restriction on $Y$ nor
transitivity or a cycle-count restriction on the coefficients.

### The three occurrences

Fix $R\in\mathcal L$ and for each $K$ put
$$
           d=R^{-1}K,\qquad \beta(d)=R^{-1}dR,\qquad
           \gamma(d)=Z^{-1}dZ .
$$
The square equations give $\beta(d)d=\gamma(d)$. The unions of the
supports of these three permutations $d,\beta(d),\gamma(d)$ over the
whole list are respectively
$$
                       A=S,\qquad B=R^{-1}S,\qquad C=Z^{-1}S .
$$
Call the membership bits of a name in $(A,B,C)$ its type. No type has
just one 1, since a permutation moving that name would violate the
equation with the other two fixing it. The three sets have the same
size, so the types $110,101,011$ have equal counts. The count of $111$
is therefore $2|A\cap B|-s=t$. Occurrences are counted even when two
names in a row agree.

### Making the binary rows act on one fixed graph

First partition the list by $B=K^{-1}S$, at cost at most $2^s$, since
outside $S$ membership is fixed. Within each part partition again by
the six images under $K$ of $A,B,C,ZA,ZB,ZC$. Each has at most $2^s$
possibilities, since the varying portion lies in the fixed set $K(S)$.
Now choose one $R$ in each resulting part. Keep $S$ defined by the
original list throughout. For $K$ in that part, $d$ and $\gamma(d)$
preserve all eight types setwise, hence so does $\beta(d)=\gamma(d)d^{-1}$.

Form a graph on $S$ with one edge for every row with two active
occurrences, joining their names. Keep isolated vertices and loops.
Let $c$ count components. Vectors constant on those components and
zero off $S$ have dimension $c$. Their images under $T_R$ vanish
outside the $t$ rows of type $111$. Thus
$$
                          c\le\min(s,t+\delta_R).                  \tag{2}
$$
In fact only the nullity on vectors supported in $S$ is needed. This
restricted nullity may replace $\delta_K$ in (1) and (2), with the
same restriction to each individual $S_j$ in (5) below.

Double the graph using vertices $(u,\epsilon)$ for $\epsilon=\pm1$.
For each binary row $i$ draw the following directed edges for both
signs, retaining the type as an edge label.

| Type | Source | Target |
|---|---|---|
| $110$ | $(i,\epsilon)$ | $(Ri,-\epsilon)$ |
| $101$ | $(i,\epsilon)$ | $(Zi,\epsilon)$ |
| $011$ | $(Ri,\epsilon)$ | $(Zi,\epsilon)$ |

For each label there is at most one outgoing and one incoming edge at
any vertex. The map
$$
                F(u,\epsilon)=(d^\epsilon u,\epsilon)
$$
is a label-preserving automorphism. Indeed, on a $110$ type cell
$\beta(d)=d^{-1}$, on $101$ we have $\gamma(d)=d$, and on $011$
we have $\beta(d)=\gamma(d)$. These identities also hold for the
inverses on the same cells, since the permutations preserve each cell.
For instance the $110$ edge starting at $(i,+1)$ goes to the edge
starting at $(di,+1)$ because $d^{-1}Ri=Rdi$ there.

The sign exchange $J$ also preserves labels, and $JFJ=F^{-1}$.
Consequently $JF$ is an involution determining $d$ completely. The
doubled graph has at most $2c$ components, since either sign of a
single vertex lifts every walk from that vertex. An involution of
these components has at most $8^c c!$ choices. Indeed pad to $2c$
points with fixed points, choose the moved set and bound the matching
count by $(2c-1)!!\le 2^c c!$. For a prescribed component permutation,
one vertex image per component suffices by following directed labelled
edges in either direction. The product of the target component sizes
is at most $\exp(2s)$. Together with the $2^{7s}$ possible parts and
(2) this proves (1).

## Ordered products

Fix a numerical root $Q$. Let $\mathcal C_1,\ldots,\mathcal C_m$ be
lists of changes containing the identity, with $Qh$ a numerical root
for every listed $h$. Write $H_j=\langle\mathcal C_j\rangle$ and
$S_j=\operatorname{supp}H_j$, the union of the supports of the listed
changes. Put $s_j=|S_j|$. Assume the following ordered disjointness:
$$
                        S_i\cap Q^{-1}S_j=\varnothing
                                  \qquad(i<j).                    \tag{3}
$$
This permits $S_i$ and $S_j$ themselves to overlap. It is stronger than
the commutation required for arbitrary simultaneous products. In fact
put $\beta_Q(h)=Q^{-1}hQ$. Comparing $\gamma(h_i h_j)$ with
$\beta_Q(h_i h_j)h_i h_j$ gives exactly $[h_i,\beta_Q(h_j)]=1$ for
$Qh_i h_j$ to be a root. Condition (3) gives these commutations,
so the changes can be moved past later conjugates and every ordered
product $Qh_1\cdots h_m$ is a numerical root.

Set
$$
       O_j=S_j\cap Q^{-1}S_j,\quad a_j=|O_j|,\quad t_j=2a_j-s_j .
$$
The $O_j$ are disjoint by (3). By the single-list calculation applied
to $Q\mathcal C_j$, each $t_j\ge0$. Thus
$$
               \sum_j s_j\le 2n,\qquad
               \sum_j t_j=2\sum_j a_j-\sum_j s_j\le 2n-\sum_j s_j. \tag{4}
$$

There is also an inverse-image bound without a rank hypothesis.
Inside one list, $h^{-1}|_{O_j}$ determines $h$. Indeed if $h,h'$
have the same inverse on $O_j$, then $u=h'h^{-1}$ is supported on
$S_j\setminus O_j$. This is disjoint from $Q^{-1}S_j$, so
$\beta_Q(h)$ fixes its support pointwise. Consequently
$$
   \gamma(u)=\beta_Q(u)\beta_Q(h)u\beta_Q(h)^{-1}=\beta_Q(u)u .
$$
The last two factors have disjoint supports. Conjugacy of $\gamma(u)$
and $\beta_Q(u)$ to $u$ forces $u=1$. Hence there are at most
$\binom{s_j}{a_j}a_j!$ choices in this list.

It follows that the number of distinct ordered products is at most
$$
          \exp(O(n))\prod_j \min(a_j,t_j+\delta_j)! ,
        \qquad \delta_j=\max_{h\in\mathcal C_j}\delta_{Qh}.          \tag{5}
$$
Indeed multiply the two bounds list by list and use (4) for the
exponential factors. This counts distinct products even if some inputs
give the same product. If all individual lists have full rank, (5)
gives $\exp(O(n))\prod_j t_j!$. In particular
$\sum s_j\ge 2n-O(n/\log(2n))$ then suffices for an exponential bound.
If only a subset of products passes one must still use the actual
individual nullities in (5).

The [previous product count](products-of-changes-of-the-last-cubic-generator.md)
allows more general overlapping actions when $Y$ is an involution.
Here $Y$ is arbitrary, the lists need no closure under internal products,
and (3) controls their combined supports. Neither (3) nor a small value
of $t$ is automatic for unrestricted numerical roots.

## Order matters even when both lists have zero triple rows

On four blocks of $m$ names take the following arrays of block images
with identity sheet maps:
$$
               Q=[3,0,2,1],\qquad Y=Z=[3,1,0,2].
$$
Take two lists of changes preserving blocks. Their sheet maps are
$$
    h_\pi=(1,\pi^{-1},1,\pi),\qquad
    g_\tau=(1,1,\tau,\tau)
$$
for arbitrary permutations $\pi$ and involutions $\tau$ including
the identity. For $m\ge 2$ the support blocks are $\{1,3\}$ and
$\{2,3\}$ respectively. Their inverse images under $Q$ are
$\{0,3\}$ and $\{0,2\}$. Thus (3) holds in the stated order and
$t_1=t_2=0$.

The product $K=Qh_\pi g_\tau$ has transports
$(1,\pi^{-1},\tau,\pi\tau)$. The block identity $Q^2=YQZ$
and the sheet identities $p_{Qi}p_i=p_{Zi}$ for these transports
verify the square. Reversing the changes replaces $\pi\tau$ by
$\tau\pi$ and the last sheet identity then requires commutation.
There are $m!$ different numerical roots in the first list alone.
Its nullity restricted to $\{1,3\}$ is exactly $m$, since the only
remaining constraint is $u_3(s)=u_1(\pi s)$. This shows why the
nullity in (1) matters even at $t=0$.

In this example changing sheet names at block 1 by $\pi^{-1}$
removes $\pi$ while preserving $Y,Z$. In those coordinates the
orbits of the full action are the orbits of $\tau$ on sheets, each
extended across all four blocks. The example counts named numerical
solutions only.

[Permutation and signed graph checks](verify_active_triples_ordered_products.py)
