# One global involution identity for the unrestricted mother

Use the free mother $F(t,p,q)$ with returns $t,p,q,pt,qt,qp^{-1}$.
The same [two shifted matchings](one-prefix-path-and-a-free-basis-for-every-matching.md)
capture the **unrestricted growth problem** if one imposes a single
global equality. The two generating conditions below distinguish
ordinary generation from normal generation.

## Test and bounds

On $1,\ldots,2n$ take $U=(1,\ldots,2n)$ and a fixed-point-free
involution $\lambda$. Require $\langle\lambda,U^{-1}\lambda U\rangle$
transitive. Write $l_i<r_i$ for its pairs. In a free group $F_n$
choose $2n$ words $v_t$ with
$$
 \begin{split}
    v_1\cdots v_{2n}&=v_{\lambda 1}\cdots v_{\lambda(2n)},\\
    \langle v_t:1\le t\le 2n\rangle&=F_n,\\
    F_n/\langle\!\langle v_{l_i}v_{r_i}^{-1}:1\le i\le n
                            \rangle\!\rangle&=1 .
 \end{split}                                                    \tag{1}
$$
Let $J(n,D)$ count the distinct involutions at $\sum_t|v_t|\le D$.
For an absolute $c$ and $m=N+1$,
$$
 \begin{aligned}
 J(n,D)&\le c^{n+D}\sum_{j=4n}^{6n+D}S_{4j},\\
 S_N&\le c^N\sum_{n=3m-1}^{6m-4}J(n,30m).
 \end{aligned}                                                  \tag{2}
$$
In the second line one may require **each word to have length
at most twelve**. Thus unbounded $\log(1+J(n,12n))/n$ with
that individual restriction is necessary and sufficient for
unbounded $\log(1+S_N)/N$. Indeed $30m\le 12n$ throughout
the indicated range for $m\ge2$. The test constrains only the
products before and after all swaps.

## From the identity to the action

Use the [direct product criterion](direct-product-generation-on-the-schreier-graph-of-any-matching.md)
with a first list of $2n$ positions and a second list traversed
backwards with inverted labels. Match $t$ on the first list
to $\lambda t$ on the second. This boundary matching recovers
$\lambda$ using the indicated numerical order.

All boundary corners give **one** vertex. Write $A_j,B_j$ for
the prefix corners on the lists in their forward directions.
We have $A_0=B_0$. Each pair $l,r$ gives
$$
                 A_{l-\delta}=B_{r-\delta},\qquad
                 B_{l-\delta}=A_{r-\delta}\qquad(\delta=0,1).
$$
The graph on the indices with these edges is the connected
prefix path. Closing the path identifies the end gaps and
recovers the cyclic gaps joined by the two shifted matchings.
Thus the equalities propagate from index zero.
There are $2n$ edges and free rank $2n$.

Use independent $a_1,\ldots,a_n$ in the first factor. At both
positions $l_i,r_i$ of the first list give first label $a_i$.
Use $v_t$ for the second coordinate. In the second list,
read forward, position $t$ of pair $i$ thus carries
$(a_i,v_{\lambda t})$. Both products agree
across the lists by (1). The paired labels generate
$F_n\times F_n$. Indeed they project onto the second factor,
and their subgroup contains $(1,v_{l_i}v_{r_i}^{-1})$ for
each $i$. Conjugating supplies the full normal closure in the
second factor. Projection onto the first is immediate. This
gives the first bound with cost $2n$ for the first labels
and $D$ for the second.

## From an unrestricted walk to a single involution

Start with the [unrestricted walk](one-walk-in-a-free-group-for-the-unrestricted-mother.md)
on $m$ pairs, in $F_m$. Use moving positions at its visits.
Put $A_i$ at the source and the empty word at the target. Use
the walk steps as fixed words in the gaps. Let $v_t$ denote
the moving words and $U_t$ the fixed gaps for this construction.
The product with all moving positions unchanged equals that
after interchanging all pairs, by the walk identity. Both
products end with the same overall walk displacement. The
initial length sum is at most $6m$, at most $3m$ of which
is on moving positions. The pair differences normally
generate $F_m$.

Use the incidence graph with vertices $L_i,R_i$ per pair.
In addition to the $2m-1$ gap edges from $R_{i(t)}$ to
$L_{i(t+1)}$ with labels $U_t$, include a directed edge for
each occurrence $t$ from $L_{i(t)}$ to $R_{i(t)}$ with label
$v_t$. Edges may be read backwards by inversion. Here $i(t)$
is the pair at $t$. Use the original first left vertex as
basepoint. The labels of based loops generate $F_m$.
Indeed one can follow any walk prefix using the empty target
edge at every visit. At visit $t$ this gives the walk value
$X_t$ at its left vertex. Traversing the source edge and
returning by the target edge gives the based value
$X_{s_i} A_i X_{s_i}^{-1}$. Following the prefix to a target
and returning by the prefix to its source gives
$X_{t_i}X_{s_i}^{-1}$. These generate by the walk hypothesis.

## Connecting the graph of gaps alone

As in the [incidence circuit connection](all-interval-columns-distinct-in-the-six-return-mother.md#connecting-the-incidence-graph),
use the cyclic gap graph **without** occurrence edges to
choose at most $m-1$ positions at which to insert pairs.
Each chosen occurrence with initial value $v$ is replaced by
$$
                v\ \big|\ z,\ v,\ v^{-1}\ \big|\ z^{-1}
$$
using a fresh $z$. Outside the bars are fixed words. The
first and last moving positions of the triple make a new
pair. Inside the bars there are empty gaps. Concatenate fixed
words in each gap, discarding any exterior fixed words common
to both sides of the identity. The initial value of the
display is $v$. After all exchanges, if the old occurrence
would have received $v'$, the display reads
$v\, v^{-1} v' z\, z^{-1}=v'$. Thus the global equality
is unchanged. Write $a$ for the new number of pairs, so
$m\le a\le 2m-1$. The new pair differences normally generate
$F_a$, since killing the old differences kills $F_m$, then
$zv=1$ kills $z$ at every new pair.

The loop labels in the graph **with** occurrence edges still
generate, now in $F_a$. Keep the original basepoint. To realize
an old gap, where its initial site has a new pair, first go
from the old right vertex to the new left vertex via the
empty gap and cross the new edge labelled $z$. This cancels
the extra $z^{-1}$ at the start of the changed gap. Where
the terminal site has a new pair, cancel the extra $v$ by
crossing the new edge labelled $v^{-1}$, then use the empty
gap to the old left vertex. Thus all old paths between old
vertices remain available with their old labels. Each new
left vertex is accessible using only old letters via the
old right vertex. The two new parallel edges give a loop
there reading $zv$, so every fresh letter is recovered.

## Eliminating all fixed words

There are now $d=2a$ moving positions. Continue to write
$v_t,U_t$ for their current words and intervening fixed words.
The $d-1$ gap edges by themselves form a tree on the $2a$
vertices. Assign one fresh letter $g_x$ to every vertex $x$
except the basepoint, where $g_x=1$. Change each directed
edge word $w$ from $x$ to $y$ to $g_x^{-1}w g_y$.
This preserves every based loop label. It also preserves
the equality of the two full products since a swap exchanges
parallel edges and both lists use the same start and end.

Replace each gap edge by two new consecutive positions paired
together, carrying its changed word and the empty word.
Their exchange does not affect the product. The incidence
graph stays connected by subdivision of each gap edge into
three. There are $n=a+d-1=3a-1$ pairs and the new free group
has exactly that rank.

All token words together generate $F_n$. Indeed they include
the changed words of every directed edge. The based loops
give all of $F_a$, and the tree edges then recover the $g_x$
from the basepoint outwards. For normal generation, killing
differences of parallel occurrence words imposes precisely
the old differences up to conjugation. Hence $F_a$ dies.
The differences for gap pairs now identify the vertex letters
along the tree, killing all of them. This proves both group
conditions in (1).

The connections add at most $2\sum|v_t|+2m\le8m$ in terms
of the original moving words. The change of vertex letters
adds at most $2d+2(d-1)\le16m$. Thus the total is at most
$30m$. An original gap of length at most six can gain one
$z^{-1}$ on the left, at most three letters on the right and
two vertex letters. No other word is longer. Delete the
gap pairs at their fixed positions, mark the original sites
among the $d\le4m$ moving positions and mark the sources.
This recovers the unrestricted walk pairing at exponential
cost. The walk bound proves the second line of (2).

## Arbitrary powers on the prefix path

In the [path formula](one-prefix-path-and-a-free-basis-for-every-matching.md#formula-with-arbitrary-free-coordinates)
one can now choose **arbitrary integers** $b_i$ in place of
bits. The only cost remains the final sum of token lengths.
For any such choices, any auxiliary order and any basis $H_i$,
define the $p_t$ by the same path and $v_t=p_{t-1}^{-1}p_t$.
They satisfy (1).

In fact with $Y_t$ the current prefix products before the
swap of $l,r$, the induction now uses
$$
     Y_r=H_i^{b_i}Y_l,\qquad Y_{r-1}=H_i^{b_i-1}Y_{l-1}.
$$
The swap still multiplies the intermediate prefixes on the
left by $Y_{l-1}v_r v_l^{-1}Y_{l-1}^{-1}=H_i$. The new prefix
at $r$ is $H_i Y_{r-1}v_l=H_i^{b_i}Y_l=Y_r$. This proves the
induction and the product equality through all swaps. Each
$H_i$ belongs to the subgroup generated by the tokens and
to the normal closure of the pair differences, proving both
conditions.

Conversely suppose each individual swap preserves the product
and (1) holds. Set $H_i=Y_{l-1}v_r v_l^{-1}Y_{l-1}^{-1}$.
These normally generate $F_n$, so their abelianizations form
an integral basis and each $H_i$ is not a proper power.
Product preservation gives $Y_r=H_i Y_{r-1}v_l$.
Writing $C=Y_rY_l^{-1}$ gives $Y_{r-1}=H_i^{-1}C Y_{l-1}$
and $Y_r=Y_{r-1}v_r=H_i^{-1} C H_i Y_l$. Thus $C$ commutes
with $H_i$. Its centralizer in the free group is the cyclic
group generated by $H_i$, giving the required integer $b_i$.
The prefix path then expresses every $p_t$ in the subgroup
generated by the $H_i$. The tokens generate $F_n$, so the
$H_i$ form a basis. This identifies the precise portion of
(1) given by the integer formula.

[Checks of generation by folding, normal elimination and integer powers](verify_global_involution_identity.py)
