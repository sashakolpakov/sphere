# Extra sites in dyadic rows give independent suffix products

Use the [ordered rectangle test](ordered-rectangle-corners-in-the-free-mother.md)
and the axes of the
[dyadic array](dyadic-rectangles-for-the-insertion-prefixes.md).
Take $N=2^d$, $d\ge1$, on the coordinates $0,\ldots,N$.
Put $v(0)=d$ and $v(i)=v_2(i)$ for $i>0$. Start with
$$
   S_0=\{(i,j):N\mid ij\},\qquad h_s=2^s,\quad W_s=2^{d-s}.
$$
A site in row $i>0$ of valuation $a=v(i)$ belongs to the base
exactly when its column is a multiple of $W_a$.

For each $0\le T<N$, put $\tau=v(T)$. For each $0\le s<\tau$
choose an arbitrary subset
$$
      J_{T,s}\ \subseteq\
       \{j:0<j<N,\ W_\tau\mid j,\ W_s\nmid j\}.
$$
For each such choice add the sites $(T+h_s,j)$, $j\in J_{T,s}$.
Their row has valuation $s$, so a site can be added only once.
Write $S$ for the result and $n=|S|$. The theorem below reduces
the extra cost to products at a **single** $T$ at a time.

## The one-dimensional lists

For each $T$ and $0\le s\le\tau$ take the column intervals of
width $W_s$, starting at zero. Split each at its selected columns
in $J_{T,s}$, taking $J_{T,\tau}=\varnothing$. Label the resulting
half-open intervals as follows.

* Each interval ending at a selected column gets a separate letter.
* An interval ending at a multiple $mW_s$ gets a separate letter
  for odd $m$, and the identity for even $m$.

Let $F_{T,s}(k)$ be the label at $k$ and set it to one at $-1,N$.
Use a free basis of all these letters, measured in any common
basis. Let $U$ be the sum of the lengths of the letters, once
each. Define
$$
  D_{T,s}(k)=\prod_{q=s}^{\tau} F_{T,q}(k)
                   \quad\text{in increasing }q,\qquad
  E=\sum_T\sum_{s<\tau}\sum_{j\in J_{T,s}}
                    |D_{T,s+1}(j-1)|.                             \tag{1}
$$

**Claim.** The insertion price of the permutation read from $S$
is at most
$$
                           6U+6E+4n.                              \tag{2}
$$
In particular one may optimize the bases separately at each $T$
and take their free product. The symbol in a tail at level $q$
uses the first selected column **at or to the right** of $j$ in
the current coarse interval, or its terminal label. Many levels
can change at the same column. The proof below also handles that
case.

## The array and its rank

Extend the interval labelled $F_{T,s}$ vertically over $[T,T+h_s)$.
Each nonidentity letter now has its own rectangle. Order by
increasing $s$. At a fixed level rectangles are disjoint. On
$0\le i,j\le N$ use
$$
       A_{ij}=R_i\left(\prod_{s=0}^d
                 F_{\lfloor i/h_s\rfloor h_s,s}(j)\right) C_j
$$
where the middle is empty for $i=N$. Take independent unit
letters $R_i,C_j$ except $C_N=1$, and put $A_{-1,j}=A_{i,-1}=1$.
At a selected column the top corner is in the base, since the
column is a multiple of $W_\tau$. The bottom corner is the new
site. Both ends of a coarse boundary are base sites. Thus all
rectangle corners are occupied. At an empty site a horizontal
side at level $s$ can cross a vertical side at level $q$ only
if $s<q$. Indeed the row is divisible by $h_s$ and strictly
inside a row interval of length $h_q$ aligned to $h_q$.
Consequently the empty word condition holds, with the guard
letters first and last as displayed.

Each interior base site $(i,j)$ with $i,j>0$ is the bottom right
corner of exactly one labelled rectangle, at $s=d-v(j)$.
Indeed the column grid index is odd at exactly this level. An
extra site is a bottom right corner at exactly its own level.
There are no other labelled rectangles. The words
$$
           w_{ij}=A_{i,j-1}^{-1}A_{ij}A_{i-1,j}^{-1}A_{i-1,j-1}
$$
recover all potentials by the array rule. The last row and last
column recover the guards. Strip them from the potentials. In
$A_{i-1,j-1}$ every contributing rectangle has bottom and right
coordinates at least $i,j$ respectively. Hence decreasing $i+j$
recovers every letter. Counting $2N+1$ guards, there are exactly
$n$ generators. This proves that the occupied words form a basis.

## Bounding changes of products

Work first without guards. Write $L_i(k)$ for the product of
levels $s\le a=v(i)$ at row $i-1$ for $1\le i\le N$. These
levels all end at row boundary $i$, so their starts are
$i-h_s$. For $s<a$ the start has valuation $s$, and there are
no selections at this level and start. At $s=a$ the field may
have selections. At row $i$ itself the levels $s\le a$ have
product $D_{i,0}(k)$ for $i<N$ since all their starts are $i$.
Use the empty product for $D_{N,0}$.

Here and below take variation over columns $-1,0,\ldots,N$.
We have
$$
 \sum_{0\le i<N}\operatorname{Var}(D_{i,0})\le 2U+2E,
        \qquad
 \sum_{1\le i\le N}\operatorname{Var}(L_i)\le 2U .                \tag{3}
$$
To prove this change the fields at each column boundary $j$
one at a time, in increasing level. If the old and new labels
are $x,y$, then the product changes at a cost of at most
$|x|+|y|+2|Z|$, where $Z$ is the product of all **higher**
levels just before the boundary. At a coarse boundary $j=mW_s$
this tail is empty for a change at level $s$. For $j>0$, any
level $q>s$ ends its current column interval at $j$ with even
grid index, so its final piece has label one. At $j=0$ the
exterior was empty. At a selected column, for $D_{i,0}$ the
old tail is exactly the term of (1), and for $L_i$ the changed
level must be the last one so its tail is empty. Every label is
entered and left once in the lists grouped by starts, and once
in those grouped by ends. This proves (3).

## The two prices

At a positive row $i$ levels $s>a$ have the same value in
rows $i-1,i$. Let $Z_i(k)$ be their product. For a base site
$(i,j)$, $Z_i(j-1)=1$ by the even grid index rule in (3).
For an extra site $(i,j)$ put $T=i-h_a$. The levels from $a+1$
through $\tau=v(T)$ all start at $T$ and the higher ones again
have even grid index at $j$. Hence
$$
                    Z_i(j-1)=D_{T,a+1}(j-1).                     \tag{4}
$$
In the four-term word for $w_{ij}$ the higher product at $j$
cancels and the higher product at $j-1$ occurs twice. Thus
the unguarded inventory on rows $i>0$ costs at most
$\sum_{i>0}(\operatorname{Var}(D_{i,0})+
\operatorname{Var}(L_i))+2E$. The top row adds at most
$\operatorname{Var}(D_{0,0})$. This includes both axes by using
the exterior value at $-1$. The total is at most $4U+4E$.

In insertion order the unguarded prefix at $(i,j)$ for $i>0$
is $L_i(j-1)Z_i(j-1)$. Remove the last factor at a cost in
variation of at most $2E$ by (4). The remaining samples are
read in decreasing column within each row and are a subsequence
of its full traversal, allowing the identity at both ends.
The top row has empty prefixes. By (3) this costs at most
$2U$ in addition. Restoring guards costs at most two per
occupied site in the inventory. At interior sites only a
conjugation by one column guard remains, and on the axes
at most two guards survive. Within a row all non-axis
prefixes have the same left guard, so each consecutive
distance increases by at most two. The same bound holds at
an end of the row since column zero has empty prefix and
every access to or from it uses at most two guards. This gives
(2). In particular no product over all lower levels is charged
at an extra site.

## Number of choices before charging the tails

For each $1\le\tau<d$ there are $2^{d-\tau-1}$ positive starts
of valuation $\tau$. Per start each level $s<\tau$ admits
$2^\tau-2^s$ possible selected columns. For example restrict to
$\lceil d/2\rceil\le\tau<d$ and choose exactly $2^\tau$ distinct
pairs $(s,j)$ per start from their union. For large $d$ the
binomial count there is at least $(\tau-1)^{2^\tau}$. Thus
there are $\exp(\Omega(Nd\log d))$ different occupied sets on
$n=\Theta(Nd)$ sites. Recording the row and column counts takes
$O(n)$ bits, so the same logarithmic estimate holds for the
distinct permutations. This estimate precedes the price test.
A bound $U+E=o(Nd\log d)$ for that many choices would suffice.
The argument makes the rank and the empty-cell conditions
automatic but leaves the simultaneous suffix lengths (1) to
control.

[Checks of arbitrary selections, simultaneous changes and the two prices](verify_dyadic_extra_suffixes.py)
