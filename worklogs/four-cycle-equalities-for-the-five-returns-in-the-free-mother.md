# Four cycle equalities for five returns in the free mother

Use right actions. Start with any transitive triple $a,b,c$ on
$n$ cosets. Take the point stabilizer in $F(a,b,c)$ modulo all
first returns with access paths of
$$
       a,\quad b,\quad c,\quad J=P a^{-1} P^{-1} a,\quad
       R=P u^{-1} P^{-1} u,\qquad u=ac,\quad P=b u .
$$
Call this group $K$. The [six-block calculation](palindromic-returns-at-arbitrary-depth-in-the-free-mother.md#from-the-free-group-to-two-commutator-words)
up to the elimination of $L$ realizes $K$ in the two-return
mother $F(t,v)$. Neither a full $u$ nor the shortest-prefix
assumption is required. The two successive block maps are
determined by one image each, so the number $T_n$ of simultaneous
classes with $K=1$ is at most $6M_{6n}\le864 n S_{6n}$.

In the other direction take $c=1$. Its returns kill its arrows
and $J=R=b a^{-1}b^{-1}a$. This is the pure commutator test,
since inversions and cyclic shifts of the commutator give the same
returns. On $3m$ labels take the two permutations of the
[full-cycle triple reduction](recoverable-mergers-and-the-pure-triple-sphere-fraction.md)
in traversal order, using the first as $b$ and the second as $a$.
At most $3m$ names for a simultaneous class preserve the prescribed
product cycle. Hence
$$
                  S_N\le\sum_{12N\le m<19N}3m T_{3m}.
$$
Thus this family retains both growth questions.

## The defect bound

Let $\nu$ count cycles and $o$ count joint orbits. Put
$$
\begin{gathered}
 I=a^{-1}P a,\qquad T=J^{-1}R=I c^{-1} I^{-1}c,\\
 A=o(a,J),\quad B=o(b,R),\quad C=o(c,T),\quad
 F=o(J,R),\quad H=o(c,J,R).
\end{gathered}
$$
Consider the nonnegative integers
$$
\begin{aligned}
 d_a&=n+2A-2\nu(a)-\nu(J),&
 d_b&=n+2B-2\nu(b)-\nu(R),\\
 d_c&=n+2C-2\nu(c)-\nu(T),&
 d_f&=n+2F-\nu(J)-\nu(R)-\nu(T),\\
 e&=\nu(T)+H-C-F .
\end{aligned}
$$
The first four numbers are even by permutation sign. Their
nonnegativity follows by factoring each three-term identity
into shortest transposition lists. At least one merge per new
connection is needed and there are just as many splits. Use
the two factors of $J$, those of $R=b(u^{-1}b^{-1}u)$, those
of $T$, and $JT=R$, respectively.

For $e$, make one vertex per $(c,T)$ orbit on one side, one
per $(J,R)$ orbit on the other, and join them with one edge
per common $T$ cycle. This graph has $H$ connected components.
Thus $e$ counts the edges beyond a spanning forest.

Over **every** field $k$ with its additive group we have
$$
          \dim_k\operatorname{Hom}(K,k)
                 \ \ge\ e+(d_a+d_b+d_c+d_f)/2.                 \tag{1}
$$
In particular finite abelianization forces all four cycle
equalities and the forest simultaneously. If $K=1$ these
conditions apply before testing any nonabelian words.

## Proof by dependencies of Schreier chains

There are $3n$ arrows and
$L=\nu(a)+\nu(b)+\nu(c)+\nu(J)+\nu(R)$ return chains.
Transitivity gives a cycle space of dimension $2n+1$.
The returns span at most $L-A-B-H+1$ dimensions.

Indeed first take all the individual $a,b,c$ cycles. Modulo their
span, each of the following coefficient lists gives zero on
the $J,R$ chains. A function constant on a cycle specifies the
coefficient of the cycle once.

* $(f,0)$ for $f$ constant on $(a,J)$ orbits.
* $(0,g)$ for $g$ constant on $(b,R)$ orbits.
* $(-h,h)$ for $h$ constant on $(c,J,R)$ orbits.

For the first list, sum all $J$ arrows with the given weights.
The access portions of $P a^{-1} P^{-1}$ cancel, and the terms
left are whole $a$ cycles with signs, since the weights are
invariant under both factors. Use $R=b(u^{-1} b^{-1} u)$ for
the second. For the third the weighted sum is that of the
$T=J^{-1}R$ arrows since the weights are invariant under $J$.
The two factors of $I c^{-1} I^{-1}c$ give only $c$ cycles.
This reasoning holds for arbitrary access **words**, since an
access path and its reverse carry the same coefficient.

The overlap of the third list with the first two together
consists of constant $h$, since such an $h$ is invariant under
$a,b,c$. This gives the asserted rank bound. Finally
$$
 2n+A+B+H-L=e+(d_a+d_b+d_c+d_f)/2,
$$
proving (1).

## Counting by one simultaneous conjugator

Assume the right side of (1) vanishes. Define
$$
 D=J c T^{-1} J^{-1},\quad V=R^{-1} b,\quad
 W=o(b,c,J,R),\quad q=o(b,D)=o(V,c).
$$
Then put
$$
                   k=\nu(R)-B-H+W,\qquad l=q-W+1 .
$$
At fixed $n,k,l$ the number of simultaneous classes is at most
$$
                             C_0^n k!\,l! .                      \tag{2}
$$
In particular $k+l=O(n/\log(2n))$ suffices for exponential
growth. This estimate only uses the four equalities and forest.
The two factorials come from different choices and can each
be replaced by products of factorials over compatible types.

To see this, first read $c,J,R$ up to names. The record of
$(J,R)$ consists of the $F$ connected pairs with equality in
the cycle inequality. Likewise read $c,T$ in $C$ connected
pairs. Each record has exponentially many possibilities in its
size. Indeed take the bipartite graph of the two cycle systems
with one rotation reversed, one edge per site. Its circuit count
attains the cycle equality. Record a rooted ordered spanning
tree, the intervening slots and the remaining edge pairing in
tree contour order. The latter is noncrossing since adding edges
must split a circuit each time, in any order.

Align these two records on their $T$ cycles. Their incidence
is a forest, so root each tree and supply each new connected
record in traversal order with its incoming cycle marked.
Process outgoing cycles in deterministic order. An offset
aligns each correspondence since the cyclic orders are given.
All marks, delimiters, tree shapes and offsets cost $O(n)$
bits in total, using $\log_2 s\le s$ for a cycle of size $s$.

Next read $(b,R)$ on its $B$ orbits by the same equality
argument. Align these records and the $H$ preceding ones on
the $R$ cycles. Their incidence has $W$ components and $k$
edges outside a spanning forest. Mark the extra ports and
apply the forest procedure, then allow $k!$ pairings of
the unused ports or group them by length. Offsets still cost
$O(n)$ bits. We now have $b,c,J,R$ up to names.

Finally the exact remaining numerical condition on $P$ is
$$
                       bP=PV,\qquad DP=Pc .                     \tag{3}
$$
Indeed $R=bP^{-1}b^{-1}P$ and $I=J^{-1}P$. Thus $D=PcP^{-1}$
by the word for $T$. Conversely define $a=b^{-1}P c^{-1}$.
The word for $R$ follows at once. The second equation gives
$R=J T=P c^{-1}P^{-1}J c$, forcing the word for $J$ as well.

Each of the $q$ source orbits of $(b,D)$ must correspond to
one target orbit of $(V,c)$ of the same simultaneous type.
Both orbits lie in individual $W$ components. These arrows
between the components give a connected graph by transitivity,
since $P,b,c$ generate the action. Read the $W$ components with
all their earlier data in the order of a spanning tree here.
Mark ports as before, including their directions. Each matched
orbit needs only one site image, since (3) propagates it
uniquely. The $l$ extra arrows cost at most $l!$ choices of
endpoints, or the product over orbit types. This proves (2).

## The full group test in these coordinates

Write $p_i$ for the label on the $P$ arrow from $i$. A labelled
word is pure if every cycle product is one. Normalize the arrows
of $c,J,R$ to one. Use lists $x,p$ satisfying
$$
\begin{aligned}
 x_i&=x_{iR}, & p_i&=p_{iD},\\
 y_i&=x_i p_i x_{iP}^{-1}, & y_i&=y_{ib},\\
              \prod_{i\ {\rm along}\ Z} y_i x_{iac} x_{ia}^{-1}
                 &=1 &&(Z\text{ any cycle of }a).
\end{aligned}                                                     \tag{4}
$$
The resulting $b$ labels are $x_i^{-1}x_{ib}$. Remove the
redundant common left multiplier of $x$ on each $(b,R)$
orbit by setting one $x$ there to one. Also set to one the
labels of any spanning tree of arrows of $b,P$ between the
$H$ components. The presentation is precisely $K$.

First show that $T$ is pure. Use the two identity products
$J T R^{-1}$ and $(I c^{-1} I^{-1})c T^{-1}$. On the corresponding
orbits each product is minimal by the equalities. In such a product
all cycle conditions but one imply the last, by rooting the
[tree on circuits](two-minimal-permutation-products-in-the-quaternion-action.md#eliminating-each-tour)
at the missing cycle. Only the $T$ cycles are in question.
Remove a leaf of the forest of shared cycles. All cycles but
the incident one are known at that vertex, so it too is pure.
Continuing proves purity throughout. Both products now admit
potentials on their orbits. These potentials differ on a shared
cycle by one left multiplier. Choose the multipliers along the
forest to obtain the claimed normalization on each of the
$H$ components.

The minimal product $b(P^{-1}b^{-1}P)R^{-1}$ likewise gives
one potential $x$ per site with $x_i=x_{iR}$ and the indicated
$b$ labels. The identities (3) on labelled arrows say exactly
that $y$ is $b$-constant and $p$ is $D$-constant, respectively.
For example on $bP=PV$ the label of $V$ starting at $iP$
is $x_{iP}^{-1}x_{iPV}$ since $R$ has identity labels.
The label on $a=b^{-1}P c^{-1}$ is
$x_i^{-1}y_i x_{iac}$. Its pure products are exactly the last
line of (4) after cyclic shift. Conversely these labels solve all
five returns by the labelled identities (3). Normalizing on the
last tree removes the residual changes of coordinates on the
$H$ components with the basepoint fixed.

[Checks](verify_five_return_defects.py) compare (1) with the
original Schreier matrices over two fields. They also compare
the numbers of assignments in the symmetric group of degree
three before and after the substitutions (4), accounting for
both sets of normalization choices.
