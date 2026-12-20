# One prefix path and a free basis for every connected matching

We can reduce the [gap count](short-active-words-and-exact-gap-equations-in-the-mother.md#a-separate-order-on-the-pairs-and-a-shorter-transfer)
in $F(t,p,q)$ to a word length calculation. Take an ordered
matching of $2n$ positions with no fixed positions. Its
involution is $\lambda$. On the $2n+1$ **prefix indices**
$0,\ldots,2n$ use two edges per pair $l<r$,
$$
                        (l,r),\qquad(l-1,r-1).
$$
Require that this graph be connected. It is then one path
from $0$ to $2n$ by the degrees. Equivalently, the two
fixed-point-free involutions $\lambda$ and $U^{-1}\lambda U$
on $2n$ positions, with $U$ the forward cycle, act transitively
together. Identifying $0$ with $2n$ gives their two matchings.
Equivalently again, the [bipartite incidence graph](all-interval-columns-distinct-in-the-six-return-mother.md#connecting-the-incidence-graph)
is connected. Its edges are the cyclic gaps and its vertices
pair them exactly by the two involutions.

## Formula with arbitrary free coordinates

Index the pairs by **any** auxiliary order $1,\ldots,n$.
Choose arbitrary bits $b_i$. Let $H_i$ be **any free basis**
of $F_n$ measured in a fixed basis. Define
$$
 G_i(t)=\prod_{\substack{j<i\\l_j\le t<r_j}}
                         ^{\text{decreasing }j} H_j .
$$
Start at $p_0=1$. Traverse the prefix path once, using the
following equations in either direction, for $\delta=0,1$,
$$
 p_{r_i-\delta}
     =G_i(r_i)^{-1} H_i^{\,b_i-\delta} G_i(l_i) p_{l_i-\delta}.
                                                               \tag{1}
$$
There is always a unique answer. Charge
$$
                   D=\sum_{t=1}^{2n}|p_{t-1}^{-1}p_t|.         \tag{2}
$$
Let $F(n,D)$ count just the matchings admitting price at most
$D$. Let $F_0$ require all $b_i=0$. For an absolute $c$,
$$
\begin{aligned}
 F_0(n,D)&\le F(n,D)\le C(n,2D)
       \le c^{n+D}\sum_{j=6n-2}^{7n-2+2D} S_{4j},\\
 C(m,L)&\le 2^{4m}\sum_{n\le6m} F_0(n, 18m+4L).
\end{aligned}                                                  \tag{3}
$$
Here $C$ is the arbitrary-order gap count. In particular
unbounded $\log(1+F_0(n,D))/(n+D)$ suffices. For fixed order
and bits optimizing (2) is simultaneous minimization of the
length of a tuple of explicit words under automorphisms of a
free group. There are no remaining group equations to solve.

## The two ends of a swap

Use the [interval swap test](interval-swaps-and-the-involution-on-unanchored-orbits.md)
on the initial words $v_t=p_{t-1}^{-1}p_t$. Read $[l_i,r_i)$
for $b_i=1$ and $(l_i,r_i]$ for $b_i=0$. Let $Y_t$ be the
prefix products just before step $i$. We show by induction
that $Y_t=G_i(t)p_t$ and that the swap multiplies precisely
the prefixes $l_i\le t<r_i$ by $H_i$ on the left.

Write $l,r$ for the current endpoints. Across $l-1,l$ the
value of $G_i$ is constant, and likewise across $r-1,r$,
because earlier endpoints are disjoint. Thus (1) says
$$
 Y_r=H_i^{b_i}Y_l,\qquad Y_{r-1}=H_i^{b_i-1}Y_{l-1}.
$$
For $b_i=1$ the second equality gives the interval product
one. For $b_i=0$ the first does. In either case the endpoint
words are still $v_l,v_r$. Their exchange multiplies the
indicated prefixes on the left by
$$
               Y_{l-1} v_r v_l^{-1}Y_{l-1}^{-1}=H_i
$$
by the two equalities. The entire prefix through $r$ remains
unchanged because the two words can be exchanged across
the intervening product, which is the inverse of one of them.
This proves the induction. The binary pair sums are exactly
$[H_i]$, so rank is automatic. Conversion to the gap test
charges at most $2D$ since each endpoint word enters a gap
once and the active length is at most the sum of the two
endpoint lengths.

Conversely, given any valid token words on this connected
matching, the same calculation with the actual multipliers
$H_i$ gives (1). The subgroup they generate is free of rank
$n$ by binary independence. The $H_i$ form a basis by
Hopficity. Every $p_t$ lies in this subgroup by the path,
so every $v_t$ does too. Rewriting in a Schreier basis by
deleting tree edges does not increase their total length.
Thus allowing arbitrary ambient free labels in the swap
problem cannot reduce the minimum of (2).

## Keeping one interval convention throughout

From gap data form tokens with fixed gaps, then join the
incidence circuits as in the [connection step](all-interval-columns-distinct-in-the-six-return-mother.md#connecting-the-incidence-graph).
Use only $(l,r]$. In the three positions around an old word
$v$, put $z,v,v^{-1}$ for a fresh $z$. The new swap reads
$v v^{-1}$. Put a fixed $v$ immediately before the triple and
$z^{-1}$ after it. After the swap the two sides of the old word
cancel separately. The bounds there are unchanged. We have $a$
pairs, $m\le a\le 2m-1$, and $d=2a$ moving positions with
words $v_t$. Including the fixed words $U_t$ at the $d-1$
interior gaps the total length is at most $4L+2m$.

For pair $i$ introduce two private letters $\alpha_i,\beta_i$.
With $i(t)$ denoting the pair at position $t$, change the
moving words and fixed gaps to
$$
 \alpha_{i(t)}v_t\beta_{i(t)},\qquad
           B_t=\beta_{i(t)}^{-1}U_t\alpha_{i(t+1)}^{-1}.
$$
The extra letters cancel through every reading, leaving just
conjugation by $\beta_i^{-1}$ for the reading at $i$. This
holds throughout the exchanges since both moving words at
a pair have the same extra letters. Their binary pair sums
are unchanged.

In place of each fixed gap insert **two** consecutive moving
positions with initial words $B_t,1$, paired together. Swap
these pairs first using $(l,r]$. Their readings are one.
Every later reading sees both positions of such a pair or
neither, as required. Projecting its binary sum to the new
letters gives $[\beta_{i(t)}]+[\alpha_{i(t+1)}]$. These are
the independent edge vectors of the incidence tree with the
last cyclic gap removed. Thus the whole system has full rank.
On the incidence graph each new pair subdivides a single edge
into three, preserving connectedness. The resulting matching
has $n=3a-1$ pairs and total length at most
$4L+2m+2d+2(d-1)\le4L+18m$. Deleting the gap pairs at their
known positions and marking the old slots within the $d$
positions recovers the input. Applying the converse to (1)
proves the second line of (3).

One may also retain **both** connectedness and distinct nonzero
columns if both conventions are allowed. In the
[nine-position substitution](all-interval-columns-distinct-in-the-six-return-mother.md#a-local-substitution)
the block types are $0,1,2,3,4,2,0,4,3$, with $1$ the external
pair type. In the bipartite graph the eight internal gaps
form the two paths
$$
             L_0 R_2 L_3 R_4 L_2 R_1,\qquad
             L_1 R_0 L_4 R_3 .
$$
Thus on contracting the internal paths one interchanges the
$L,R$ roles of each old pair at both occurrences. The resulting
graph is the original connected one with its two parts renamed.

[Checks of the path formula, incidence tree, both transfers and basis recovery](verify_prefix_path_swaps.py)
