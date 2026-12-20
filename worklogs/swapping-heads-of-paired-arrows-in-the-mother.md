# Swapping the heads of paired arrows in the mother

The [one-registration test](one-registration-between-two-planes-in-the-mother.md)
has a converse. In fact one perfect matching on the arrows of a fixed
directed map suffices for the unrestricted problem.

Take a connected directed multigraph $G$ with $m+1$ vertices, $2m$ arrows
and a cyclic order of the ends at each vertex. Loops are allowed.
Use right actions. Write $\sigma$ for the permutation of the $4m$ ends
by the vertex orders and $\alpha$ for the involution pairing the ends
of each arrow. Require $c(\sigma\alpha)=m+1$. This is the plane map
equality. Take $m\ge1$.

Choose a perfect matching on the arrows. For each pair
$e=(a,b),f=(c,d)$ in tail, head order, swap the two head ends.
The new edges have ends $(a,d),(c,b)$ in the same vertex slots.
Write $\alpha'$ for this second involution on ends. Require
$$
    \langle\sigma,\alpha'\rangle\ \text{transitive},
                   \qquad c(\sigma\alpha')=m+1 .                     \tag{1}
$$
Give each vertex a letter, pin one to $1$, and denote by $v_a$ the
letter at the vertex of end $a$. Require the group with one relation
per matched pair
$$
                       v_b v_a^{-1} v_d v_c^{-1}=1                  \tag{2}
$$
to be trivial. This uses $m$ unknowns, with no ordering choices on
the matching. Reversing both arrows of any pair changes neither
test. Exchanging the original and switched maps inverts all vertex
letters in (2) up to cycling and inverting relations.

Let $L_m$ be the maximum count of passing matchings on a **fixed,
named** $G$. For absolute constants $C,c_0$,
$$
           L_m\le 8 S_{8m+1},\qquad
           S_N\le C^N\max_{1\le m\le c_0N} L_m .                    \tag{3}
$$
The matching in the second direction can be restricted to go between
two prescribed sets of $m$ arrows. On one side the arrows are the
disjoint edges of directed digons and triangles, each attached to
the rest at just one vertex, with the other vertices private.
Different polygons may share their attachment vertex. This last
restriction concerns $G$ before switching.

## From the matching to the mother

Use the [two plane comparisons](one-registration-between-two-planes-in-the-mother.md)
on $4m$ names. At each vertex retain the old order as a $p$ cycle,
with a name for each tail and a new connector for each head. For
each head use a separate $q$ doublet containing its connector and
the name of its arrow. Pair the arrow names by $t$ as prescribed and
fix every connector. Both comparison graphs are the original and
switched maps with each arrow subdivided once. In particular both are
connected plane graphs. We have
$$
           c(t)=3m=(m+1)+2m-1=c(p)+c(q)-1.
$$
In the vertex presentation $S$ the singleton relations identify each
new doublet letter with its original vertex letter. The other words
give (2) verbatim. Pin a fixed $p$ vertex and mark one fixed name.
The named bound in the two-plane theorem gives the first part of (3).

## How to reverse the reduction

Use the [positive inputs on nine slots per index](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md).
Denote the word rotation by $u$, the letter rotation by $w$. They
are jointly transitive on $m$ names, both with $k$ cycles of lengths
two and three. The positive products of $w$ letters around $u$ cycles
present the trivial group and the commutator has $m+2-2k$ cycles.
Write
$$
             p=u,\qquad q=w u^{-1}w^{-1},\qquad t=w^{-1}.
$$
Then $p,q$ are a connected plane pair. Indeed a function constant
on their cycles stays $u$-constant when transported by $w$ to its
images. Its sums on $w$ cycles have not changed. Invertibility of
the positive incidence matrix gives $w$ invariance, hence constancy.
The plane equality is precisely the commutator count. The other pair
$p,tqt^{-1}$ has one component per $u$ cycle, with opposite orders on
its two copies.

Choose $k-1$ old names $i$ so the edges from the $u$ class of $i$
to that of $iw$ form a spanning tree on the classes. This is possible
by joint transitivity. Add a parallel copy of each chosen edge in the
first plane graph, immediately beside it with opposite local orders,
and fix each copy by $t$. These edges remain at the same endpoints
in the second graph. They join the $k$ components by the prescribed
tree and preserve the plane equality. The enlarged permutations now
have $c(t)=2k-1=c(p)+c(q)-1$.

In the edge presentation $D$ of the two-plane test a new fixed edge
carries its own letter. The two old rows at any one class are inverse
cyclic words, since $w$ preserves the old $t$ letters. At a leaf of
the joining tree just one of these rows has the extra occurrence.
The unmodified row forces the extra letter to be one by the other
row. Remove this letter and continue. The remaining rows are exactly
the original positive presentation and the inverse copies. This
proves triviality without any assumption on a pivot order in that
presentation.

### Replacing each moving cycle by transpositions

Write $P_i,Q_i$ for the tail and head of edge $i$. Its head in the
second graph is $Q_{it}$. For each moving cycle of $t$ add fresh $p$
vertices $A_i$ and $q$ vertices $B_i$ for its sites.

* Add arrows $i'$ from $A_i$ to $B_i$ and fixed arrows from $A_{it}$
  to $B_i$. Match $i$ with $i'$ in the new involution.
* At just one representative $h$ add a fixed bridge from $P_h$ to $B_h$.

The first graph gains one polygon joined by one bridge. In the second,
the old edge from $P_i$ to $Q_{it}$ becomes $P_i,B_i,A_{it},Q_{it}$.
The bridge at $h$ is parallel to the first step of this path. Insert
it beside that step with opposite orders at the ends. These orders
work in the first graph as well since there the bridge joins distinct
components. Both plane tests persist. For a cycle of length $l$ the
vertex count and registration cycle count each increase by $2l$.

In $D$ each new bivalent vertex equates its incident letters up to
inversion. Following the path avoiding the bridge vertex shows the
letters on all $i'$ agree. Each fixed polygon edge has their inverse
as letter. The last row kills the bridge letter. These are reversible
substitutions with the common letter replacing the old $t$-cycle
letter. Hence $D$ remains trivial, and so is $S$.

### Removing fixed arrows

Contract all fixed arrows on both charts. They have identical ends
and form a forest, since in the reduced matrix for $S$ they are
ordinary incidence columns and all columns are independent. Each
contraction joins vertex orders by removing the two ends and
concatenating the remaining lists at those cuts. This preserves the
face count and connectedness and commutes with the remaining head
swaps. In $S$ it identifies two vertex letters. The surviving
equations are (2).

There are $m$ transpositions, giving $2m$ arrows and $m+1$ vertices.
After the contractions $i'$ runs from the vertex of $B_{it^{-1}}$
to that of $B_i$. Only the representative vertex of each polygon
is attached to the old graph.

To invert, restore the contracted trees at the vertices. A rooted
ordered tree with surviving ends distributed in order in its corners
specifies each restoration. Over all vertices there are $O(m)$
restored edges and ends. Tree contours, separators for lists of ends
and one choice of origin in each nonempty cyclic list cost $O(m)$
bits in total. Mark the vertex colours and roles of the arrows.
The pairing gives $i'$ from $i$. Following the fixed connector at
$B_i$ to $A_{it}$ gives $(it)'$ and hence $it$. Removing the parallel
copies and polygon arrows recovers $u=p,w=t^{-1}$ on the old names.
All data are read up to simultaneous renaming. The underlying maps
$G$ also have exponential inventory by a spanning tree contour,
noncrossing cotree ends and orientation bits. The universal positive
reduction with $m=O(N)$ proves (3).

## Two independent spanning trees give a test with one cyclic order

Expand the determinant of the abelian matrix in (2), choosing one
of the two oriented incidence columns in each sum. Some selection
is a spanning tree. The switched graph admits such a selection
independently since the column sums are the same. In each pair
reverse both directions if necessary so the selected old and new
tree arrows share their tail. This costs one bit per pair supplied
on the selected old arrows.

Write $R$ for the transpositions of the old tree, $R'$ for those
of the new tree. In the pair notation these are $(a\,b)$ and
$(a\,d)$. Write $C=\sigma R$. It is a full cycle since each tree
transposition joins two current cycles. The new tree contour is
$$
                       C'=C\prod (a\,b\,d).
$$
Indeed $R R'$ has these cycles. Thus for fixed $G$, after marking
a tree and the reversals, it suffices to count bijections of the tree
arrows to the cotree arrows with
$$
           C'\ \text{full},\qquad
           \{(c,b)\}\ \text{noncrossing in } C',                    \tag{4}
$$
and (2). The old pairs $(c,d)$ are already noncrossing in $C$.
Conversely fullness ensures the $m$ new tree transpositions merge all
$m+1$ cycles, giving connectivity. The other $m$ transpositions then
give the required $m+1$ faces exactly when they are noncrossing.
This proves (4) with no tree condition left to check separately.

[Permutation, tree, group and inverse checks](verify_paired_head_switches.py)
