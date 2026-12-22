# One Hamiltonian cycle in the dihedral and cubic mother

Compose permutations rightmost first. For any $n$ fix $f,g$ generating
a transitive group with
$$
                 c(f)+c(g)+c(g f^{-1})=n+2.
$$
Write $u\le v$ when their transposition lengths satisfy
$|u|+|u^{-1}v|=|v|$. The **only unknown** is a full cycle $\pi$.
Use two tests.
$$
 \begin{split}
           &B=f\pi g^{-1}\le\pi,\\
           &h_i^{-1}h_{g i}=h_{\pi i}^{-1}h_{f\pi i}
                         \qquad(i\ne i_*).                      \tag{1}
 \end{split}
$$
The second test asks that the equations force $h$ constant in every
group. One may pin one $h$ to 1. Any one index $i_*$ may be omitted.

**The maximum number at fixed $f,g$ equals the unrestricted
three-bank maximum $B_n$** in the
[positive conjugator reduction](three-banks-of-the-twisted-square-from-one-positive-conjugator.md).
For both growth questions one can further restrict to actions of
$$
         \Gamma=C_3*D_8
          =\langle a,b,t\mid a^3=b^2=t^2=(tb)^4=1\rangle
$$
on $n=10d-2$ cosets, $d\ge1$. Write $f,g,B$ for the images of
$a,b,t$. Thus $\pi$ is the image of $a^{-1}tb$. We may require

* $f$ has $d+1$ fixed points and $3d-1$ triples,
* $g$ is a perfect matching,
* on the alternating graph of $g,B$, exactly $d$ components
  have the form of a path with successive edges $g,B,g$, and
  the other $3d-1$ are single $g$ edges. Missing $B$ edges are
  fixed points.

Here $c(B)=n-d=c(f)+c(g)-1$. The prefix remains a separate
test. This is a criterion on coset permutations of $\Gamma$.
The group in (1) uses the indicated words in site variables.

## Where the count equality comes from

Put $R=g f^{-1}$ and $H=\pi^{-1} f \pi$. Since
$B R=f\pi f^{-1}$ is full,
$$
                   c(B)\le n+1-c(R)=c(f)+c(g)-1.                 \tag{2}
$$
In additive notation sum all $n$ equations of (1), including the
omitted one. The result is identically zero. The word test implies
rank $n-1$ over the binary field. Summing the rows on any joint orbit
of $g,H$ gives another zero, since $f\pi i=\pi H i$. Thus $g,H$
are transitive. The transposition cycle inequality gives
$$
               c(\pi^{-1}B)=c(H g^{-1})
                           \le n+2-c(f)-c(g)=c(R).                \tag{3}
$$
The prefix condition is exactly equality in the sum of (2) and (3).
It forces equality in both. At equality in (2) the incidence graph
of the $R,B$ cycles, one edge per name, is a tree by fullness of
$B R$.

## Word cancellation on the incidence tree

For this calculation assume only equality in (2) and fullness
in addition to the fixed pair hypotheses. Define
$$
             w_j=h_{g^{-1}j}^{-1}h_j,\qquad
             z_j=h_{f^{-1}j}^{-1}h_j .
$$
The equations in (1) assert $w_{B^{-1}j}=z_j$ except at
$j=B g i_*$. Put
$$
           u_j=z_j w_j^{-1}
                =h_{f^{-1}j}^{-1}h_{g^{-1}j},\qquad
           v_j=w_{B^{-1}j}w_j^{-1}.
$$
The $u$ products telescope around the $R^{-1}$ cycles and the $v$
products around the $B$ cycles. On all edges of their incidence
tree except the designated edge, $u_j=v_j$. Remove leaves toward
that edge. Each leaf forces the common value on its remaining
edge to one. The last edge gets the value one independently at
both ends. Thus
$$
                 h_{f^{-1}j}=h_{g^{-1}j},\qquad w_{B j}=w_j.       \tag{4}
$$
In particular the omitted equation follows in the full group.

The forward $f,g$ products of the $w$ telescope by (4). Conversely,
given $B$-constant $w$ satisfying those products, put
$w_i=k_i^{-1} k_{g i}=k_i^{-1} k_{f i}$ using the two-list
integration for the fixed pair. To recall the calculation, choose
a [full common upper order](an-involution-on-one-end-of-each-edge-of-the-klein-mother.md#why-every-balanced-action-is-included)
for $f,g$ by a spanning tree on the $f,R$ cycles. Integrate around
$f$ cycles keeping $k$ constant on cycles of the left complement
of $f$ in that order. The incidence tree of $f$ and this complement
gives a unique answer with one $k$ pinned. This solves the recurrence
on the full order. The identical argument for $g$ gives the same
answer. Then $h_i=k_{g i}$ gives (4), and conversely
$k_j=h_{g^{-1}j}$. All substitutions are by group words.

Consequently (1) gives exactly the positive group of the three-bank
test with
$$
                    P=f^{-1},\qquad Q=g^{-1},\qquad E=B.
$$
Inverting each letter changes the two forward lists to the inverse
orders, and $P E Q^{-1}=\pi$. Conversely at a three-bank pass the
fixed coefficients are transitive by rank and plane by their common
prefixes. Hence they give $f,g$ of the required kind. Renumbering
any fixed pair by a common full order of its two inverses costs
nothing in the maximum. This proves the exact equality of maxima.

## Exact degree for $C_3*D_8$

Start at degree $4d$ in the
[prescribed transversal reduction](an-involution-on-one-end-of-each-edge-of-the-klein-mother.md).
The $d$ transpositions of $E$ each join endpoints of two $Q$ pairs,
using each pair once. The $Q,E$ graph therefore has precisely $d$
paths $Q,E,Q$. Use its shortening operation on every $P$ cycle of
length at least four. To change a two-cycle to a triple, insert
a new $u$ in the cycle and give a new $v$ its own singleton cycle.
Join $u,v$ in $Q$ and fix both in $E$. The singleton product and
the $Q$ pair give both letters value one. As before each of $PQ$,
$PEQ$ and $PEQE$ just prolongs old steps, here by $u,v$ in succession.
This also works for insertion into any nonempty cycle.

Let $l,b$ be the original counts of lengths one and two in $P$.
The number of ordinary splits is
$$
       \sum_I (|I|-3)_+ = 4d-3(d+1)+2l+b.
$$
After the $b$ insertions the degree is $6d-6+4(l+b)$. There is a
triple since the original $4d$ sites on $d+1$ vertices cannot all
be singleton. At any triple do a further insertion followed by a
split of the resulting four-cycle. This raises the degree by four
and introduces a new singleton and one additional triple. Do this
$d+1-l-b$ times. The new degree is $10d-2$, and the counts of
singletons and triples are exactly as claimed. Every new $Q$ edge
is an isolated two-site component in the $Q,E$ graph.

Take $f=P^{-1}$, $g=Q$, $B=E$. The paths and isolated edges give
$(Bg)^4=1$. The choices of splits, insertions and numbering depend
only on the original fixed coefficients. Thus every original choice
is retained since $B$ recovers the old matching by restriction.
Conversely the unrestricted proof of (1) works for every pass of
the restricted mother, even if no particular history of splits
is specified.

Write $U_d$ for the maximum number of successful full cycles
at fixed $f,g$ under these restrictions. Then
$$
                 M_d\le U_d\le B_{10d-2},
$$
with $M_d$ the prescribed transversal maximum. Both outer quantities
already suffice for the respective growth comparisons. In particular
unbounded $\log(1+U_d)/d$ is necessary and sufficient for the desired
lower bound. Counting conjugacy classes of subgroups instead changes
a fixed-pair count by a factor at most $10d-2$, since $f,g$ are
transitive together. There are at most exponentially many choices
of the prescribed pair up to conjugacy, by two common prefixes.

## The tree may always be a path

In the other direction (1) improves the general size comparison
and makes the shape of the tree uniform. Give $4n$ sites the names
$a_i,b_i,u_i,v_i$. Use
$$
 \begin{aligned}
 F_0&=\prod_i(a_i\,b_i\,v_i\,u_i),&
 T&=\prod_i(a_i\,u_{g i})(b_i\,v_{f i}),\\
 L&=\prod_i(a_i\,b_{\pi i}),&
 E&=T L T=\prod_j(u_j\,v_{B j}).
 \end{aligned}
$$
Split the $F_0$ cycle at $i_*$ into $(a_{i_*})$ and
$(b_{i_*}\,v_{i_*}\,u_{i_*})$ to obtain $F$. Use the
[transversal criterion](an-involution-on-one-end-of-each-edge-of-the-klein-mother.md#a-tree-with-a-prescribed-degree-sequence)
with its $P,Q$ given by $FT,T$.

Indeed $F_0 T$ has $g$ on the $a$ sites, $f^{-1}$ on the $v$
sites and alternating $b,u$ cycles returning by $g^{-1} f$ on $b$.
Splitting joins one $a$ cycle to one mixed cycle, giving $c(FT)=n+1$.
The original pair is connected by $f,g$. After splitting the
two cycles at $i_*$ are still connected since the old $a$ return
starting at $a_{i_*}$ now runs into $b_{i_*}$. Thus $F,T$ satisfy
both fixed-pair requirements.

The $L$ edges form the Hamiltonian path on $F$ cycles obtained by
opening $\pi$ at $i_*$. The first return of $F L$ to the $v,u$
sites reads $v_i,u_i$ in $\pi$ order. Indeed the $a$ step goes to
$v_{\pi i}$ and the $b$ steps run backward to $a_{i_*}$ at the
one break. Hence noncrossing of $E$ is exactly $B\le\pi$. Directly,
the product of the displayed return order with the matching $E$
acts by $B$ on the $u$ and by $\pi B^{-1}$ on the $v$.
The square equations on $F$ cycles use equal $T$ differences at
$a_i,b_{\pi i}$. These are (1) at every $i\ne i_*$. The remaining
equation simply determines the extra variable on the singleton
$a_{i_*}$, occurring there just once.

The split into the $a$ and $b$ ends of $L$ is fixed. Since $L$
reads back $\pi$ and the prescribed pair is independent of it,
the same count works at one fixed numerical pair. Consequently
$$
             B_n\le M_n\le 192 n S_{8n}.                         \tag{5}
$$
In the first inequality one may restrict $M_n$ to this path family
with $n-1$ four-cycles, a triple and a singleton in $F$. This
strengthens the previous three-bank transfer at size $18n$ and
leaves exactly $(n-1)!$ orders before the two tests of (1).

[Cycle identities, omitted equations, path realization and fixed
mother checks](verify_hamiltonian_mother.py).
