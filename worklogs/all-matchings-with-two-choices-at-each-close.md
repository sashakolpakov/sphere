# All matchings with two choices at each close

Use the [child-list construction](child-lists-and-the-parent-interval-in-the-free-mother.md)
in the free mother $F(t,p,q)$. Allow **any** matching on
$2m$ ordered endpoints. Denote the openings by $l_i$ and the
closings by $r_i$, numbering so $r_1<\cdots<r_m$. There are
$(2m-1)!!$ inputs. In increasing closing order the opening of
$i$ can be put in any of $2i-1$ gaps of the previous endpoints,
including both exterior gaps, before appending $r_i$.

## Two words at each index

Choose a set $I$ of indices. Take independent free generators
$D_i$ at every index and $B_i$ at $i\in I$. Measure in any
common basis of this free group of rank $n=m+|I|$. In increasing
$i$ form the following word in **increasing $j$ order**, and
define the missing $B_i$.
$$
   Q_i=\prod_{j<i}
       \begin{cases}
          1   & r_j<l_i,\\
          B_j & l_j<l_i<r_j,\\
          D_j & l_i<l_j,
       \end{cases}
    \qquad B_i=Q_i^{-1}\quad(i\notin I).                          \tag{1}
$$
Thus the second case records a crossing and the third a pair
strictly inside pair $i$. All terms are known when needed.
When $I$ is full the queries are positive and use no recursion.
When $I$ is empty the rank is just $m$.

Put
$$
              b=\sum_i (|D_i|+2|B_i|+4|Q_i|).
$$
For fixed $m$ and $|I|$ the number of different matchings
admitting this price at most $b$ is bounded by
$$
   \binom{m}{|I|}\binom{2n}{n}\sum_{M=8n+2}^{8n+2+2b}48M S_{2M}.  \tag{2}
$$
Only the number of inputs **after** a price restriction gives
a lower bound at a given size. One may use different sets $I$
and different bases for different matchings.

## Reading a suffix

Use one active symbol at each opening and a neutral symbol at
each closing. For $i\in I$ insert an extra active symbol and
then its own neutral immediately after the ordinary closing.
Each opening is paired with its closing, including these extra
pairs. The labels are
$$
\begin{array}{c|c|c}
 &\text{active}&\text{neutral}\\ \hline
 \text{ordinary }i & A_i=Q_i D_i B_i^{-1} Q_i^{-1} & V_i=Q_i^{-1}\\
 \text{extra at }i & Y_i=Q_i B_i & 1 .
\end{array}
$$
In particular $A_i=Q_i D_i$ when there is no extra pair.
The active symbols form a free basis. Inductively $Q_i$ is
known from previous symbols, so one recovers $B_i$ either
directly or from $Y_i$, and then recovers $D_i$ from $A_i$.
There are exactly $n$ active symbols.

In the chronological row list each neutral followed by its
active partner, in closing order. The product is $\prod_i D_i$
since $V_i A_i$ followed by the optional $Y_i$ is $D_i$.
The second row is the actual expanded endpoint sequence.
Its product is also $\prod_i D_i$. To see this, read from
right to left, taking an ordinary close together with its
optional two extra symbols as a single block of product $B_i$.
The current suffix product has one factor per close already
visited, in increasing index order. Initially there are none.

* At a close insert $B_i$ on the left.
* At an opening, replace $B_i$ by $D_i$. Indeed, the part
  before $B_i$ in the current product is exactly $Q_i$ in (1),
  so multiplying on the left by $A_i$ does precisely this.

In particular the calculation remains valid with any
interleaving of the original endpoints.

Add a neutral at zero to both rows, labelled by the inverse
of the common product. It costs at most $\sum_i|D_i|$.
The second row is now the list of children at each neutral,
with each active assigned to the immediately preceding neutral
or to the last neutral before its run. Every parent precedes
its child in closing order. This gives a rooted tree, with
siblings in opening order. The
[direct count for ordered trees](child-lists-and-the-parent-interval-in-the-free-mother.md#direct-action-and-ordered-trees)
applies since both products agree and the active labels form
a basis. The two rows recover pairing by names. Marking $I$
allows one to discard the extra pairs, proving (2).

## A description using only crossings

Let $h_i$ count closings before $l_i$. Take $x_0=1$ and write
$$
 D_i=x_{i-1}^{-1}x_i,\qquad B_i=x_{i-1}^{-1} H_i x_i,\qquad
 P_i=\prod_{\substack{j<i\\l_j<l_i<r_j}} H_j .
$$
Then (1) is equivalent to
$$
 Q_i=x_{h_i}^{-1}P_i x_{i-1},\qquad
 x_i^{-1}=x_{h_i}^{-1}P_i H_i\quad(i\notin I).                    \tag{3}
$$
Indeed exactly the indices from $h_i+1$ through $i-1$
contribute a factor to (1), so their intermediate $x$ cancel.
One can thus start with an arbitrary basis consisting of the
$H_i$ for all $i$ and $x_i$ for $i\in I$. Use (3) to determine
all other $x_i$. Conversely the $D_i,B_i$ in the input recover
all $x_i$ and $H_i$ by the same equations. Thus these are
inverse basis changes.

In particular one can use any basis on $m$ generators $H_i$
with price $C=\sum_i(|H_i|+|P_i|)$. Taking $I$ full and
the $x_i$ fresh individual letters gives $b\le14m+4C$.
The [binary folding test](binary-rank-and-parentheses-for-free-basis-prices-in-the-mother.md)
applies directly to minimizing $C$, since the queries $P_i$
are positive. There is also a direct way to get the positive
price using the [live list](inserting-and-deleting-free-factors-in-the-six-return-mother.md).
Insert the $H_i$ at their openings in order of closing time,
and delete them at their closings. Each deletion is at the
front. The product before each insertion is $P_i$. Both the
positive price and (2) therefore apply, and (3) lets one impose
the recursion only at selected positions.

[Checks of arbitrary gaps, both descriptions and the signed orders](verify_all_matching_states.py)

## Unrestricted choices of the intermediate words

In (3) one may take $H_i$ a basis in $F_m$ and **arbitrary**
$x_i$ in the same group, using only the first equality to
compute $Q_i$. There is no need to test that the $x_i$ are
independent. Use (2) with $I$ full and price at most
$$
          14m+\sum_i (|D_i|+2|B_i|+4|Q_i|).
$$
Indeed adjoin fresh letters $z_i$, $z_0=1$, and use $x_i z_i$
in place of $x_i$. These new words and the $H_i$ are a basis.
Each of $D_i,B_i,Q_i$ acquires at most two additional letters,
one at each end.

For example one can force $Q_i=1$ at every opening. When
$h_i=i-1$ this is automatic. Otherwise set
$x_{i-1}=P_i^{-1}x_{h_i}$, proceeding in increasing order
of $i$. The unset words can be one. This eliminates all
queries and shifts their cost into the two lists $D,B$.

## Arbitrary labels with a binary rank check

Here one can drop **all** basis constraints on the $B_i,D_i$.
Use any words in any free group $F$ with a measuring basis,
ignore the recursion for $B_i$, and compute the $Q_i$ by the
product in (1). Require just
$$
          \operatorname{rank}_{\mathbb F_2}
                     \big([B_i]+[D_i]\big)_{i=1}^m=m.           \tag{4}
$$
The brackets count letters modulo two. With full $I$, (2)
applies at price $14m+b$. Conversely the input for full $I$
has (4) in every free basis, so even the optimum with the
binary test loses at most $14m$ against the full version.

Indeed let $x_0=1$, $x_i=D_1\cdots D_i$ and
$H_i=x_{i-1} B_i x_i^{-1}$. Then $[H_i]=[B_i]+[D_i]$.
The subgroup $K=\langle H_i\rangle$ is free of rank at least
$m$ by the binary images and of rank at most $m$ by generation.
Thus the $H_i$ form a free basis of $K$. They need not form
a basis of $F$.

Use the Schreier graph on cosets $Kx$, multiplying on the
right. In this graph $D_i$ and $B_i$ label paths with the same
ends $K x_{i-1},K x_i$, by the definition of $H_i$. Therefore
$Q_i$ labels a path from $K x_{h_i}$ to $K x_{i-1}$. Choose
a spanning tree and rewrite all paths in the tree basis,
erasing tree edges. Reversal and concatenation are respected,
and after reduction no length has increased. In particular
the rewritten $x_i$ are the products of the rewritten $D$,
the $Q_i$ are the products in (1) of the rewritten tokens,
and the $H_i$ are still a basis under the identification of
the loop group with $K$. Now apply the preceding arbitrary
choice of intermediate words **in $K$**. This proves the claim.
The proof would fail if each token were rewritten independently
starting at the base coset.

Equivalently use two blocks of unsigned slots per closing.
In the list of blocks in each query choose a partial noncrossing
matching in which every pair encloses only matched slots.
Join each matched pair on the original slots. Require a
bipartite graph and binary rank $m$ for the matrix whose
row $i$ counts slot components in **both** blocks of index $i$
together. With $s$ slots and $h$ unmatched query occurrences
this costs at most $14m+2s+4h$. Give each component a distinct
letter with opposite signs on its two parts. Conversely ordinary
free reduction gives these matchings from (4). Splitting a
letter column into its separate slot components preserves full
row rank, since summing the split columns recovers the original
one.

The [verifier](verify_all_matching_states.py) includes a proper
subgroup generated by cubes, with the intermediate cosets off
the core of its Schreier graph. To perform the rewriting one
can fold the finite chain of parallel paths $B_i,D_i$ between
consecutive vertices, keeping the vertices even when they lie
on attached trees. The loops along the preceding $D$, then
$B_i$, then back along the $D$ give the original $H_i$.
Folding preserves the image subgroup, and the tree readings
can be computed on this finite graph.
