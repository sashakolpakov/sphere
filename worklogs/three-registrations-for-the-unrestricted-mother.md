# Three relative registrations suffice

This supplement to [the four-registration reduction](four-registrations-for-the-unrestricted-mother.md)
uses the same right actions, positive input, parity adjustment, fivefold
subdivision, quota trees and physical insertions. It changes the joins
on the inserted positions. The resulting two shortest products use
**three factors each**. The bound $d\le1500d_0$ and recovery by three
masks are unchanged.

For a pair $(b,s)$ put $g=sbs^{-1}$. Its update replaces the current
permutation $D$ by $b^{-1}Dg$. We use one initial positive factor
$(p,\pi)$, then only two pairs of updates on $D$, starting at
$F=p^{-1}\pi p\pi^{-1}$. As in the four-registration reduction we
require $|b|=|s|$, trivial $W(s;b)$ for each pair, simultaneous
connectivity of the two sets of joins, and total length decrease
$2\sum|b|$ ending at the identity. Here $W(s;b)$ has a letter per
$b$-cycle and a positive relator per $s$-cycle. These requirements
give the two shortest products, variation equality and the trivial
based group in [the target test](registering-two-minimal-products-in-the-mother.md).

## Allowing the common label to depend on the parent

As before replace the chosen trees one face at a time. Contract the
other faces' tree edges on each side. On an old face of length $m+1>1$
the projected $P,Q$ lists each have $m/2+1$ classes. Choose an origin
$0$ with both labels nonsingleton. Make one change to the input to the
[interval construction](quarter_route.md):
$$
                         P_0\longleftarrow P_m .
$$
This loses no projected class, and the new origin still has both
labels nonsingleton. In the uncontracted tree use the actual $p$-class
of the predecessor at this slot. The reason for the change is the
five-slot operation below.

The interval construction gives a noncrossing matching $W$ on the new
positions. In the enlarged list of length $N=12m+1$, take the final
reflections $B(i)=-i$, $S(i)=(N+1)/2-i$ modulo $N$. The $P$ side
stays as in that construction, with a distinct fresh class at the two
ends of each pair. On the $Q$ side, assign a fresh class at one end of
each pair and at the other end copy the label of its **parent's closing
position**. For a top-level pair copy $Q_0$. Here the parent is the
smallest enclosing pair in the noncrossing matching. Either end may
be designated for copying.

There is always a choice giving the required $Q$ tree. First identify
equal old $Q$ labels and contract the $S$ edges. On the resulting
vertices the edges of $W$ form a tree. Indeed in the notation of the
interval proof, the $W$ edges on block $A$ give the old tree $T$ via
their $S$ partners. All remaining new slots occur on one alternating
path from slot $0$ to the fixed point of $S$. Equivalently this proves
connectivity, and there are $6m+1-m/2$ vertices and $11m/2$ edges.
No $S$ edge has two old endpoints, so the $S$ edges were independent
after identifying old labels.

Now take each $W$ edge in turn. Delete it from the current tree and
join the endpoint in the component opposite the designated parent
position to that position. The parent position is prescribed regardless
of its future label. Each exchange leaves a tree. These new edges are
exactly the copying identifications. Before contracting $S$ they impose
the required recursive labels, since every chain of copies goes to an
enclosing pair or the old origin. Consequently the $S$ joins on the new
labels are connected and have the tree edge count.

At a singleton face retain its one slot with both labels and use
trivial reflections. The argument replacing one face on the two trees
continues to apply, since every old projected class of the face remains
represented.

## New local operations

We first verify the operations in serial order. Use the same sibling
suffixes, with the same two steps $U_1,U_2$ as for four registrations.
Temporarily suppose both steps have been performed. A list of siblings
then has one common $Q$ label, the one at the gap end $Z$. In each
local block below number the displayed consecutive slots from zero.
For every displayed pair $(b,s)$ one checks
$$
                 b s b^{-1}s^{-1}=(0\ 1\ \cdots\ L-1)
$$
on its $L$ slots. Thus updating collapses the block to slot
$0g=(L-1)b$, fixing all its other positions. Indeed factor the displayed
cycle on the left of $D$, leaving just slot zero at that position.
The update conjugates this remaining order by $g^{-1}$ on the left
and $g$ on the right. The rule also works when a block fills its
entire cycle.

### Five-slot markers

With the pre-insertion indices of the four-registration proof, group
the markers into consecutive blocks
$$
                   z_i,\ w_i,\ i,\ y_{ip^{-1}},\ x_{iF}.
$$
An inserted interval lies just before $z_i$. Use the following pairs.
$$
\begin{array}{c|c|c|c}
 &b&s&\text{survivor}\\ \hline
 \text{regular}&(0\ 1)(2\ 4)&(1\ 3\ 2)&i\\
 \text{origin with interval}&(0\ 1\ 4)&(0\ 3)(1\ 2)&z_i
\end{array}
$$
The second choice is made only at the chosen origin of a nonsingleton
face. In the regular block $s$ fixes slots $0,4$, killing the two
nontrivial $b$-cycle letters. Its triple kills the last letter. In the
special block $s$ fixes $4$, killing the triple letter, and its two
doublets kill the other letters.

Write $X_i$ for the fresh $p$-class containing $x_i,z_i,y_i$.
Every block joins the singleton $w_i$ to $X_i$. A regular block also
joins $X_{iF}$ to the old class of $i$. The special block joins
$X_{iF}$ to $X_i$ instead. Its predecessor is regular, so $X_i$
has been attached to the class of $iF^{-1}$. Each fresh class is
attached once, without joining two old classes. This gives exactly
the indicated change $P_0\leftarrow P_m$. On the other side both
choices join the class of $z_i,w_i$ and the singleton $y_{ip^{-1}}$
to the old class of $i$. In particular the common label for a top-level
list is $Q_0$.

### Reversing one inserted pair

An ordinary pair has the same order $3,2$ as before with a fresh $Q$
label at the opening and the common label at the closing. A reversed
pair still uses the four physical insertions in the earlier proof.
On its eight positions before inserting children the data are
$$
\begin{array}{c|rrrrrrrr}
 &5&6&8&3&9&7&4&2\\ \hline
 p&U&U&U&T&R&S&T&T\\
 \pi&D&E&L&K&L&E&D&H
\end{array}
$$
where $H$ is the inherited common label. Children are inserted between
$5,6$. On the **last seven** positions, numbered $0,\ldots,6$, take
$$
                  b=(0\ 3\ 6)(4\ 5),\qquad
                  s=(0\ 1)(2\ 6\ 5).
$$
The survivor is position $0$ of these seven, physically slot $6$.
The $p$ joins merge $U,R,T,S$. The other joins give $E=L$ and $K=H=D$.
Thus the active pair is $5,6$ with label $H$ at its opening and a
fresh label at its closing. The common label for the children is the
class of $6$, giving precisely the recursive rule. The two fixed
positions $3,4$ of $s$ kill the triple and doublet letters of $b$,
and its two remaining cycles kill the two singleton letters.

## Combining the operations

Let $M=(b_M,s_M)$ be the union of the five-slot and seven-slot
operations. Their supports are disjoint. For every sibling list the
only possible overlap of its suffix and $M$ is the root $Z$.
Specifically $Z$ can be an origin marker $z_i$, the closing $6$ of
a reversed pair, or the closing $2$ of an ordinary pair. In the first
two cases $Z$ is the survivor at position zero of its block, so
$g_M=s_M b_M s_M^{-1}$ fixes it. In the third case $M$ does not
touch it.

The suffix step $U_2$ avoids every root and hence commutes with $M$.
Write $U_1=(b_U,s_U)$. Its first permutation uses only suffix helper
pairs $(X_i,Y_i)$ for $i>0$ in the notation of the suffix proof, never
the root. Only $s_U$ can touch a root, by a transposition from one of
the $Y_i$. Thus $s_U$ commutes with $g_M$, and $s_M$ commutes with
$b_U$. Use the combined first pair
$$
                         b=b_U b_M,\qquad s=s_U s_M .
$$
Its conjugate is $sbs^{-1}=g_Ug_M$. It therefore implements $U_1$
followed by $M$. The lengths of both factors add. Indeed the
$b$ supports are disjoint, and each transposition of $s_U$ has a
private $Y_i$ fixed by $s_M$ and untouched by every other transposition
of $s_U$. The joined classes are the serial ones as well, since each
such transposition simply merges two cycles.

For $W(s;b)$, every first-step suffix pair letter dies by the $s$
singleton $X_i$ of its own triple. Delete the corresponding $Y_i$
from its word. This restores the old $s_M$ cycle at the other end
of that transposition. The remaining words therefore kill all letters
by the block checks above and the unused singletons.

The second pair is the disjoint union of $U_2$ and the final reflections
$(B,S)$. Indeed the second suffix step uses only helper positions
eliminated by the two suffix steps. No such position appears in the
enlarged active lists. Its positive group is trivial by the disjoint
triple and alternating-path tests. The two combined updates give
the same final permutation and both trees as the serial construction.
Each update decreases length by at most twice the length of its first
factor. Since the serial total attains the sum of these bounds, both
combined steps attain equality. This gives the asserted three-factor
comparison with the same physical cost and readback.

[Full construction checks](verify_positive_to_three.py) use the [bounded version of the ordinary pair](two-registrations-for-the-unrestricted-mother.md#uniform-cycle-lengths), which keeps the same two projected labels.
