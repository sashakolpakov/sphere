# One change per step in the free mother

Use a complete ordered binary tree with $h=2^d$ leaves,
$d\ge1$. Initially every internal vertex points left. An
input is **any** sequence of $s$ depths in $0,\ldots,d-1$.
At each step follow the arrows from the root to the indicated
depth and reverse the arrow found there. There are exactly
$d^s$ inputs.

Here is a test for the free mother $F(t,p,q)$ with returns
$t,p,q,pt,qt,qp^{-1}$. It uses
$$
                         n=h-1+s
$$
free letters. No letters at leaves are needed. It refines
[temporary factors](temporary-relays-on-preferred-child-paths.md)
in two ways. The times in the matching suffice to follow each
vertex separately, and the charge at each change uses only
**one** of two products. Each product uses only letters of
one arrow direction.

## Two independent lists of words

Give every internal vertex an initial letter. At each change
replace the old letter $w$ at that vertex by a fresh letter.
These $n$ letters are a free basis. Use any common free basis
for measuring reduced length. Define $U=V=1$ at a leaf. At an
internal vertex $v$ with children $a,b$ and current letter $w$,
use
$$
 \begin{array}{c|cc}
                 & U_v & V_v\\ \hline
  \text{left}    & U_a & V_a w V_b\\
  \text{right}   & U_a w U_b & V_b .
 \end{array}                                                     \tag{1}
$$
Evaluate the following word immediately before a change at $v$,
$$
          Q=\begin{cases}
              V_a &\text{if the arrow points left},\\
              U_b &\text{if the arrow points right}.
             \end{cases}                                        \tag{2}
$$

Charge
$$
                  B=\sum_{w}|w|+\sum_{\text{changes}} |Q| .      \tag{3}
$$
The first sum includes every original and replacement letter
once. One can optimize the two alphabets separately. Indeed the
$U$ words use only letters installed with right arrows and the
$V$ words only those installed with left arrows. Restricting
to either subgroup in a common metric, read the corresponding
words as loops in its right coset graph and erase the edges of
a spanning tree. The resulting free basis gives no greater
length for any of its words. Conversely two such bases can be
combined by free product.

At fixed $d,s$ let $F(d,s,B_0)$ count inputs with $B\le B_0$.
For an absolute $C$,
$$
 F(d,s,B_0) \le C^{n+B_0}
       \sum_{j=7n-2}^{7n-2+4B_0} j\,S_{4j}.                     \tag{4}
$$
In particular at fixed $d$ any finite setup price depending
only on $d$ can be amortized over arbitrarily long words.
For instance a price $A(d)+s f(d)$ on at least $d^{c s}$
inputs for an absolute $c>0$, along unbounded depths and
arbitrarily large $s$ at each such depth, suffices if
$f(d)=o(\log d)$.

## From letters to factors

Use the [insertion and deletion test](inserting-and-deleting-free-factors-in-the-six-return-mother.md).
For each current letter $w$ retain a single factor $z$ for
its vertex. Define the list of a subtree with a distinguished
gap recursively. A leaf has an empty list with its unique gap.
For a left arrow, concatenate the two child lists after putting
$z$ into the gap of the right child. Keep the left child's gap
as distinguished. For a right arrow put $z$ into the left child
and keep the right child's gap.

The products on the two sides of the distinguished gap in each
subtree will be exactly $(U_v,V_v)$. For a letter installed
with left or right arrow respectively take
$$
                 z=U_b^{-1}w \quad\text{or}\quad z=w V_a^{-1}. \tag{5}
$$
Initially these are just the initial letters. The opposite
child, containing the factor, cannot change while that arrow
persists. Thus (5) stays valid for the life of the letter.
For a left arrow the right child's modified product is
$U_b z V_b=w V_b$, and for a right arrow the left child's
modified product is $U_a z V_a=U_a w$. These identities prove
(1) recursively. All factors ever made form a free basis by
triangular substitution, since the extra word in (5) uses only
older letters. The sum of their lengths is at most $B$ by (2).

Insert the initial factors from left to right in their fixed
order. At each change insert the new factor at the distinguished
gap and delete the old one. This is precisely the new list,
since the changed vertex lies on the path to the distinguished
gap. End by deleting all remaining factors from left to right.

## Motion and counting

In the initial traversal the prefix motion from the first
insertion to the end of the list and back to the distinguished
gap costs at most twice the initial inventory. At a change
from left to right go from the insertion gap immediately
before the new factor to the boundary between the children.
The intervening product is $z_{\rm new} V_a=w_{\rm new}$.
Continue to the old factor, paying $|U_b|$, charged at its
installation or zero initially. At a change from right to left
go back through $U_b$ to that boundary, then through
$z_{\rm old} V_a=w_{\rm old}$ in reverse. The deletion gap
is the new distinguished gap.

Only letters installed with right arrows are charged for
these trips, each at most twice. The $U_b$ terms are each
charged at most once, when the corresponding factor is created
or removed. Thus all motion through the last change, including
initialization, costs at most $2B$. Reaching the start for the
final deletion sweep costs at most $B$ and the sweep itself
costs zero. With the factor inventory the edit price is at
most $4B$.

There is an exact inverse from the time matching alone at fixed
$d,s$. Assign the first $h-1$ insertion times their vertices
by the known initial order. In each subsequent pair of steps
the deletion is matched to a **previously named** insertion.
Read off its vertex, assign that same vertex to the new
insertion, and output its depth. Induction recovers the entire
input. Applying the edit test proves (4).

## A version allowing cancellation between the two products

One may instead take the installed **factors** $z$ as independent
basis elements. Let $C,D$ be the actual products to the left
and right of the distinguished gap, starting with one at every
leaf. Use
$$
 \begin{array}{c|cc}
                  & C_v & D_v\\ \hline
   \text{left}    & C_a & D_a C_b z D_b\\
   \text{right}   & C_a z D_a C_b & D_b .
 \end{array}                                                       \tag{6}
$$
Then a sufficient price is
$$
              B'=\sum_z|z|+\sum_{\text{changes}}|D_a C_b|.        \tag{7}
$$
Indeed the intervening product at a change is $z_{\rm new}D_a C_b$
or $(z_{\rm old}D_a C_b)^{-1}$. Each factor on the right-arrow
side pays for at most two such occurrences. The initial factors
are all on the left-arrow side. The previous motion estimate
therefore proves (4) at price (7) as well. The term in (7) can
cancel across the change of child. With (5), its two parts are
$V_a,U_b$. On leaving one child its corresponding part is charged
in (2), and the other part was charged upon leaving the other
child or is one initially. Thus $B'\le 3B$ for these choices.


In fact the positions in the list can be read from the arrows. Number the leaves from left to right.
Each subtree has one vacant position, its preferred leaf, before
inserting any factor from above. At a vertex the current factor
occupies the vacancy of the child opposite its arrow. The
remaining vacancy is in the indicated child, as required by
induction. A change fills that vacancy and vacates the position
of the old factor. The word $D_a C_b$ is exactly the product on
the positions strictly between these two leaves. Thus (7) is
a specialization of the [changing row](a-changing-row-of-free-words-in-the-mother.md)
with the cursor constrained to exchange positions along one path.
Formula (1) gives a separate way to estimate that price using
two disjoint alphabets.

[Checks of the updates, charges, recovery and six-return actions](verify_preferred_path_letter_flips.py)
