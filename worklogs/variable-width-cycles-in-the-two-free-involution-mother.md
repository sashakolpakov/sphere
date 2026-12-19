# Variable widths in an imprimitive action of the two-involution mother

We count a family with an arbitrary permutation of the blocks and
independent permutations at every level, even between blocks of
different sizes. For this family the inverse equations over the binary
field already bound the anonymous count exponentially. A related
bound for the [positive three-letter equation](disjoint-supports-and-a-positive-three-letter-return.md)
allows boundary pins and a controlled excess in the coefficient cycles.

All permutations act rightmost first. Write $|p|=k-c(p)$ for
transposition length on $k$ names, counting fixed points in $c(p)$.

## A counting lemma with a variable power

Let $i$ run over $k\ge1$ names of positive widths $d_i$, with
$m=\sum d_i$. A permutation $\sigma$ preserves widths. At level
$j\ge0$ take any permutation $T_j$ of $I_j=\{i:d_i>j\}$, extended
by the identity elsewhere. Use
$$
 C_j=\sigma^{-j}T_j\sigma^j,\qquad
 \Delta i=\sigma^{-d_i}i,\qquad
 A=C_0 C_1\cdots C_{d_{\max}-1}\Delta,\qquad
 s=\sum_j |T_j|+|A|.
$$
Write $h$ for the number of orbits of $\langle \sigma,T_j:j\ge0\rangle$.
Let $b$ be the dimension of the following space over $\mathbb F_2$,
$$
 f\text{ invariant under }\Delta\text{ and every }C_j,\qquad
            \sum_{j=0}^{d_i-1} f(\sigma^{-j} i)=0
                         \quad\text{for each }i.                 \tag{1}
$$

**Lemma.** The surplus $s-k+h+b$ is nonnegative. Up to simultaneous
renaming, data of total width $m$ with this surplus at most $q$
have at most $\exp(O(m))(2m)^{O(q)}$ possibilities. If $s\le k-h$
and $b=0$, equality $s=k-h$ holds, and the records below consist
of plane permutations joined along a forest.

To prove this, let $p=c(\Delta)$ and let $\ell$ be the number of
orbits of $\langle C_j,\Delta:j\ge0\rangle$. The sum in (1) is
constant on each $\sigma$ cycle by $\Delta$ invariance. Thus
$$
                         \ell\le c(\sigma)+b.                     \tag{2}
$$
Draw a bipartite incidence graph on the $\ell$ orbits and the
$\sigma$ cycles. Each $\Delta$ cycle is an edge. The graph has
$h$ components, since adjoining $\sigma$ to the $C_j$ recovers the
$T_j$. Its cycle rank is
$$
                     e=p-\ell-c(\sigma)+h\ge0.                  \tag{3}
$$
The tuple $C_0,\ldots,C_{d_{\max}-1},\Delta,A^{-1}$ has product
one and total transposition length $s+k-p$. The cycle inequality
on its $\ell$ orbits gives
$$
                    2g=s-k-p+2\ell\ge0.                         \tag{4}
$$
Here $g$ is the total genus of a permutation record described below.
Consequently
$$
    s-k+h+b=2g+e+\big(c(\sigma)+b-\ell\big).                \tag{5}
$$

For detail on the count, make a black vertex for each name and a
white vertex per cycle of each factor of the product-one tuple.
Join a name to the cycle containing it. At black vertices use the
reverse factor order, at white vertices the forward permutation
cycles. The product of these two rotations has $k$ cycles, since
one turn through the factors gives the identity. The sum of the
two vertex counts, minus the number of edges, plus $k$ is
$2\ell-2g$, giving (4) by the ordinary rotation inequality.
Delete the white leaves for level $j$ at names outside $I_j$.
This leaves $m+2k$ edges. One marked position per black vertex
suffices to recover the ordered levels $0,\ldots,d_i-1$ and the
two final factors. Thus no alphabet of size $d_{\max}$ is needed
at the individual edges.

For completeness, a connected rotation record with $N$ edges and
defect $2g'$ in this equality costs $\exp(O(N))(2N)^{O(g')}$.
Contract a spanning tree, keeping its ordered tree and the gaps
of the remaining darts in the tree traversal. In the one-vertex
record delete a spanning tree of the graph on the rotation faces.
Each deletion merges two distinct faces. This leaves one face and
$2g'$ edges, whose end pairing costs at most $(4g')!$. Reverse
the deletions by inserting the marked slots in the one face with
a noncrossing pairing, as each reverse step splits one face.
Trees, slot counts, roots and these pairings have exponential
inventory. The same bound multiplies over components with total
defect $2g$, using a composition for their sizes.

For (3) keep a spanning forest. Root each tree at a tuple component,
and transmit the connected rotation records in tree order. At a
tuple component mark the parent $\Delta$ cycle if present and
the nontree incidences, and use the remaining cycles in the order
given by a rooted traversal. At a $\sigma$ vertex use the cyclic
order of its incident $\Delta$ cycles under $\sigma$, starting
with the parent. Give degrees and nontree slots by unary counts
and bitmaps. Pair the $e$ missing incidences per shore at cost
$e!$. The action of $\sigma$ from one $\Delta$ cycle to the next
commutes with $\Delta$, so one image position in the next cycle
determines all others. Their product of costs is at most $2^k$.
This recovers $\sigma$ and then $T_j$. Together with (5) this
proves the lemma.

## Two blocks of cosets

Use the [mother with two free involutions](two-free-involutions-and-one-shift-in-the-mother.md)
with permutations $a,u,D$ for its generators $x,t,y$. To build
the action choose the data above and also a full cycle $Z$ on the
$k$ names. Use $m$ slots $(i,j)$, $0\le j<d_i$. On these slots
let $J$ advance $j$ cyclically in its block, $\Sigma$ act by
$\sigma$ at every level, $T$ act by $T_j$ at level $j$, and $Z_0$
act by $Z$ at level zero only. Put $W=\Sigma J=J\Sigma$.

On two copies $X,Y$ of the slots define
$$
 P=(Z_0 J)\oplus J^{-1},\qquad Q:X_s\leftrightarrow Y_s,\qquad
 R=T\oplus(T W^{-1}),\qquad V=R P^{-1}.
$$
Use two blocks $+,-$ of these $2m$ names each, with
$$
              a(+i)=-i,\qquad D(+i)=-Vi,\qquad u=P\oplus Q,
$$
extending $a,D$ by inversion. Both involutions interchange the
two blocks, and $u$ preserves them. No cycle type of $V$ is
assumed, so the union of the involutions may have many components.

**Bound.** The number of passing actions in this family up to
simultaneous renaming is at most $\exp(O(m))$. The same holds if
the group test in the mother is relaxed to its binary abelianization
while retaining the plane tests.

Indeed, $(a,u)$ is transitive since $P$ cycles through all the $X$
slots and $Q$ reaches the $Y$ slots. We have $c(P)=k+1$, $c(Q)=m$,
and $c(ua)=c(QP)=m-k+1$, since $(QP)^2$ on $X$ acts by
$J^{-1}Z_0J$. This is the first plane equality. For the second put
$L=QP$ and $M=R^{-1}QR$. Then $M$ matches $X_s$ to $Y_{Ws}$,
so $(PM)^2$ on $X$ is $Z_0$ by commutation of $W,J$. Direct
multiplication gives
$$
      c(Du)=c(PM)=m-k+1,\qquad c(Dua)=c(R)+c(LR^{-1}).
$$
Thus the remaining numerical condition is
$$
                    c(R)+c(LR^{-1})=m+k+1.                     \tag{6}
$$
The inverse-pair equations of the mother become, for one letter
per $a$ pair and one pin,
$$
             z_j^{-1}z_{Pj}=z_{Rj}^{-1}z_{QRj}.                 \tag{7}
$$
Indeed use the inverse pair at $+Pj,-Rj$.

### Cost of returning to a level

The first return of $T W^{-1}$ to level zero is $A$. Starting
at $(i,0)$ one visits levels $d_i-1,\ldots,0$, applying
$\sigma^{-1}$ and then the corresponding $T_j$ at each step.
The width can change at a visit, but a positive level still
descends by one. The product is $C_0\cdots C_{d_i-1}\Delta$ on
this input, and the omitted higher factors fix $\Delta i$.
All cycles meet level zero. Hence $c(R)=m+k-s$.

On $X$, the square of $LR^{-1}$ is
$$
           J^{-1}W T^{-1}Z_0 J T^{-1}
           = B\,(T J^{-1} Z_0 J T^{-1}),\qquad
           B=J^{-1} W T^{-1} J T^{-1}.                          \tag{8}
$$
The second factor is a full cycle on $k$ points, numbered by
$i\mapsto T J^{-1}(i,0)$. Every cycle of $B$ meets this set.
In fact $B$ first applies $T^{-1}$, then $J$, then
$\Sigma T^{-1}$. Its level strictly increases until the site
after the first step is last in its current block, precisely the
numbered case, when the level returns to zero. Let $B_0$ be
its first return on the numbered set. It preserves the $h$
component sets of $\sigma,T_j$. As $LR^{-1}$ exchanges the
copies, (6) now gives
$$
            1+s=c(B_0 Z)\le k+1-c(B_0)\le k+1-h.               \tag{9}
$$
This uses the cycle inequality for a full cycle $Z$.

### The binary obstruction and the order of the components

For $f$ in (1) set $H_{i,j}=f(\sigma^{-j}i)$. Then $H$ is
constant under $T$ by $C_j$ invariance and under $W$ by
$\Delta$ invariance at the last step. Its sum on each $J$ cycle
is zero. Over $\mathbb F_2$ set $z_{X_{i,0}}=0$, fill the other
$X$ letters by the differences
$z_{X_{Js}}+z_{X_s}=H_s$, and put $z_{Y_s}=z_{X_{Js}}$.
The differences along the $X$ part of $P$ remain the same,
since all level-zero values coincide. The $Y$ differences are
also $H_s$, so (7) holds on both copies. A nonzero $f$ produces
a nonconstant assignment. Thus a pass gives $b=0$.

By (9) and the lemma, $s=k-h$, $c(B_0)=h$ and $(B_0,Z)$ is
a connected plane pair with the product convention. It has
only exponentially many anonymous records. Each $B_0$ cycle is
one whole component of $\sigma,T_j$. Attach its record from
the lemma in canonical cycle order in the plane pair, specifying
the image of one representative. The product of these root costs
is at most $2^k$. Thus including $Z$ does not incur a component
permutation cost. This proves the bound.

## Positive triples with boundary pins

Here is a direct consequence for the positive equation, independent
of constructing the full cycle $Z$. Fix named coefficients $A,B$ on
$k$ sites and a subset of anchors. Let $F$ fix the anchors and
$G$ fix all other sites. Count solutions of
$$
                       B=F A F^2 G                              \tag{10}
$$
with the presentation
$$
    U_{Fi} U_i U_{AF^2i}=1\quad(i\text{ outside the anchors}),
    \qquad U_{Ai}=1\quad(i\text{ an anchor}).                   \tag{11}
$$
Equivalently impose (10) outside the anchors only, since the
remaining bijection determines $G$ uniquely. Write $h_0$ for the
number of $A,B$ orbits. Put $q_0=k+h_0-c(A)-c(B)$, the cycle rank
of the bipartite incidence graph of their cycles. If the coefficients
are plane on each orbit in the product convention, this is
$q_0=c(AB)-h_0$.

**Coefficient bound.** If the binary quotient in (11) has dimension
at most $b_0$, the number of named solutions is at most
$$
                          \exp(O(k))(2k)^{O(q_0+b_0)}.           \tag{12}
$$
In particular for no anchors and transitive plane coefficients this
is exponential when $c(AB)=O(k/\log(2k))$ and the group is $C_3$.
This covers the corresponding part of the
[positive return test](disjoint-supports-and-a-positive-three-letter-return.md#the-finite-case-forces-transitivity).
It leaves a possible linear surplus of product cycles in that test.

Give anchors width one and other sites width three. Put
$\sigma=FG$, $T_0=A F^3 G$ and all higher $T_j=1$.
Then $\Delta=F^{-3}G^{-1}$, the lemma's $A$ is the given one,
and $T_0=F^{-1} B F$, so
$$
             s=|A|+|B|=k-h_0+q_0.
$$
The $h$ components are the orbits of $F,G,A$ since $F,G$ are
the restrictions of $\sigma$ to the two width classes. Hence
$h\le h_0$. Each $f$ in (1) gives a solution $U_i=f(i)$ of
(11) over the binary field. For a nonanchor,
$f(AF^2i)=f(T_0 F^{-1}i)=f(F^{-1}i)$ and the three terms sum to
zero. At an anchor $f(Ai)=f(T_0G^{-1}i)=0$. Thus $b\le b_0$.
The lemma gives $h_0-h\le q_0+b_0$ and the claimed anonymous cost.

To restore names, group the $h_0$ given coefficient orbits into
$h$ components. A list of $h_0-h$ joins costs at most
$(2k)^{2(h_0-h)}$. Decode the anonymous components in the order of
these groups, using the lemma independently on them. The total
surplus is additive. Within a group of $t$ orbits, assign the
coefficient orbits at cost at most $t!\le k^{t-1}$, then give
one image per orbit, which forces the remaining names by
transitivity there. The product of the latter costs is at most
$2^k$. This proves (12).

### Exact reading of the pinned rows

In the width-one and width-three specialization, (7) also gives
(11) over arbitrary groups. Put $H_{i,j}=z_{X_{i,j}}^{-1}z_{Y_{i,j}}$
and $U_i=H_{i,0}$. On a width-three block the two successive
comparisons in (7) give
$$
 H_{i,1}=U_{T_0i}^{-1}U_i U_{T_0\sigma^{-1}i},\qquad
 H_{i,2}=H_{\sigma^{-1}i,1}.
$$
Indeed each forward $X$ step multiplies by $H_{T_j i,j}$ and
the forward $Y$ step from level $j$ to the next multiplies by
$H_{T_j\sigma^{-1}i,j}$. The closed products on $Y$ are therefore
the block products of the $X$ increments, reindexed by $\sigma$.
They give $U_{T_0i}=1$ on width one and
$U_{T_0i}H_{i,1}H_{i,2}=1$ on width three. Substitution reduces the
latter to $U_i U_{\sigma^{-1}i} U_{T_0\sigma^{-2}i}=1$.
These are exactly (11) after reindexing. Conversely take all
level-zero $X$ values equal to one, propagate the $X$ values by
the indicated increments and set $z_{Y_s}=z_{X_s}H_s$.
The block products ensure consistency on the full $X$ cycle
and close the final $Y$ steps. This inverts the substitutions
with a level-zero $X$ pin. The coefficient bound does not require
every solution of (10) to admit a $Z$ satisfying (6).

[Checker for the two-block action, first returns, binary dimensions and signed substitutions](verify_variable_width_cycles.py)
