# Exponential recovery for mixed column exchanges

Use the [matched cycle and its two trees](positive-rows-on-a-matched-cycle-with-independent-letter-exchanges.md)
and [the exchange rank theorem](mixed-column-exchange-rank.md), including
the notation $R=rM$ on the $2d$ cells and the three lines of (1).

**Theorem.** The number $W_d$ of passing records, including the matching,
orientations and all disjoint exchanges in arbitrary columns, is at
most $K^d$ for an absolute $K$.

The argument counts the specific records satisfying the two trees.
It does not bound the general positive three-letter problem. The key
step is a two-sheet action forcing two apparently unrelated names
to be in the same component of a graph.

## Names at the four incidences

Use visit names along $R$ starting at cell zero. Write $a(x)$ for
the visit containing site $x$ in $A$, with $a(24d)=0$. An ordinary
site of cell $v$ has name $v$ up through the selected position in
its residue, and $Mv$ after it. Define $b(x)$ to be the name at
$Px$, corrected at a cell end to $Mv$ as in the rank proof. For
the extra site both names are zero. For ordinary rows $a,b$ are
opposite members of the cell pair if $X=1$ and equal otherwise.

In the $C,D$ graph retain the short classes from the rank proof.
The other classes will be called ignored. In particular $C$ has
just one ignored cycle. In $C^{-1}$ its order is the order of $A$
with the rows of $\mathcal R$ deleted. Indeed on each residue
$C^{-1}=P^3(P^{-1}\alpha P)\alpha$ interchanges the continuations
at two pairs of selected sites in opposite order. The segments
cut off in the three residues are precisely the three short classes.
Thus the giant order for $C$ is the reverse of this shortened
order and is known without $M$.

At either end of an exchange the four incidences in (1) carry the
following symbols. A retained class is a separate symbol of its
own. An ignored contact carries the indicated visit name.
$$
\begin{array}{c|c|c|c}
 j&A&C&D\\\hline
 0 & b(x) & C_{Qx}:a(x)&D_x:a(x),\quad D_{Px}:b(x)\\
 1 & a(x),\ b(x)&C_x:a(x)&D_x:a(x)\\
 2 & a(x)& C_x:a(x),\quad C_{Qx}:a(x)&D_{Px}:b(x)
\end{array}                                                        \tag{1}
$$
Here $C_z:u$ means the retained symbol $C_z$ if present and $u$
otherwise, and likewise for $D$. An active end therefore has two
distinct retained symbols and two visit names. If it is active
in **both** trees, these names are opposite. If it is active in
only one tree they agree. An inactive end has the same name in
all four positions.

Join corresponding symbols at the two ends of each exchange. The
following fact concerns binary assignments constant across all
these links.

## Two sheets force equality on mates

Suppose $w_v$ is a bit per visit name and there are bits for the
retained symbols satisfying all links of (1). Then
$$
                          w_v=w_{Mv}\quad\text{for every }v.        \tag{2}
$$
Lift the original shift to two sheets, adding the bit $p(x)$ on
the step from $x$ to $Px$, with
$$
 p(12v+11)=w_{rv}+w_{Mv},\qquad p(x)=0\ \text{elsewhere}.
$$
Lift $\alpha$ and every exchange with zero change of sheet. For a
bit function $u$ on sites, preservation of its potential means
preservation of $t+u(x)$ on a site $(x,t)$.

The original $A$ preserves the potential $u(x)=w_{a(x)}$.
Indeed within a visit there is no boundary twist, and the step
to the next visit adds exactly the change of name bits. The extra
site has the bit of cell zero. The same potential works for
$C,D$. To see this, $A^{-1}C^{-1}=\alpha P^{-1}\alpha P\alpha$
has pairs $(I_2,J_8),(I_6,J_6),(I_{10},J_4)$ with zero twist
and equal visit names. Also $u(Px)+p(x)=w_{b(x)}$ has equal values
on each $\alpha$ pair, proving the assertion for $D=P\alpha P^{-1}$.
For $C$ and $D$ independently, replace $u$ on each retained cycle
by its assigned bit. These cycles have no sheet changes, so their
potentials are still preserved.

In a transposition conjugated by a lifted permutation one compares
the endpoint potentials after adding the conjugating sheet change.
For $P$ this gives $w_{b(x)}$ on ignored contacts. For $Q$ the
change is $q(x)=p(P^{-1}x)$. Since $PQ=D$ preserves $u$,
$$
                  w_{b(Qx)}+q(x)=u(x).
$$
If $Qx$ is ignored in $C$, then $b(Qx)=a(Qx)$, so the corrected
bit is $w_{a(x)}$. At a retained contact $Px$ or $Qx$ the respective
changes $p(x),q(x)$ vanish, by the role list. This proves exactly
the comparison rules (1).

All transpositions in each line of the rank formula now preserve
its potential. Since the formula uses only conjugations and cyclic
rotations of products, it works for the lifted permutations as
well. Thus every cycle count for $A',C',A'C'$ doubles. The base
coefficient action is transitive by finiteness of the positive
group. The lifted sum is $2n+4$, so the cycle inequality
$c(U)+c(V)+c(UV)\le 2n+2$ for a transitive pair on $2n$ sites
forces exactly two lifted orbits. Each contains one site over every
base site. Let $\phi$ be the orbit bit, which toggles under a sheet
flip.

Write $H=Q'(P')^{-1}$, so $P'=A'H$ and $C'=HA'H^2$, and put
tildes on lifted permutations. The differences
$$
            Y_i=\phi(\widetilde H z)+\phi(z),\qquad z\text{ over }i,
$$
are independent of the sheet. They satisfy
$Y_{Hi}+Y_i+Y_{A'H^2i}=0$ by the identity for $C'$ and invariance
under the lifted coefficients. These are the
[positive relations after renaming](disjoint-supports-and-a-positive-three-letter-return.md#the-finite-case-forces-transitivity).
The two trees give group $C_3$, so all $Y_i$ vanish. Thus $\phi$
is invariant under the lifted $H,P',Q'$.

It follows that every modified column incidence from row $x$ to
letter $y$ has sheet change $f(x)+g(y)$ for row and letter bits
$f,g$. Indeed use $\phi$ on letters and pull it back through any
column on rows. The same bits work on the original columns. Undo
exchanges from the leaves of the row tree. At a remaining leaf all
but one of its original incidences are restored and have zero
sheet change, since no original incidence in $\mathcal R$ crosses
a cell boundary. The doubled occurrences still connect all rows
and letters after losing one incidence, by the
[internal graph calculation](positive-rows-on-a-matched-cycle-with-independent-letter-exchanges.md#the-counting-inequality).
Thus the missing original incidence also has equal endpoint bits.
The exchanged occurrence of this same letter has zero change as
well, so the two affected rows have equal bits. This restores the
other incidence with its prescribed change.

The original columns now give $f=g$, $f(Px)+f(x)=p(x)$ and
$f(\alpha x)=f(x)$. Thus $f$ is constant per cell and agrees on
matched cells. Write $f_v$ for that value. The boundary equations,
including the zero step at the extra site, give
$f_{rv}+w_{rv}=f_{Mv}+w_{Mv}$. Since $rM$ is full, $f_v+w_v$
is constant. This proves (2).

## The graph that recovers the names

Use the graph $J$ of the rank proof. Separate the ends at $*$
into individual leaves, called roots here. The components are
rooted trees or unicyclic graphs. At each root replace its actual
visit name in (1) by a fresh symbol specific to that root. Thus a
component with $s$ cell pairs has $2s$ name symbols, plus one root
symbol if rooted. Its **link graph** uses these symbols and its
retained classes, joined according to (1). The incidences depend
only on the roles at the ends of the exchanges and the abstract
pairs.

We claim that all its name symbols, including the root if present,
are connected. First consider branches, directed away from a root
or cycle. Every new child is active in both trees at its incoming
edge. Its subtree on $q$ pairs has just $q-1$ internal edges, so
in each of the two original trees the incoming edge must serve
as a parent edge for a vertex in the subtree.

Process the cycles first, then the branches outward. In the graph
of $C,D$ with all ignored vertices collapsed, every new pair adds
at least two rank increments on its incoming exchange. On a pass
there are exactly two, since the rank proof already requires two
per pair on the cycles. In column 1 both child names are joined
to old names by $A$ chords. In column 0 or 2 one child name is so
joined. Its other name is an ignored contact. The two retained
contacts of the child are distinct new vertices, so the third
edge of this exchange in $C,D$ must already be dependent before
adding the child. Thus its parent contact was either ignored or
connected to an ignored contact by earlier edges through retained
classes. Taking the path up to its first ignored end joins the
second child name to an earlier name of the same component. This
proves the branch assertion.

For any unicyclic component, take a binary assignment constant on
links there. It extends to a solution on the actual names in (1).
Use zero on other unicyclic components. On each rooted component
use a constant bit on all its symbols. This bit must equal the bit
at the actual visit of its root. Each rooted component therefore
points to just one other component, possibly itself, with the bit
prescribed if the target is unicyclic. Follow the arrows to a
prescribed bit or choose zero on a directed cycle and propagate
back. This gives the extension, since different components have
disjoint pairs and retained classes.

By (2) each pair in the given component has equal bits under
every such assignment, so its two symbols are connected. Every
exchange in that component joins the names on its two sides by at
least one $A$ chord. This proves the claim by connectivity of $J$.

## An exponential record

Store the components without visit names, with their local roles
and column choices. Their total description has $O(d)$ bits.
Indeed a unicyclic component is a cyclic list of rooted trees,
allowing cycles of lengths one and two. Ordered trees cost linearly
many bits by parenthesis traversal and all role marks have bounded
alphabets. Order the components by the least actual visit of their
cell pairs. Store these minima as a subset of the $2d$ names, and
distinguish the corresponding name symbol in each component.
The type of each visit cell is also recorded.

The $A$ chords, with endpoint marks, have an exponential record
by the [noncrossing encoding](mixed-column-exchange-rank.md#recovering-the-records).
To propagate names through retained classes we need two more facts.

**Ignored $D$ contacts.** A path through retained $D$ classes between
ignored ends must start and finish on the same original $D$ cycle.
Otherwise collapsing the ignored cycles strictly decreases the
rank, impossible on a pass. Every ignored end at an active row
uses one of these four cycles, shown with its name from (1),
$$
      I_7\ (I),\qquad I_9\ (J),\qquad
      \{I_4,J_{10}\}\ (I),\qquad \{PI_{11},J_6\}\ (J).
$$
This follows directly from $D=P\alpha P^{-1}$. All active
occurrences on one such cycle have the indicated name. A root
contact on such a cycle also has that name except at a raw
$PI_{11}$ contact. There the root name is $R(J)$, including the
extra-site convention. Mark this exception when needed. Hence
the name at either end of the path determines the other. A path
with only root ends in a component adds nothing.

**Ignored $C$ contacts.** Encode the component of the giant cycle
in the original $C$ transposition graph, before any collapsing.
Keep its cyclic orders, all incidence roles and the positions on
the giant. This costs $O(d)$ bits. Here are details of the order
and count. Put one dart per transposition end immediately before
its site in the original $C$ order. At equal sites put the darts
in the order the left multiplications are performed. Following
this order and swapping the two darts of each transposition
reproduces the updated cycles on the sites. Indeed one goes to
the next site, applying the successive exchanges of its incoming
end. Between sites the event indices strictly increase. Thus
there are no cycles consisting only of darts.

In the giant component with $v$ original cycles and $e$ edges the
updated count is $e-v+2$, since there are exactly $v-1$ merges
there by rank equality. If $e>0$ suppress the original sites,
retaining the dart order. Apply the disjoint dart swaps of a
spanning tree first, merging the $v$ orders to one. Every remaining
swap must split. Encode this ordered tree, the gaps containing
the remaining darts and their noncrossing pairing in the merged
order. The tree uses a parenthesis traversal, gaps cost linear
space by unary counts, and the pairing uses a stack. For $v=1$
use the sole order with a marked origin. The case $e=0$ needs no
map. Mark the giant vertex and read its incidences from a chosen
origin. Each giant site has at most two darts, so their positions
and local marks cost linear space as well. At retained vertices
store the role and transposition position of each dart, identifying
each incident end uniquely by the disjoint-row rule.

This record transports a name along any path through retained
$C$ classes with ignored ends. A known initial name and the role
locate its dart on the giant. At a raw contact the name is the
visit itself. At $Qx$ this is also true unless $P^{-1}x$ is a
cell end. In that case the visit of $Qx$ is the predecessor under
$R$ of the name at the contact. Indeed for $P^{-1}x$ at the end
of $v$, the site $Qx$ belongs to the visit of $Mv$, while the
name in (1) is $rv$, also when $x$ is extra. Mark this case and
the actual site role at the dart, distinguishing the extra site
as well. At a giant site the raw or $Q$-shifted flag distinguishes
the two possible darts. These rules locate the dart in either
direction. From this dart follow the
path in the stored map using its marked incidences at the retained
vertices. The final dart reveals the name at the far end.

Finally propagate from the distinguished name of each abstract
component. The direct $A$ links are read from the chords using
the raw and shifted visit rules. At offset 11 the shifted slot
is the extra site exactly when $R b(x)=0$. Paths through retained classes
stay entirely in $C$ or entirely in $D$, and the preceding two
rules read their other ends. The connectivity claim therefore
recovers all visit names. We now know $M$ in visit names and
$r=RM$ restores the numerical order. Every exchange is known
from its roles and its pairs, and at a root the row role and
recovered visit name identify the ordinary row or the extra site.
All records have linear bit cost, proving the theorem.

[Checks of the binary lifts, ignored contacts and component propagation](verify_mixed_exponential_recovery.py)
