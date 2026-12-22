# Arbitrary return lengths in the free mother

Take the [free mother](free-mother-actions-with-one-list-of-positive-returns.md)
$F=F(u,v)$ with an index-$n$ subgroup $H$. On the cosets put
$K=U,\ P=V^{-1},\ R=PKP^{-1}$, where $U,V$ are the images of
$u,v$ and products act rightmost first. In particular the
positive-return problem prescribes
$$
             o(K,R)=1,\qquad 2c(K)+c(K^{-1}R)=n+2
$$
and requires normal generation in $H$ by the returns of $u,v,[u,v]$
with all access paths. Write $T_n$ for that count up to conjugacy.

**Bound.** With no restriction on either generator's cycle lengths,
$$
                         T_n\le C^n\lfloor n/8\rfloor! .             \tag{1}
$$
The same estimate holds for the
[cycle-length powers](variable-powers-in-the-two-coefficient-mother.md)
with $KR$ in the cycle equality. The estimates below need only
full binary rank of the incidence matrix of $K$ cycles against
$P$ cycles, with columns indexed by the $K$ cycles. In the first
application this follows by abelianizing the positive presentation
modulo two. In the second the matrix is square unimodular.

Here is a finer bound at **fixed** $K,R$, requiring neither cycle
equality. It applies also to the general
[flag pairing problem](binary-components-of-ternary-returns-in-the-flag-mother.md#the-pairing-problem)
with $n$ turns and any number of visits per row. Take a square
nonsingular row basis, a nonzero determinant term, and the strong
components $D$ of the dependencies from matched column to all
visits of its row. For each matched row $j$ of a component, let
$\ell_j$ count its visits **inside** that component, including
repetitions. Put
$$
  d_D=|D|,\qquad h_D=\sum_{j\in D}\ell_j,\qquad
  t_D=\sum_{j\in D}(\ell_j-2)_+,\qquad
  b_D=\min\{d_D,\lfloor h_D/8\rfloor,\lfloor t_D/5\rfloor\}.
$$
Index rows by their matched columns here. The number of answers
is at most
$$
              C^n\max_{\text{answers}}\min_{\text{choices}}
                             \prod_D b_D! .                         \tag{2}
$$
In particular it is exponential when one can arrange
$\sum_D t_D\log(1+t_D)=O(n)$, regardless of maximum length.
For a nonsingleton block every row has at least two internal visits,
so $t_D=h_D-2d_D$. In the square incidence case these are the
[blocks of edges belonging to some perfect matching](decoding-the-incidence-blocks-at-cycle-length-powers.md).
The two initial cycle equalities each allow only exponentially many
anonymous coefficient pairs by the connected plane rotation count.
Since $\sum h_D\le n$, (2) implies (1).

## What the decoder knows

Use two sets of poles, the cycles of $K$ and the cycles of $R$.
Turn $i$ joins the two ports named $i$. The unknown pairing and
cyclic alignment cross from the $K$ port $i$ to the $R$ port $Pi$.
This is exactly $PK=RP$. Alternating crossings with turns reads
the cycles of $P$ and the binary matrix above. For general pairings
the two sets need not be distinguished. Supply initial alignments
locally by choosing starting ports and directions, at total linear
bit cost. The crossings will pair equal ordinals.

Use the [local block decoder](localizing-the-ternary-bound-in-the-flag-mother.md#locating-a-block-using-marks-only).
It only needs one bit per port marking the internal visits of
chosen rows. Omit the length labels. At a marked port follow turns
through already solved unmarked crossings until another mark or
a pending crossing. Closed components of unsolved poles, meaning
those without any pending path, are whole blocks. Indeed on a
true block the shortened turns connect all its poles by binary
rank and strong connectivity. A sink among remaining blocks is
always ready. This proof uses no length bound.

We are thus given turns on the $2d$ poles of one block, with
$h$ turns and $d$ independent rows. One option is a direct
matching of these poles in at most $2^{2d}d!$ ways. We give
the other two options next. All extra marks cost $O(h)$ bits.

## Splitting hidden return words

Orient each alternating row arbitrarily for the proof. If a row
has length $l\ge4$, write its crossings as $x_1,\ldots,x_l$,
its turn after $x_i$ as $a_i$, and $a_0=a_l$. Insert $l-3$ fresh
poles with two ports each along turn $a_0$, in order **from the
$x_1$ end**. Insert one fresh two-port pole on each of
$a_2,\ldots,a_{l-2}$. An insertion on a turn replaces it by a
chain of turns, one more turn than the number of inserted poles.

Pair the successive poles on the first chain with those on
$a_2,\ldots,a_{l-2}$ in the indicated order. Align the ports so
that the side towards $x_1$ on the chain crosses to the side
towards $x_i$ on $a_i$. With $z_i$ the new crossing at $a_i$,
the unoriented circuits read, suppressing signs,
$$
 x_1 x_2 z_2,\qquad z_{i-1}x_i z_i\ (3\le i\le l-2),\qquad
                       z_{l-2}x_{l-1}x_l .
$$
This is valid for repeated letters or coincident original poles.
Adding all these binary rows gives the old one. For any values
of the old variables satisfying it, the first $l-3$ rows give
the unique values of the new variables. Thus the square matrix
stays nonsingular. For signed words one can equally take successive
partial products and their inverses.

Crucially the decoder is only given **the number of insertions
on each original turn**, in unary. This costs at most $3h$ bits,
since at most $2h$ new poles were inserted. Give the local port
orders as before. No indication of which turns lie on the same
word or which new poles are paired is used. Deleting the new
poles from the resulting list of matched pairs recovers the old
answer by restriction. In particular this split has no hidden
ordering cost.

The new square basis has lengths at most three and exactly
$t=\sum_j(\ell_j-2)_+$ triples. Mark each port by row length **now**.
As in the [two-visit forest](localizing-the-ternary-bound-in-the-flag-mother.md#the-charge-within-one-block),
the one- and two-visit rows form a forest including ground.
Propagate all pairs in its ground tree. Each other tree is visible
on its two separate sides. Aggregate each side in rooted port order,
marking corresponding roots. The remaining $t$ columns have full
binary rank and at most $6t$ ports, with crossings by ordinal.
The [fifth bound](a-fifth-from-preserving-a-high-degree-in-the-flag-mother.md)
gives $C_0^t t^{t/5}\le C_1^t\lfloor t/5\rfloor!$ possibilities,
interpreting the empty case as one. This proves the third option
in (2).

## Paying from the visit count

For the second option start again on the original block. Maintain
a forest on undisclosed variables with one parameter per tree.
Each tree has two connected sides represented by paths of turns
shortened through earlier disclosed variables. Each forest edge
stores two paths between its original endpoint variables, one
on each side. They match corresponding sides and suffice to
propagate the pairing from one endpoint variable to the other.
Initially all trees are singletons. Keep a square nonsingular
basis on the tree parameters. Count actual visits, even if two
cancel in a binary entry. No active basis row is a forest row.

Use the following operations, always emptying the first two
possibilities before the third.

1. A one-visit row gives a turn between mates. Disclose its tree
   and delete its column and this row.
2. A two-visit row meets distinct trees by independence. Its two
   turns join both sides, in some correspondence. Make this a
   forest edge, identify the parameters and delete the row.
3. If some tree $v$ has at least six visits, expand the
   determinant along its column. Choose a row $j$ whose entry
   and complementary cofactor are both odd. Deleting that row
   and column thus leaves a nonsingular minor. Let $b$ be the
   number of visits to other trees in this row.
   * If $b\ge2$, explicitly pair one variable of $v$, disclose
     its whole tree and delete this row and column. The total
     visit count falls by $\deg(v)+b\ge8$.
   * If $b=0$, the turn after some visit joins opposite sides
     of $v$. Otherwise every crossing changes side and every
     turn preserves it, impossible around an odd number of visits.
     Disclose $v$ for free by a path between mates and delete
     this row and column.
   * If $b=1$, pay for $v$ and delete its column and row $j$.
     The discarded row now supplies a one-visit turn through
     the newly known crossings. Disclose the tree of this last
     visit as well. Its column occurs in the remaining minor by
     nonsingularity. Delete that column and a row leaving a
     nonsingular minor. The combined loss is at least
     $\deg(v)+1+1\ge8$.

When a tree is disclosed shorten through its crossings in every
retained row. Each identification replaces two columns by their
sum in the remaining rows, preserving nonsingularity by the
eliminated equation. For the free disclosure using opposite
sides, the connecting turn together with the path in the tree
between its endpoint variables gives a path from a pole to its
mate. These operations never increase the number of visits.

Suppose $s$ explicit pairs were used and the remaining parameters
and visits number $r$ and $h'$ respectively. We have
$$
                 8s+h'\le h,\qquad 3r\le h'\le5r.
$$
At this point aggregate the remaining forest sides. Splitting
the remaining rows as above uses $t'=h'-2r\le3h'/5$ triples.
Hence
$$
             s+\lfloor t'/5\rfloor
             \le s+3h'/25\le h/8 .
$$
The explicit pairs cost $s!$ times an exponential factor, by
marking the two shores and giving a bijection. Multiplying by
$\lfloor t'/5\rfloor!$ gives the desired factorial bound.

## Decoding without the elimination order

Here a shortened turn can be arbitrarily long, so a bound per
shortened turn would not suffice. Work instead in the original
block. Mark the explicit pairs and the starting poles of the
following instructions.

* For a free disclosure give a walk from a pole to its mate as
  above. Expand each shortened turn into original turns with
  intervening known crossings. At the end of one shortened turn
  it is permissible to choose a new port of the same pole.
* After any first disclosure in a tree, propagate along its
  edges outwards. For each child give a walk taking one edge
  turn from child to parent, crossing the now known parent
  pair and returning on the other edge turn to the child's mate.
  A change of port after crossing is permitted.

As in the [walk decoder](binary-components-of-ternary-returns-in-the-flag-mother.md#decoding-without-paying-for-a-schedule),
the instructions specify turns and crossings explicitly. An
intervening crossing on an expanded turn takes the incoming port
and the next turn uses the matched port automatically. Other port
choices cost $O(1+\log(1+\deg))$ bits at the current pole.
Stop at an unknown crossing and retry when possible. Any completed
instruction gives a true pair by induction. The earliest unfinished
instruction in the proof order can always complete.

Each forest edge is used once for propagation and at most once
on a first disclosure path, since then its whole tree is solved.
The two shortened turns of this edge are disjoint portions of
one original row. The separate turn for a free disclosure likewise
comes from its own discarded row. Distinct rows never reuse an
original turn. This pays for all expansions by $O(h)$ bits.
On a first disclosure path a tree vertex occurs at most twice.
For propagation the switch at a parent may be made at the aligned
port of that very edge, since the two visits were single actual
visits when the edge was created. Starting one walk at each
child costs linear total bits by summing the original degrees.
These observations pay for all explicit port choices too.

Finally mark the ports of the residual forest edges at their two
active visits and the ports of the remaining basis visits. These
are read through the already disclosed crossings. The forest sides
are corresponding copies because each edge was made from two
actual visits. Mark aligned roots, traverse by port order, and
use the resulting ordered lists of remaining ports. This gives
the aggregate problem with $h'$ turns without naming its trees.
This completes (2).

[Checks of the turn chains, the row ranks and the disclosure costs](verify_long_return_splitting.py)
