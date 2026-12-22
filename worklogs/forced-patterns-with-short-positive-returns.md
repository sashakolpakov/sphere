# Forced patterns even when every return has length at most six

In the [unavoidable pattern theorem](unavoidable-patterns-outside-both-return-forests.md)
one can impose the full short-cycle condition
$$
       \text{every cycle of } A \text{ and } B=AD^{-1}
                      \text{ has length at most six}.
$$
Thus for any fixed finite list of patterns there are full group
passes of the [numerical test](a-full-numerical-cycle-for-two-positive-lists.md)
at arbitrarily large sizes where every [one-strand record](one-strand-per-edge-outside-a-return-forest.md)
contains linearly many disjoint copies of each pattern. Either
bank, either reading of the strands and every cyclic origin
are allowed. The constants may depend on the list.

The change is to force each witness by **two parallel edges** of
a return graph. Two orders of their positions can be kept even
while cutting all long cycles. The input data for this construction
are noncrossing permutations and the resulting family itself has
only exponential inventory.

## A pair of noncrossing permutations

On $n$ indices take a full cycle $T$ and permutations
$\beta,\gamma$ noncrossing in $T$, meaning
$|X|+|X^{-1}T|=n-1$ for $X=\beta,\gamma$ in transposition length.
Set
$$
        \alpha=\gamma^{-1}T,\qquad S=\beta\alpha^{-1}.
$$
Require $S$ full. Also $\alpha$ is noncrossing in $T$, by the
same length equality. Choose an index $0$ as origin.

Use the following numerical order $D$ on $4n$ names. First
list $x_i,x'_i$ in the order $S$ of indices, then $y_i,y'_i$
in the order $T$, both starting with index zero. Put
$$
\begin{aligned}
 B&=\prod_{i\ne0}(x_i\,y_i)
                  \prod_i(x'_i\,y'_{\alpha^{-1}i}),& A&=BD,\\
 X&=\prod_i(x_i\,x'_i),&
 Y&=\prod_i(y'_i\,y_{\beta i}),\qquad h=XY .
\end{aligned}                                                     \tag{1}
$$
Use $X$ and its $A$ preimage on page zero, $Y$ and its preimage on
page one. The doubled slots in these pages are noncrossing.
Indeed $X$ on the $H$ bank is consecutive within the $x$ list.
On the $P$ bank a preimage endpoint lies just before the $H$
slot of the $B$ image. The $X$ preimages thus occupy the gaps
just before $y_i,y'_i$, except that the slot just before $y_0$
is replaced by the slot just before $x_0$. This only rotates
their restricted order. In that order the pairs join primed
$i$ to unprimed $\alpha i$, which is noncrossing. For clarity,
on consecutive unprimed and primed slots in order $T$, a
matching from primed $i$ to unprimed $U i$ has the split count
$c(U)+c(TU^{-1})$. It is noncrossing whenever $U$ is.
The $Y$ chords on $H$ satisfy this with $U=\beta$. Their preimages
now use the gaps before the $x$ list, with the same change at the
origin. They join the gaps for $x'_i$ and $x_{S i}$, consecutive
in that restricted cyclic order.

The two singleton sites $x_0,y_0$ of $B$ end an alternating path
of $h$ and the transpositions of $B$ through all names. Starting
at $x_i$, the successive names along it are
$$
                 x_i,\ x'_i,\ y'_{\alpha^{-1}i},\ y_{S i} ,
$$
then $x_{S i}$ unless the end was reached. The $B$ words alone
therefore kill all letters. The cycle lengths of $A$ are twice
those of $\gamma$ and $\beta$. In fact
$$
        A^2 x_i=x_{\gamma i},\qquad
        A^2 x'_i=x'_{\alpha\beta\alpha^{-1} i}.
$$
The intermediate names are $y'_{\alpha^{-1}i}$ and $y_{S i}$
respectively.

## Protected positions

Seek distinct disjoint pairs $(j,k)$ away from the origin,
with
$$
               Tj=Sj=k,\qquad \alpha j=j,\quad\alpha k=k.        \tag{2}
$$
In the graph on $A$ cycles the edges for the two $X$ labels at
$j,k$ are parallel. Indeed (2) gives $\gamma j=\beta j=k$,
so the $x$ names at $j,k$ belong to one $A$ cycle and the
$x'$ names to another. At least one of these two edges is
omitted from every forest. In either case its chosen strand
has one of the two forms
$$
    (P_{y'_{T^{-1} i}}, H_{x_i}),\qquad (P_{y_i}, H_{x'_i}),
                 \qquad i\in\{j,k\}.
$$
The four possible $P$ positions are in the interval from
just before $y_j$ through $y_k$, and the $H$ positions are in
the interval on $x_j,x'_j,x_k,x'_k$. These intervals are
disjoint for distinct protected pairs, and are ordered by
$T$ and $S$ respectively.

To arrange the two required orders, start with the
[alternating chain](unavoidable-patterns-outside-both-return-forests.md#two-alternating-matchings-on-a-line)
on $l$ names for the desired pattern. Replace each name in
both orders by a run of 17 consecutive names in increasing
local order. Both alternating matchings stay noncrossing
because internal edges are adjacent and the old matching
edges occur between the same runs as before.

In the chosen order prepend a zero, producing a list of $2n$
entries. The first and last names of the chain are still its
extremes, and the list has alternating even and odd entries.
Indeed in each matching the unmatched endpoint is extreme,
so each chord has an even number of interior names. Thus the
parities alternate along the chain of consecutive names,
starting with the first. Write the entries as
$$
                2a_i,\ 2b_i+1 \quad(i=0,\ldots,n-1),
$$
where $a,b$ are permutations, $a_0=0$, and let $T$ be
the numerical cycle on $0,\ldots,n-1$. The two alternating
matchings, completed by matching zero to the appropriate
extreme in each list, join the primed (odd) positions $i$
to the unprimed (even) positions $\alpha i,\beta i$, where
$$
              \alpha=a^{-1}b,\qquad \beta=a^{-1}T b .
$$
They are noncrossing, so these permutations are noncrossing
in $T$. Put $\gamma=T\alpha^{-1}$, also noncrossing. We have
$S=a^{-1}T a$, the order induced by the natural order of the
even entries.

Inside each run take $j$ to be the position of the first even
entry at or after its seventh name, and $k=Tj$. These are
internal even-odd pairs with at least two further full pairs
following them in the run. Thus (2) holds. Their relative
orders in $T$ and $S$ have the desired pattern. Both $\beta$
and $\gamma$ advance by one on the internal consecutive
pairs here, so their cycles through $j$ have length at least
four. The neighbouring runs used in different protections are
disjoint at these positions.

## Cutting cycles while keeping the two orders

We describe operations that keep $T$ and $S$ by first return
to the old indices. For a $\beta$ cycle of length greater
than three write it as $(a,b,c,\ldots,z)$. Insert two fresh
indices $u,v$ immediately before $a$ in $T$, in that order,
and replace the $\beta$ cycle by
$$
                        (v,a,b),\qquad (u,c,\ldots,z).
$$
Make $v$ fixed in $\gamma$ and insert $u$ just before $a$
in the $\gamma$ cycle containing $a$. Both new permutations
remain noncrossing in the new $T$. For $\beta$ this separates
two successive parts of the old cycle and for $\gamma$ it
inserts next to the old position, with $v$ fixed in between.
Extending the notation to the new data, $S=\beta T^{-1}\gamma$
is obtained by inserting $u$ just before $a$ and $v$ just
before $c$ in the old $S$ cycles. This follows by evaluating
$S$ on $u,v$ and on the old predecessors of $a,c$.

If the other list $\gamma$ must remain unchanged on its old
cycles, first insert an auxiliary $q$ just before $a$ in $T$,
fixed by both $\beta,\gamma$. This inserts $q$ in $S$ as well.
Then insert $u,v$ immediately before $q$ in $T$, splitting
the same $\beta$ cycle but growing the $\gamma$ singleton
$q$ into $(q,u)$ instead. The $\beta$ outputs are still
$(v,a,b)$ and $(u,c,\ldots,z)$ and $v$ is fixed in $\gamma$.
This version also leaves $S$ unchanged on first return.
For a direct check compute
$T^{-1}\gamma$ first. The two-index insertion, whether before
$a$ or before $q$, extends this permutation by $(u,v)$ and
leaves its old values intact. Thus $S$ inserts $u$ before $a$
and $v$ before $c$.

For the dual operation replace
$$
         (T,\beta,\gamma)\longmapsto
                 (T^{-1},\gamma^{-1},\beta^{-1}).
$$
This inverts $S$. The same rules now split $\gamma$.

For each designated pair $j,k$ first use the dual rule with
no auxiliary singleton on the $\gamma^{-1}$ cycle starting
with $k,j$. In original order this inserts the two new
indices immediately after $k$ in $T$, with $T k$ and
$\gamma k$ equal to the same new index. It also inserts one
new index after $k$ in $\beta$. Then use the rule **with**
an auxiliary singleton on the $\beta$ cycle starting at $j,k$.
This gives (2) with $j,k$ together in triples in both lists.
The first inserted index following $k$ in $T$ is fixed by
$\beta$, and $j,k$ are in the protected $\gamma$ triple.

Finish splitting all remaining cycles longer than three in
either list using the auxiliary singleton rule each time.
Each step decreases the sum of excesses over three and does
not grow the old cycles of the other list. These operations
do not insert between $j,k$ or immediately after $k$. In the
forward rule one inserts before a member of a long $\beta$
cycle, and in the dual rule after a member of a long $\gamma$
cycle. Thus (2) and both relative orders of the protected
pairs are preserved. The operations on earlier designated
pairs also leave the indicated internal consecutive positions
of the later runs unaffected. This achieves the length bound
in (1) and supplies at least two cycles of length at most four
in $A$, from an auxiliary singleton and pair in $\gamma$.

## Repetition with bounded lengths

Make an ordinary copy of (1) and a reflected copy as in the
[reflection rule](unavoidable-patterns-outside-both-return-forests.md#both-banks-and-arbitrary-origins).
The latter interchanges the two banks' word lists. Take $q$
copies of each kind alternately on a path. Join pairs of
adjacent copies by left multiplying the disjoint union of
their $D$ cycles by transpositions between distinct copies,
keeping $A$ fixed. Use the two $B$ singleton sites at an
ordinary internal copy for its two joins. At a reflected
internal copy choose one site in each of two distinct $B$
cycles of length at most four. At an end use only one.
Every step joins two numerical cycles by cyclic concatenation.
Consequently the page orders survive, and $B=A D^{-1}$ simply
merges two cycles per join, of total length at most five.
No $A$ cycles change.

The positive words still kill all letters. At a leaf all but
one old $B$ equation are available. For an ordinary leaf the
other singleton starts the elimination along the entire path
of letters. At a reflected leaf the $A$ words suffice.
The merged word now gives the missing word on the neighbouring
copy. Peel inwards to finish. The forest argument survives
the joins, since each copy's vertices in the graph of second
bank cycles stay distinct and a forest restricts to a forest
on the copy.

In the starting pattern include each required permutation and
its inversion, reversal and complement variants. Use two
copies on disjoint successive position and value intervals.
The cyclic order restricted to a packet has only one cut from
the choice of numerical origin. It can interrupt at most one
of the two sets of witnesses, since their intervals within
both the $x$ and $y$ lists are disjoint. Thus every ordinary
packet contributes a pattern copy for the first bank and every
reflected packet contributes one for the second, with distinct
entries in different packets. This proves the assertion.

[Checks of the cycle cuts, orders, witnesses and bounded joins](verify_short_patterns.py)
