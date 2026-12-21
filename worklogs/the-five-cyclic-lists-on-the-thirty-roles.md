# The five cyclic lists on the thirty roles

Use the notation of the
[involutive insertion](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
and the cyclic reading `i,Ci,Ki,CKi,CZi,Zi` of the
[six-crossing comparison](two-permutation-pairs-and-the-six-crossing-equations.md).
Old names are the noninserted ones. Put $K=CB$, $Y=CBC^{-1}$,
$Z=BCB$, $W=YZ$ as there, using rightmost composition. A pair of
letters such as $AD$ means an actual class of chambers modulo
steps in the other two colours, retaining multiplicities even if
the endpoints agree in the quotient.

Both constructions select a tree on $A,C$ using the $AC$ classes
and another on $B,D$ using $BD$. The unused edges, called free,
are matched across the two graphs using chamber witnesses. The
[graph of cross labels](cross-label-components-and-the-omitted-incidences.md)
gives **exactly** the component count in the
rank order $(3,0,2,1)$, both for all parity-two rows and for
rows admitting two disjoint pairs of adjacent equal names.

* Take one vertex per $AB,AD,BC,CD$ class.
* In a chamber whose $BD$ is in its tree, join $AB$ to $AD$
  and $BC$ to $CD$.
* In a chamber whose $AC$ is in its tree, join $AB$ to $BC$
  and $AD$ to $CD$.

For other four-colour actions with the same insertion pattern,
take the same graph and also make the following identifications.
For each matched free $BD,AC$ with specified witness chamber $s$,
identify all $AB$ values on chambers having the same $(BD,AD)$
as $s$, and all $CD$ values on chambers having the same $(AC,AD)$
as $s$. With these identifications the component count remains
exact.

## Substitution table

Number the $W$ role types as in the
[three matched returns calculation](three-matched-returns-determine-the-universal-cubic-extension.md).
An old $W$-cycle is indexed by its type and a chamber class in the
last column.

|Type|Roles|Class|
|---|---|---|
|0|0,26,15|BD|
|1|1,10|CD|
|2|2,9|CD|
|3|3,12,29|BD|
|4|4,23,25|BC|
|5|5,6|CD|
|6|7,20,27|AC|
|7|8,28,19|AC|
|8|11,24,16|AD|
|9|13,22|AB|
|10|14,21|AB|
|11|17,18|AB|

For role $0$ through $25$ use the black chamber of its path.
For $26$ through $29$ use the white one. The table follows by
applying $CBC^{-1}BCB$ on the three-step paths and the two
connecting paths, exactly as in the [thirty-role substitution](pinning-the-visible-components-of-a-universal-twisted-square.md#from-a-four-colour-action-to-two-permutations).
For example, the roles $0,26,15$ follow a black chamber, its
$a$ neighbour, and then that neighbour's $c$ neighbour, cycling
along the $a,c$ return. The other two entries per role are
checked by the same path table. In particular $BD$ is the class
under $a,c$, which can have unbounded length.

Read type numbers as occurrences on a **common chamber** in each row.
Up to cyclic shift and reversal the possibilities are the following.
A superscript $x$ means the white chamber obtained from the black
path origin across colour $x$. A superscript $w$ means the white
origin of the connecting path. Entries without superscript are
at the black origin.

|Cyclic list|Starting roles|
|---|---|
|$0,5,2,1,4,3$|$0,2,3,5,10^b,25$|
|$1,2,5,8,7,6$|$1,6,8,9,11,27^w$|
|$3,11,10,9,8,0$|$12,14,15,17,22^d,24$|
|$9,10,11,4,6,7$|$13,18,20,21,23,28^w$|
|$4,3,0,8,7,6$|$4^a,7,16^c,19,26^w,29^w$|

This second table is obtained by reading at the six indicated
points with the preceding type table. Every one of the five lists
occurs on **both** shores.

## Insertions

For every type I insertion at $i$ the classes $[i],[Ki],[Ci]$
and the new point $i^+$ merge. Indeed extend all permutations
to fix new points, let $s$ interchange every $i,i^+$ and let
$t$ interchange every $Ki,i^+$. Then
$$
 C'=tC,\qquad K'=Ks,\qquad Z'=Zs,\qquad
 W'=t(YtY)Ws.
$$
The last formula acts by three transpositions per fresh point,
involving only the indicated classes since $YK=C$.
Each new point can decrease the old cycle count by at most two.
The final coefficient equality with transitive coefficients forces
exactly this decrease at each insertion. Thus each merge is
literal with no splitting, even simultaneously. The new row at
$sj$ for old $j$ is its old cyclic list with these identifications.
In particular $[C'sj]=[Cj]$ even when $sj=j^+$, since $Kj$ and
$Cj$ were merged. All remaining rows at the selected old $i$
are constant.

The triples merged in type notation are

|Role|Types|Selected on|
|---|---|---|
|23|$4,10,11$|every $AB$|
|11|$8,2,5$|every $CD$|
|5|$0,3,5$|tree $BD$|
|8|$1,6,7$|tree $AC$|
|26|$0,7,8$|white matched witness|

Write $b,a,e,d$ for types $9,8,4,1$ respectively on a chamber,
using lowercase here only for the four cross classes. These
classes all remain distinct as indexed. Types 10 and 11 are
equal for each $AB$, and 2 and 5 equal for each $CD$. Their
common values have merged into specific $e$ and $a$ classes.
At tree $BD$ the two types 0 and 3 are equal, and at tree
$AC$ types 6 and 7 are equal. On a matched free pair, type 0
at its $BD$ and type 7 at its $AC$ both equal the witness value
of $a$. Its type 3 is a private symbol $p$ of the free $BD$
and type 6 is a private symbol $q$ of the free $AC$. None of
the private symbols coincide, by the merge list.

## Exact components

In the first four lists cancel the adjacent 2 and 5 or the
adjacent 10 and 11. The residual supports in binary are
$$
 d+e+0+3,\qquad d+a+6+7,\qquad
 b+a+0+3,\qquad b+e+6+7,
$$
where numbers still indicate the type occurrences. For tree
indices these give the four asserted graph links with a second
disjoint adjacent cancellation. For a free $BD$ the first list
has weight four. The third has weight two exactly when $a$
agrees with its witness, giving $b=p$ by cancelling 8 and 0.
For a free $AC$ the fourth list has weight four. The second has
weight two exactly when $a$ agrees with its witness, giving
$d=q$ by cancelling 8 and 7. Every private symbol has at least
one such contact, so removing these symbols by the two stated
identifications preserves the component count.

The fifth list is $e+3+0+a+7+6$. If both indices are tree
indices it gives $e=a$, already connected via $b$ or $d$.
If only $BD$ is free it has weight two only when $a$ agrees
with its witness, giving $e=p$ already connected via $b$.
If only $AC$ is free the same argument gives $e=q$ via $d$.
If both are free then $e,p,q$ are three distinct odd terms.
This proves both assertions about the graph.

For ranks $(3,0,2,1)$, $AD$ names a particular edge within a
particular tetrahedron. $BD$ marks an endpoint of an edge. Thus
on fixing $AD,BD$ at a witness the corner $AB$ is fixed. This
continues to hold at a loop edge, since the ends are distinguished
in the $a,c$ return. Also $AC$ fixes the face occurrence in
the tetrahedron, so $AC,AD$ determine its side $CD$. Neither
extra identification operates in this rank order.

## Reading the rank-order graph

The $AC$ tree is a tree of tetrahedra joined across faces, with
one selected incidence for every remaining face. The $BD$ tree
is a tree on vertices using edges, with one selected incidence
for every remaining edge. Start with one corner per vertex of
each individual tetrahedron, and identify corresponding corners
along the tetrahedron tree. Join the endpoints of each occurrence
of an edge of the vertex tree. The number of components equals
the count above. Indeed each $AD$ is attached to the chosen
endpoint $AB$ or both, and each $BC$ is attached to the chosen
tetrahedron corner $AB$ or both. Each $CD$ attaches to the
$AD$ on either chosen incident tetrahedron and to the $BC$ at
either chosen endpoint. All those attachments already agree by
the links on $AB$, so nothing further merges.

In particular on a one-vertex input there are exactly $N+3$
components for **every** pair of trees. The tetrahedron tree
starts with four corners and adds one per further tetrahedron.
The vertex tree has no edges. This prevents this specific
embedding and rank order alone from achieving a sublinear count
on one-vertex inputs.

## Allowing either witness shore

The same proof applies to the pure-square choices in
[pure-square transfer](universality-of-the-pure-twisted-square-in-the-flag-mother.md).
Roles 13,1,4,7 replace 23,11,5,8 and make respectively the
identifications $(9,10,11),(1,2,5),(0,3,4),(6,7,8)$.
Thus the adjacent cancellations still hold, and the four
surviving cross-class types are still 9,8,4,1. Role 24 (type II)
at a black witness merges $(0,7,8)$ just as 26 at a white
witness. To check mixed insertions, take $s_0,s_1$ on the two
disjoint lists, $t=Ks_0K^{-1}$. Then
$$
 C'=tC,\quad K'=Ks_0s_1,\quad Z'=s_1 Z s_0s_1,\quad
 W'=t(C s_1 C^{-1})Y^{-1}t s_1 Z s_0s_1 .
$$
Move $Y^{-1}$ across $t s_1$ by conjugating both factors
separately, in their displayed order. No commutation between $t$
and $s_1$ is needed.
This time each type II insertion joins $[i],[Ci],[Y^{-1}i]$
and the new point. The same cycle-count equality proves all
merges literal. In either type all of $[i],[Ci],[i^+]$ agree,
so the row at $s_0s_1j$ again gives precisely the old list
modulo merging, and the extra row is constant.

For the argument only the separate choices of the specified
classes matter. Black choices at 1 and 7 made on a single
$b$ path are distinct indices. Where needed, they may be chosen
independently in the arbitrary-degree version. The [two-tree proof](universality-of-the-pure-twisted-square-in-the-flag-mother.md#realizing-both-trees-in-the-permutation-table) uses the disjoint-path choice to bound cycle lengths.

## The residual equations in the pure construction

Use the choices $1,13,4,7$ and either witness shore. From now on
use the [successive join rule](transporting-internal-arrows-after-the-first-six-crossing-joins.md).
A round forms all consequences of two disjoint adjacent equalities
in a cyclic six-letter row in the **current** partition, then
takes the equivalence relation generated by those joins. The
preceding graph gives the partition after the first round.
The later rounds have an exact calculation on just the cross labels.

At a chamber use $a,b,d,e$ as above. Put
$$
                 (r,s)=(0,3),\qquad (u,v)=(7,6)
$$
in type notation, so $(r,s)$ belongs to its $BD$ and $(u,v)$
to its $AC$. For a free $BD$, its pair after round one is
$(a,b)$ read at its witness. For a free $AC$ it is $(a,d)$
at its witness. On a tree label the pair has equal entries,
both given by the insertion table. In the following each literal
threefold repetition stands for three consecutive crossings.
The five lists are
$$
 (r,d,d,d,e,s),\quad (u,a,d,d,d,v),\quad
 (r,a,b,b,b,s),\quad (u,b,b,b,e,v),\quad
 (e,s,r,a,u,v).                                             \tag{1}
$$
We have rotated or reversed some lists.

At any subsequent round take these directed arcs.

|Label|Reference arc|Local arcs at a chamber|
|---|---|---|
|$BD$|$r\to s$|$a\to b,\ d\to e$|
|$AC$|$u\to v$|$a\to d,\ b\to e$|

Compare each local arc with its reference. Common starts join
ends, common ends join starts, and a loop on either arc makes
the other a loop. These are exactly the rules of the first four
lists. Cancelling two consecutive copies of a repeated entry
leaves a cyclic square. Either end copy may be kept, so every
adjacency in that square is available. Conversely any useful
two disjoint cancellations must either cancel two of the three
copies together, or pair the two outer copies with the same
symbol on both sides. In the second case the same join follows
by keeping one outer copy instead.

For the fifth list add two shortcuts in the same round.

* If $(e,a)=(s,r)$, join $u,v$.
* If $(a,e)=(u,v)$, join $r,s$.

To verify exhaustiveness, number the consecutive pairs of the fifth
list $0,\ldots,5$, starting at $e,s$. The table gives the two
remaining entries and, when needed, a common intermediate
entry supplied by the square rules in that round.

|Cancelled pairs|Join|Intermediate entry|
|---|---|---|
|$0,2$|$u,v$|shortcut|
|$0,3$|$r,v$|$d$|
|$0,4$|$r,a$|$d$|
|$1,3$|$e,v$|$d$|
|$1,4$|$e,a$|$d$|
|$1,5$|$a,u$|$b$|
|$2,4$|$e,s$|$b$|
|$2,5$|$s,u$|$b$|
|$3,5$|$r,s$|shortcut|

Even the two shortcuts follow one round later. For the first,
$d=r=a$ by the $BD$ arc $d\to e$, so the $AC$ arc $a\to d$
becomes a loop. For the second, $d=v=e$ by $a\to d$, so $d\to e$
becomes a loop. Thus at stabilization the square rules alone
suffice. This description keeps a **distinguished occurrence**
of every label. It only compares an arc to that occurrence.
Comparisons between two arbitrary local arcs are addressed below.

In rank order $(3,0,2,1)$ the two $BD$ local arcs compare the
two endpoints of the edge in a tetrahedron and in a face,
respectively. The two $AC$ local arcs compare corresponding edge
and vertex entries of the tetrahedron and the face. For instance
if a non-tree face agrees at one vertex across its two
tetrahedra after round one, its free $AC$ reference becomes
a loop in round two. Every remaining vertex comparison across
that face then closes by round three. This is a statement about
partitions. The counting estimate for two rounds alone makes
no claim about the cost of a third round.

## Exact rank by splitting the omitted incidences

The arc calculation has an alternative on the **edges** of the
[omitted incidence graph](cross-label-components-and-the-omitted-incidences.md)
$J$. Assume its full binary first-return hypothesis and the
binary rank test on the inserted action. Write $P$ for the
cross graph before the possible extra identifications at witnesses.
The vertices of $J$ are the free $BD,AC$ labels. Each chamber
with both labels free gives a separate edge. Give the star of a
$BD$ vertex its full alternating $a,c$ chamber order, retaining
empty places where the other label is on its tree. Do likewise
with $b,d$ at $AC$. Here letters naming a colour refer to the
original Schreier generators.

Each gap in a star is one **port**, carrying the local arc
shared by its two chambers. At $BD$ a colour $c$ gap carries
$a\to b$ and a colour $a$ gap carries $d\to e$ in cross-label
notation. At $AC$ the colour $b,d$ gaps carry $a\to d,b\to e$.
Keep the two gaps even on a two-chamber star. Cutting a star
at some ports replaces its vertex by one vertex per consecutive
piece, leaving the chamber incidences on the corresponding
pieces. One cut by itself does not split the vertex.

Here is the count after **any** number of rounds in the pure
construction. Begin by cutting the witness port $a\to b$ at
each free $BD$ and $a\to d$ at each free $AC$. Also cut each
other port of that same kind at that label with exactly the
same original $a$ value as the witness. This gives the graph
$J_1$ for round one. To pass from $J_j$ to $J_{j+1}$, cut each
port at which one of the four square rules against the reference
applies in the current partition. For the first shortcut cut
the $AC$ port $a\to d$ in the indicated chamber, for the
second the $BD$ port $d\to e$. Ignore cuts on tree labels.
Then with $q_j$ the number of blocks after round $j$,
$$
                       q_j=1+\beta(J_j).                         \tag{2}
$$
Here $\beta$ counts ordinary graph cycle rank, including
parallel edges. One may omit the shortcuts for a calculation
of the final partition.

To prove this formula, start with a binary value $h$ at each
vertex of $P$, constant on components. For a chamber $t$ put
$$
                \chi_t=h_a+h_b+h_d+h_e .
$$
This is zero outside $J$. At a port write $\Delta$ for the sum
of the values at the ends of its arc. At each place in a star
the sum of the two neighboring port values is $\chi_t$.
Consequently $\chi$ is a binary circulation on $J$.
If it vanishes, every port at a given free label has one common
value $\Delta$. Set the private symbols at that label to the
head values at the witness and use the ordinary merged values
elsewhere. This makes all four square sums zero, and hence
also the fifth sum. The
[six-crossing rank test](two-permutation-pairs-and-the-six-crossing-equations.md#a-full-rank-system-on-cycle-names)
forces $h$ constant. As $c(P)-1=\beta(J)$, this gives an
isomorphism modulo the constants onto the entire circulation
space of $J$.

After any cuts including the witness, being a circulation
on the split graph means exactly that $\Delta$ at every cut
port equals $\Delta$ at the witness. Indeed the sum over
each consecutive piece telescopes to the difference of its
boundary values. At the extra initial cuts these equations
identify the heads with the witness head, as required. At a
square rule the common endpoint, or the loop, makes equality
of port sums precisely the asserted join. In a shortcut the
square rules of **that same round** already give $d=a$ for
the first, or $d=e$ for the second, as shown above. Thus
the stated extra cut makes the desired reference a loop.
There is no extra condition at a tree label since it and
all its local arcs are already loops. This proves (2) by
induction. In particular one can test a proposed endpoint
equality by testing a cut in $J_j$. Represent its value
difference as a linear functional on the original circulation
space via the isomorphism. Its representing edge set has zero
pairing with every remaining circulation exactly when it is
a cut of $J_j$.

## Independent reference choices with the same two trees

The [independent forest construction](independent-forests-for-the-six-crossing-equations.md)
lets us discard the matched-witness restriction entirely when
counting **before insertion**. Keep any specified $AC,BD$ trees.
At *each* label, tree or free, choose a local arc of either kind,
in any chamber on it, and choose **either** its head or its tail.
Identify that one endpoint with the corresponding reference endpoint.
Identify $r=s$ on tree $BD$ and $u=v$ on tree $AC$, and make
the triple identifications of types $(1,2,5)$ and $(9,10,11)$.
These are legal initial joins. In particular the choice for
one free label places no restriction on that for another.

To see this, take the first bank to be $(Y^{-1},Z)$ and the
second $(C,A)$ with $A=K^{-1}Z$. The orbits read directly from
the signed cyclic lists are as follows. Each entry in a row
is one orbit per class indicated there.

|First bank|Class|Second bank|Class|
|---|---|---|---|
|$0,3$|$BD$|$6,7$|$AC$|
|$2,5$|$CD$|$1,2$|$CD$|
|$10,11$|$AB$|$9,10$|$AB$|
|$1,4,6$|$C$|$0,5,8$|$D$|
|$7,8,9$|$A$|$3,4,11$|$B$|

Indeed adjacent pairs after a positive crossing give the
first-bank links and those after a negative crossing the
second-bank links. For a three-type entry the three classes
are linked at each chamber. Successive chambers preserving
the indicated single class share at least one of the three
classes. This proves the orbit table, including connectivity.

On the **first** orbit set select the following second-bank
links. The $6,7$ links on the $AC$ tree join $A$ and $C$,
the $1,2$ and $9,10$ links attach the $CD,AB$ leaves, and the
chosen $BD$ endpoint links attach the remaining $BD$ leaves.
On the **second** orbit set use the first-bank links $0,3$ on
the $BD$ tree, $2,5$ and $10,11$ on $CD,AB$, and the chosen
$AC$ endpoint links. Both projections are trees.
For the $BD$ endpoint links use $0,8$ or $3,11$ on the
$a,b$ arc and $0,5$ or $3,4$ on the $d,e$ arc. For $AC$ use
$7,8$ or $6,1$ on $a,d$ and $7,9$ or $6,4$ on $b,e$.
These are adjacent in the lists. A factor arrow used in a
projection can only connect one pair of its vertices. Hence no physical
arrow is needed twice in one selection.

To apply (2) here one may ignore the fifth list. In round one
the four squares attach all unused reference ends by the chosen
arcs. At a free label cut the chosen port and all ports having
the same **original** value at the chosen end. The first-round
identifications are precisely the tree links and equality at
the other ends of these ports. Indeed before this round the
unchosen reference end is private, the cross-class values are
still distinct, and no local arc is a loop. The rest of the
proof of (2) goes through without shortcuts. This supplies a
two-round upper bound $\exp(O(n))(1+\beta(J_2))!$ for the
simultaneous renaming count, minimizing the cycle rank over
both trees and all independent choices for each input. It
does not assert that this minimum is sublinear.

## The two free factors behind the squares

The orientations in (1) also give a group test. Use initial
signs $-,+,-,+,-$ in order on the five lists, alternating
thereafter. These are the signs of the actual comparisons
after the indicated rotations and reversals, including the
inversion of a reversed word. For a group value $h$ on the
cross labels, the four equations on local arcs are
$$
 h_{\rm head}=p^{-1}h_{\rm tail}\quad(BD),\qquad
 h_{\rm head}=h_{\rm tail}q\quad(AC),\qquad
 p^{-1}=h_s h_r^{-1},\quad q=h_u^{-1}h_v .
$$
Here $p,q$ vary with their respective labels and are the
identity on tree labels. For example $r^{-1}a b^{-1}s=1$
gives $b=s r^{-1}a$, writing the entries for their values.
The fifth word $e^{-1}s r^{-1}a u^{-1}v$ follows from the two
successive moves. These are precisely the conditions on the
six-crossing values, with private values supplied by their
witness heads. Indeed the first-round identifications hold in
every solution by adjacent cancellations, and conversely all
the lists occur with the displayed signs.

Give each free $BD$ an independent generator in $F_1$ and
each free $AC$ one in $F_2$. Label all their local arcs by
these generators, using inverses backwards and identities
on the trees. Let $D$ be the image of closed walks from a
fixed cross vertex in $F_1\times F_2$ on the full connected
cross graph. Both projections are surjective. For example
a walk in the graph on $B,D$ using $BD$ edges can be lifted
by choosing any local arc for each step, joining successive
lifts using only $AC$ arcs. Within a fixed $B$ class the
$AB,BC$ vertices are connected by those arcs. They come
in linked pairs at each chamber and successive chambers
under the other three colours share at least one of the
pair. The same argument applies at $D$, and in the other
projection. In particular based walks using one free edge
and tree paths suffice to hit each generator.

The following is a direct application of Goursat’s lemma.
All the six-crossing values are forced equal in every group
if and only if $D=F_1\times F_2$. Normalize the base value
to the identity by common left multiplication, conjugating
the first factors accordingly. Every closed walk must then
have equal images of its two coordinates under the assigned
group homomorphisms. For the full product this kills every
generator. Conversely a proper subdirect product gives a
nontrivial common quotient. Explicitly divide $F_1$ by
$\{p:(p,1)\in D\}$ and $F_2$ by $\{q:(1,q)\in D\}$.
Surjectivity makes these subgroups normal and $D$ induces
an isomorphism of the two quotients. In the resulting group
put $h_x=\bar p^{-1}\bar q$ using the label $(p,q)$ of a
path from the base to $x$. Two paths agree by the closed
walk condition. Some generator has nontrivial image, so
the values are nonconstant. In particular a trivial native
return group forces full product image.

This yields a sufficient closure test when arbitrary directed
folds are permitted. Suppress identity edges and fold arcs
of each label with a common initial or terminal vertex to
stability. Loop propagation is optional. If every length-two
path of different factors in the resulting graph can be
replaced by the same signed steps in reverse order with the
same endpoints, full product image forces a single vertex.
For a path from the base to any vertex prepend a closed walk
with inverse label, available already in the original graph.
Commute steps until the two factors are separated. Each
factor word now reduces freely to the empty word. Opposite
successive steps of one label must backtrack by determinism
in both directions. Thus a nontrivial stable graph on a
passing input must have a missing commutation of two steps.
This argument does not require the reference-only folds to
perform all the directed folds.

## Folding arbitrary occurrences in a second round

There is a stronger second round with a direct counting proof.
Assume the **old** cycles of types $0,3,6,7$ have lengths bounded
by a constant $D$. No bound on the new cycles or the sizes of
first-round components is required. For fixed coefficients the
number of roots with at most $q$ components after the following
round is
$$
                         \exp(O_D(n))\,q!.
$$

Start with the same first partition. For each $BD$ or $AC$ label
compare **any two local arcs** on that label by the square rules.
Take all consequences simultaneously, together with the ordinary
second round. We count the resulting components. In particular
the elementary directed folds of arcs sharing a start or sharing
an end, as in folding a labelled graph, are now available on the
whole list of occurrences.

Here are the extra data needed to justify the price. In both banks
record the old cycles in the final local names. After adjoining
the new singleton cycles the formula for $W'$ acts by three
transpositions per insertion, on the left or on the right. Every
transposition merges cycles, by the cycle count above. Hence in
each final cycle the old cycles form a noncrossing partition and
inherit their cyclic orders. The transposition chords are also
noncrossing. Indeed a merge concatenates the two lists after
cutting each at one end of the transposition. Relative to the
merged order the two lists are intervals, and the new chord
runs between their initial entries or their last entries.
It crosses no previous chord. Every later merge preserves this
order. Mark the old singleton insertions and keep each of the
bounded number of transposition matchings separately. These data
cost linear space.

Use these old rotations and partial matchings as extra steps on
both sides. They correspond under the true registration. The
[short-walk bound](transporting-internal-arrows-after-the-first-six-crossing-joins.md#short-walks-in-one-bank)
still holds for the first-round alphabet with these extra steps.
Indeed on each product cycle every extra permutation is a
noncrossing partition with its cyclic order, or a subset of the
arrows of such a permutation. On taking a bounded neighbourhood
of $m$ sites and skipping outside names, that description still
costs $O_D(m)$ bits, by including the retention flags. The
bounded degree and the original two-permutation estimate are
unchanged. By the
[local naming argument](transporting-internal-arrows-after-the-first-six-crossing-joins.md#naming-the-two-copies-together)
we may therefore make **every bounded word** of this alphabet
whose endpoints are in the same first block available on the
opposite side. The radius is fixed in terms of $D$. This last
assertion uses the first-block graph and its common local names,
so it does not require any matching of distinct blocks.

Consider the first four lists of (1), with the repeated adjacent
pair removed using the initial, single-cycle transports. Choose
the six-crossing readings shown here. Signs refer to the first
crossing of the reordered list, with the original row at $i$
starting in the coefficient bank and having negative sign.

|Arc|Black role, direction|White role, direction|First sign|
|---|---|---|---|
|$d\to e$|0 forward|10 reverse|$-$|
|$a\to d$|1 reverse|27 forward|$+$|
|$a\to b$|12 reverse|22 forward|$-$|
|$b\to e$|13 forward|28 reverse|$+$|

For a given controlling label these readings have the same
direction of crossing at the reference start, including across
different lists. The surviving four crossings are ordered
$$
                       R,\ X,\ Y_*,\ S
$$
where $R\to S$ is the reference and $X\to Y_*$ the local arc.
These are **positions**, with names given by the four entries.
For two such rows the two $R$ positions are linked by a bounded
word in either bank, as are the two $S$ positions. Before
insertion they belong respectively to the same old cycles of
the indicated types, by their common $BD$ or $AC$ label. An
old crossing position moves by a bounded word of the marked
transpositions on taking its new representative. In detail,
for an old $j$ read at $s_0s_1j$, the first, third and sixth
positions differ from $j,Kj,Zj$ by $s_0s_1,1,s_1$ respectively.
For the other three, applying $C'=tC$ adds $t$ and possibly
$C s_0 C^{-1}$ or $C s_1 C^{-1}$. These are marked matchings
since $C s_0 C^{-1}=Y^{-1}tY$. Thus at most $D$ old rotations
plus boundedly many marked steps suffice.

Call the bank of the $R$ to $X$ and $Y_*$ to $S$ segments
the first one for this comparison. It has a bounded path from
$X$ to $X'$ of the two rows via $R,R'$, and from $Y_*$ to $Y_*'$
via $S,S'$. The other bank has bounded paths from $X$ to $Y_*$
and $X'$ to $Y_*'$. If $X,X'$ belong to the same first block,
transport the first path between them to the other bank.
Concatenating gives a bounded path there between $Y_*,Y_*'$,
with its corresponding ends linked in the first bank too.
This supplies the desired join. The other endpoint rule reverses
the argument. If $X,Y_*$ are in the same block, transport
their path to the first bank to obtain a path from $X'$ to
$Y_*'$ there. This is the loop rule.

Finally choose a spanning forest of the proposed joins of first
blocks. Each forest edge is witnessed by two corresponding paths,
one in each bank, using bounded words of the available alphabet.
Mark these words at their starting positions and the reverse
readings at their endpoints, with corresponding local ports as in
the preceding local naming argument. The number of possible words
at any site is bounded, and duplicate edges between any two blocks
are unnecessary. One matched site per component now propagates all
matches by traversal. Mark those sites and match them at a cost
of at most $q!$ possibilities, proving the bound.

[Checks of the lists, insertions, components and directed folds](verify_five_cyclic_lists.py)
