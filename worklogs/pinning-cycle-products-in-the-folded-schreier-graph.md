# Pinning cycle products in the folded Schreier graph

Compose permutations rightmost first. Use the [pair test](local-pair-slopes-in-the-cubic-mother.md)
on $m>0$ sites. Thus all cycles of $T$ are even,
$$
 D=T^2,\qquad K=ST,\qquad
 \langle S,D\rangle\ \text{transitive},\qquad
 c(S)+c(D)+c(SD)=m+2 .
$$
Let $k=c(T)$ and $q=c(K)$. The free group $F_k$ has one generator
per $T$ cycle. Denote its signed occurrences by $z_i$, alternating
in sign along each $T$ cycle. Equal signed symbols are precisely the
$D$ cycles.

Choose any set $\mathcal R$ of $r$ distinct $K$ cycles. For each
chosen cycle discard its entire word and make one identification in
a labelled graph. The following is a sufficient lower-bound test.

1. Use one vertex $v_i$ per cycle of $S$, and on a separate list
   one vertex $w_i$ per cycle of $SD$. At site $i$ draw the arrow
   $w_i\longrightarrow v_{Ki}$ with label $z_i$ and the reverse
   arrow with inverse label.
2. On each cycle in $\mathcal R$ choose one $i$ and identify
   $v_i=w_i$. Fold equally labelled arrows with common source
   by identifying their targets. Require a single vertex at closure.
3. In $F_k$ require the products of the $z_i$ around just the
   **remaining** $K$ cycles to normally generate $F_k$.

The number of simultaneous conjugacy classes of $(S,T,\mathcal R)$
passing this test is at most
$$
                C^m \sum_{j\le 44(m+r)+k+3r} S_{4j}.               \tag{1}
$$
This includes the case $r=q-k$ where only $k$ words are retained.
For fixed numerical $S,D$ there are at most $m$ named choices per
class since the centralizer acts freely. Thus an unbounded log count
per site in this test would suffice. The underlying action $(S,T)$
is transitive. Changing the pins alone has at most $2^q$ choices.

## One extra site per discarded word

Start with the [arbitrary cycle transfer](cycle-incidence-for-square-roots-in-the-cubic-mother.md#all-square-roots-without-a-numerical-triple-constraint)
using slope $(1,0)$ on each old $T$ cycle. Write $x_i$ for the
site letters and $U_i$ for the cyclic $K$ product starting at $i$.
For a chosen cycle insert a fresh $p$ after $j$ in that $K$ cycle
and fix $p$ under $T$. Thus $S=KT^{-1}$ and $SD=KT$ each have
one old arrow subdivided, $D$ gains a singleton and the coefficient
hypotheses persist. Give the new $T$ singleton slope $(-1,2)$.
Its equations are $U_p=d_p^{-1}x_p^2$, $d_p x_p=x_p d_p$ and
$d_p^{-1}x_p^2=1$. They say $U_p=1$ and $d_p=x_p^2$.
This forces every cyclic $U$ on that enlarged row to be one.
The product equation starting at $p$ defines $x_p$ as the inverse
product of the old letters in the remaining cyclic order.

After these eliminations the original names have exactly
$$
 \begin{aligned}
    U_i &= x_i x_{Ti}, & U_{Ki}&=x_{Ti}x_i,\\
    U_i &=1 && ([i]_K\in\mathcal R),\\
    U_i &=\prod_{j\in [i]_K}^{\longrightarrow}x_j
                        &&([i]_K\notin\mathcal R)
 \end{aligned}                                                       \tag{2}
$$
where products start at $i$. Indeed the old $d$ vanish and cyclic
conjugation gives the second transport. Conversely $U_{Ki}=x_i^{-1}U_i x_i$
makes one product or one pin per cycle sufficient. The eliminated
letters reconstruct uniquely from (2). In particular no old word
was imposed on a pinned cycle.

There are $m+r$ names of total slope weight $k+3r$ before splitting
to triples. Splitting and padding use at most $3(m+r)$ names and
add weight at most $2(m+r)$, so the
[return count](independent-return-replacements-in-the-cubic-mother.md#a-return-on-each-cycle)
gives (1) whenever (2) is trivial. After reversing that expansion,
deleting the inserted singletons recovers all the original data
including the cycles selected, with at most exponential marking cost.

## Exact equality test before imposing the remaining products

In (2) use just the first two lines. The folded vertices above detect
**all** equalities of the following vertex values in this group.
Use the [integrated letters](local-pair-slopes-in-the-cubic-mother.md#integrating-the-extra-relations)
$e,c,\ell$ on cycles of $S,D,DS$, and assign
$$
           y(v_i)=e_i,\qquad y(w_i)=\ell_{Di}^{-1}.
$$
This is well-defined since $D(SD)D^{-1}=DS$.
The integration gives $U_i=e_i\ell_{Di}=y(v_i)y(w_i)^{-1}$.
Write $c_z$ for the letter at signed symbol $z$. Replacing the index
in the integrated equation by $Ti$ gives exactly
$$
        y(v_{Ki})=c_{z_i}\, y(w_i)^{-1} c_{z_i^{-1}} .             \tag{3}
$$
Changing direction exchanges $z_i,z_i^{-1}$. Thus each symbol acts
on the group by a bijection with the indicated inverse. A pin gives
precisely the stated vertex identification. Since the reverse of
the arrow at $Ti$ goes from $v_{KTi}=v_{Di}$ to $w_{Ti}$, the
forward and reverse arrows have to be included in the same fold
test. In particular at $v_i=w_i$, the arrow at $i$ and the reverse
at $T^{-1}i$ have the same source and label. Their endpoints are
$v_{Ki}$ and $w_{T^{-1}i}=w_{Ki}$, as $SD(T^{-1}i)=Ki$. One pin
therefore propagates around its entire cycle.

Here is a finite permutation witness for the converse. On the set
$V$ of folded vertices every letter gives a partial injection by
folding in both directions. Complete the positive letters arbitrarily
to permutations $\pi_z$, taking the inverses on negative letters.
Use the imprimitive permutation group $C_2\wr\mathfrak S_V$ on
$V\times\{0,1\}$. Let $y(v)$ be the flip in block $v$, and let
$c_z$ permute the blocks by $\pi_z$ preserving the second coordinate.
Then $c_{z^{-1}}=c_z^{-1}$ and (3) holds by conjugation.
Different vertices have different values. To respect the required
normalization of one $\ell$, replace every $y(v)$ and every $c_z$
by its right product with the inverse of the selected $y(w)$.
Equation (3) and all comparisons persist. The inverse of the
integration therefore realizes this separation as a genuine
solution of the transports and pins. This argument also treats
disconnected graphs. Without pins it gives a finite witness for
the vertex assertions of the [loop-subgroup test](folding-the-transports-in-the-cubic-mother.md).

It follows that a single folded vertex suffices to kill all $U$.
It is also necessary for the transports and pins alone to do so.
Indeed if every $U_i$ is one then $x_{Ti}=x_i^{-1}$ so the $x_i$
are $D$-constant. Since $x_i=e_i c_i^{-1}$, the $e_i$ are constant
by transitivity. Then $y(v_i)=y(w_i)$ gives a single common value.
The finite witness precludes this if separate folded vertices remain.
With all $U$ one, the last line of (2) gives exactly step 3, proving
the sufficient test. Partial folds do not exclude a later elimination
using those last products.


## Independence of the surviving relators

Let $L$ be the $(q-r)\times k$ matrix of signed sums on the
remaining cycles. Under step 2, $L$ has full **row** rank over
every field. Indeed take a vector in the kernel of $L^\top$, and
extend its values $u_C$ by zero on the pinned cycles. The system
$$
                      x_i+x_{Ti}=u_{[i]_K}
$$
can be solved successively around every even $T$ cycle, precisely
because its alternating sum is zero. In the additive group of
the field this solves the transports and pins, hence every $u_C$
vanishes. Consequently a pass requires **exactly** $q-r=k$ and
gives $|\det L|=1$. Insufficiently many returns leave free
abelian characters even when all transports fold away.

## A repair on eight sites

Take the [second eight-site example](folding-the-transports-in-the-cubic-mother.md#two-eight-site-actions)
$$
 T=(0\,1\,2\,3)(4\,5\,6\,7),\quad S=(0\,1\,4)(2\,7\,3)(5\,6),
 \quad K=(0\,4\,6\,3\,1\,7)(2)(5).
$$
With the slopes there the group has a quotient of order $168$.
Use (2) here instead and pin the long cycle. Initially none of
the six vertices fold. Since $SD=(0\,7\,6)(1\,2)(3\,4\,5)$,
the identifications $v_i=w_i$ on the long cycle alone connect
the six vertices. The two remaining singleton words kill both
generators. Thus one additional site suffices.

## A factorial family with a single pin

Here the flag mother is $\Gamma=A_4*_{C_3}S_3$. We specify the
compressed permutation data for the
[return transfer](independent-return-replacements-in-the-cubic-mother.md).
The imprimitive action below is the auxiliary two-generator
action **before** the single extra site and triple expansion.

Let $n\ge1$, $\lambda=(0\,1\,\cdots\,n-1)$, $\pi\in\mathfrak S_n$.
Write $a_i$ for role $a$ in copy $i$, with $0\le a<12$. Form $S$
from copies of
$$
 (0\,3\,6\,7)(1\,2)(4\,5)(8\,11)(9\,10)
$$
by changing $7_i\mapsto 0_i$ to $7_i\mapsto 0_{\lambda i}$.
For each $i$, include these three cycles in $T$.
$$
 (0_i\,4_i\,2_i\,1_i),\quad
 (3_i\,8_{\pi i}\,5_i\,10_{\pi i}),\quad
 (6_i\,11_i\,9_i\,7_i).
$$
Use the indicated starting signs positive, and pin only the $K$
cycle through $0_0$. The twelve sets of constant role form blocks
for $S,T$, nontrivial for $n>1$. Both $S$ and $D$ are independent
of $\pi$. Each copy is connected under the base $S,D$, and the
modified $S$ cycle joins them. The base $SD$ is
$(0\,1\,5\,6\,10\,11)(2\,3\,4)(7\,8\,9)$ with $11_i$ now going
to $0_{\lambda i}$. Hence
$$
 c(S)=4n+1,\quad c(D)=6n,\quad c(SD)=2n+1.
$$
All $n!$ named choices are distinct and lose at most a factor $12n$
to conjugacy of the compressed inputs. The group (2) is exactly
$$
                  F_{\,n+1-c(\pi)-c(\lambda\pi)}.                \tag{4}
$$

**Folding.** Name each vertex by the least role on its cycle in
the base, retaining the copy index. Write $V=v_{0_i}$ and
$W=w_{0_i}$ for the two global vertices. The following is the
arrow list for each $i$, with $j=\pi i$. Letters $a,b,c$ in the
table have index $i$.

| Site | Source | Target | Label |
|---|---|---|---|
| $0_i$ | $W$ | $v_{4_i}$ | $a$ |
| $2_i$ | $w_{2_i}$ | $v_{1_i}$ | $a$ |
| $1_i$ | $W$ | $V$ | $a^{-1}$ |
| $4_i$ | $w_{2_i}$ | $v_{1_i}$ | $a^{-1}$ |
| $3_i$ | $w_{2_i}$ | $v_{8_j}$ | $b$ |
| $5_i$ | $W$ | $v_{9_j}$ | $b$ |
| $8_j$ | $w_{7_j}$ | $v_{4_i}$ | $b^{-1}$ |
| $10_j$ | $W$ | $V$ | $b^{-1}$ |
| $6_i$ | $W$ | $v_{8_i}$ | $c$ |
| $9_i$ | $w_{7_i}$ | $V$ | $c$ |
| $7_i$ | $w_{7_i}$ | $V$ | $c^{-1}$ |
| $11_i$ | $W$ | $v_{9_i}$ | $c^{-1}$ |

No initial fold is possible on the $6n+2$ vertices. The pin makes
$V=W$. Comparing $0_i$ with the reverse of $1_i$ gives $v_{4_i}=W$.
Comparing $6_i,11_i$ with the reverses of $7_i,9_i$ respectively
gives $v_{8_i}=v_{9_i}=w_{7_i}$. Comparing the targets at $8_j,10_j$
and at $3_i,5_i$ yields $w_{7_j}=W$ and $w_{2_i}=W$. Now $0_i,2_i$
finish the folds. This works for every $\pi$.

**Words.** The singleton $K$ cycles $2_i,7_i$ kill $a_i,c_i$,
where these are now generator names. The other $K$ cycles concatenate
the following segments, with $j=\pi i$ and $h=\pi^{-1}i$.
$$
 \begin{array}{c|c|c}
 \text{segment, excluding next start} & \text{next start}&
                     \text{reduced product}\\ \hline
 0_i,5_i,9_j &0_{\lambda j}& b_i\\
 1_i,3_i,11_j,10_j,6_i,8_i,4_h &1_h& b_i b_i^{-1} b_h^{-1}.
 \end{array}
$$
Make a bipartite multigraph with one vertex per cycle of
$\lambda\pi$ and of $\pi$, with edge $i$ joining its two cycles.
It is connected since $\lambda$ belongs to the generated group.
Each vertex except the pinned one supplies a word, reading its
incident edges once each. Choose a spanning tree rooted at that
one vertex. Eliminate each nonroot vertex word against the edge
towards its parent, in order of decreasing distance. Each pivot
occurs once because the tree edges below it were replaced by
words in nontree edges. There is no root equation. This is an
isomorphism to the free group on the nontree edges, proving (4).

Thus the survivors are exactly the permutations with
$c(\pi)+c(\lambda\pi)=n+1$. Equivalently the ordered incidence
graph just described is a tree. To see the count directly, rotate
at one colour by $\pi^{-1}$ and at the other by $\lambda\pi$.
The two-step successor is $\lambda$. Root at edge zero directed
from the first colour. Conversely a tree with these cyclic orders
and a directed root edge recovers its unique labelling by the
two-step successor (a single cycle by leaf deletion), and then
recovers $\pi$. Such rooted ordered trees correspond to balanced
parenthesis words of $n$ pairs by the tree traversal, giving
$\binom{2n}{n}/(n+1)$ named survivors. The factorial choice was
present after folding, with the entire loss occurring when
the remaining relators were imposed.

[Checks of the imprimitive witnesses, folds, free ranks and eliminations](verify_pinned_cycle_products.py)
