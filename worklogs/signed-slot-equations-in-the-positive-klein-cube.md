# Signed slot equations in the positive Klein cube

Consider the [positive cube](a-positive-cube-equation-in-the-klein-mother.md)
with $W^3=1$, exactly one fixed site, and $c(W)=c(C)$. There is
a reversible version with signed cyclic words of arbitrary length.
It also gives a sufficient test for passing from the positive
presentation on $C$ cycles to the full group.

## Two presentations

Use a distinguished letter $r$, one distinguished positive slot
$0$ of $r$ in a singleton row, and one ordinary cyclic word per
other letter. Each occurrence has its own slot $i$, sign
$\epsilon_i$, and letter $a(i)$. Use $C$ to cycle the slots of
each letter, and $W$ to cycle each row in reading order. Write
$\bar i=C^{-1}i$. Give every slot a generator $z_i$. In an ordinary
row $F$ read the slots as $z_i^{\epsilon_i}$. Impose one relator
for each slot $i$ of $F$, namely the whole word $F$ with just
that occurrence changed to $z_{\bar i}^{\epsilon_i}$. The
singleton imposes
$$
                          z_{\bar 0}z_0^2=1.
$$
Call the resulting group $G$. Inverting a whole ordinary row
reverses its cyclic order and negates its signs, preserving $G$.
The quotient $H$ obtained by identifying the slots of each
letter has the ordinary words on those letters and $r^3=1$.

With all ordinary rows positive triples, these are exactly the
cube equations $z_{\bar i}z_{Wi}z_{W^2i}=1$. The following
group arguments do not need the coefficient conditions.

## Two exact eliminations

Use a nonroot letter.

* With one occurrence $u$, orient the row as $u B$. Its own
  equation solves $z_u=B^{-1}$. Each other slot equation in
  this row now forces $z_i=z_{\bar i}$ by cancelling the two
  unchanged parts of $B$. Delete the row and bypass its slots
  in their $C$ cycles. A different letter losing its last slot
  retains one free generator, since all its slots were identified.
* With two occurrences $u,v$ in **different** rows, invert rows
  as needed to write them as $u B,v D$ with both occurrences
  positive. Then $z_v=B^{-1}$ and $z_u=D^{-1}$. Delete these
  slots and use the single ordinary word
  $$
                             B D^{-1}.                         \tag{1}
  $$
  For a replacement in $B$ the equation becomes $D^{-1}B_i=1$.
  For a replacement in $D$ it becomes $B^{-1}D_i=1$, equivalent
  to $B D_i^{-1}=1$. Here $B_i,D_i$ denote the respective
  single replacements. This proves (1) even with repeated letters
  elsewhere. In particular all remaining $C$ orders stay as given.

Both operations preserve $G$ and the quotient $H$ by the same
eliminations. Keep occurrences in a merged word even when its
projection to letters freely cancels. An empty word has no slot
equations. The rules apply to intermediate systems as well.

## A sufficient test by cancellations at either pole

Write $v_i$ for the product of the ordinary row starting at $i$,
without any replacement, and put $v_0=z_0^3$. Within a row all
$v_i$ are conjugate. In $G$ one has
$$
\begin{array}{c|cc}
 & z_i z_{\bar i}^{-1} & z_{\bar i}^{-1}z_i\\ \hline
 \epsilon_i=+1 & v_i & v_{Wi}\\
 \epsilon_i=-1 & v_{Wi}^{-1} & v_i^{-1}.
\end{array}                                                     \tag{2}
$$
Indeed if the rest of a row is $B$, then
$B=z_{\bar i}^{-\epsilon_i}$. The singleton satisfies the
positive line directly. The first column multiplies to one
in reverse $C$ order around a letter, the second in forward order.

Start with all rows unknown. In either list at any letter erase
known rows and cancel cyclically adjacent inverse tokens with the
same subscript. If a single token remains, declare its row known.
Every token in a known row is one in $G$, by (2) and induction.
Thus if all ordinary rows become known, **$G=H$ via the natural
map**. Indeed all their slots agree with their predecessors,
and on the root letter these agreements already imply the one
missing equality at $0$. The singleton can also be declared known
by the same rule. In particular $H\cong C_3$ now suffices.
The rule is sufficient only. It does not assume that projection
to $H$ is faithful in general.

For example use the singleton and two positive rows on letters
$(r,a,b),(a,a,b)$ with slots $(1,2,3),(4,5,6)$ and
$C=(0,1)(2,4,5)(3,6)$. Merge at $b$. The remaining row is
$(1,2,-5,-4)$ on signed slots. In the forward list at $a$ the
three tokens are $v_5,v_4^{-1},v_5^{-1}$, leaving only
$v_4^{-1}$. The projected row gives $r=a$, so $G=C_3$.
Neither nonroot letter initially has just one occurrence.

## Coefficients and inverse expansion

At every letter use two poles, each with one end per occurrence
in the **same** $C$ order. Connect the end of sign $\epsilon_i$
at slot $i$ to the end of sign $-\epsilon_{Wi}$ at slot $Wi$.
This includes the singleton. Require a connected plane rotation
graph. Explicitly, with end rotation $\rho$ and edge exchange
$\lambda$, require transitivity and
$c(\rho)+c(\lambda)+c(\rho\lambda)=2n+2$ on the $2n$ ends.
For positive triples and the singleton, identify each edge by its
positive end. The two rotations on edges are $C$ and
$D=W^{-1} C W$, giving exactly the coefficient test. Inverting a
row preserves the undirected turns and the rotations.

Suppose each ordinary word has signed sum divisible by three
and its prefix sums visit all three residues modulo three.
Then it expands to positive triples, retaining the turn test
and **both groups**. To see this, put the prefix residues in
order at the vertices of a polygon whose sides are the slots.
Neighbours differ. There is a triangulation with every triangle
using all three residues. For length greater than three, if
every colour repeats, remove a vertex whose neighbours differ.
Such a vertex exists since otherwise the colours alternate
between two values. If one colour occurs only once, the rest
alternate along a path. Remove a neighbour of the unique colour
whose own colour repeats on the path. Its two neighbours differ.
Either removal preserves all three colours and gives the desired
induction.

Use a new letter with two occurrences for each diagonal, in a
two-cycle of $C$. Read triangle boundaries coherently so their
outer sides follow the old word and each diagonal is traversed
in opposite directions. Give each side the sign of its residue
increment, represented by $+1$ or $-1$. Each triangle has
uniform sign. Invert the negative triangles. Undoing the
inversions and applying (1) along the dual tree of triangles
recovers the starting word, since the two diagonal signs were
opposite. At either endpoint of a diagonal the incident turn
is subdivided through one of the new degree-two poles.
Equivalently a cut producing rows $uB,v^{-1}D$ replaces the
two turns between $B$ and $D$ by paths through the two poles.
The other turns are unchanged. Thus connectivity and the
plane equality survive even for loops and parallel turns.

For words of lengths $l_j$ the expanded degree is
$N=1+3\sum_j(l_j-2)$, and there are $1+\sum_j(l_j-2)$
cycles of each of $C,W$. All positive triple inputs in the
stated sector qualify without expansion. Conversely mark the
new letters and record which triangles were inverted. These
bits recover the signed input up to renaming and cyclic starts
by merging the marked diagonals. There is no order of merges
to send, since each marked component is a tree and its signed
boundary is determined. The slot rotations of surviving letters
are unchanged. This costs $O(N)$ bits. Consequently the number
of such signed systems up to renaming at fixed expanded degree
$N$, with $G=C_3$, is at most
$$
                     \exp(O(N))\,S_{48N}.
$$
Indeed sum the [positive cube estimate](a-positive-cube-equation-in-the-klein-mother.md)
over the exponentially many connected plane coefficient pairs
up to simultaneous renaming, then apply the marked inverse.

[Checks of the group operations, signs, turn rotations and marked inverse](verify_signed_slots_klein_cube.py)
