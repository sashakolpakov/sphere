# Suppressing two-occurrence generators in the flag mother

Consider the signed return words of $\Gamma=A_4*_{C_3}S_3$.
Use a rotation on poles with fixed links between ports. Ports of
paired poles correspond by a cyclic shift, with a choice of order
preservation or reversal. Call this unknown involution the
registration. Alternating fixed links and registration steps gives
the relator circuits. A registration step reads the generator of
that pair, inverted in the other direction. Each port occurs once.
The rotation of fixed links is plane, possibly component by component.
This covers both the [preserving test](deleting-pins-in-the-cubic-mother.md)
and the [reversing records](catalan-pairings-for-freely-trivial-port-excursions.md).

Let $n$ count occurrences. Select any relator circuits, calling
their positions active. Split the generators into $A$ and $Z$.
Every $Z$ generator occurs **twice among the active rows**.
Require the active mod-two incidence columns on $Z$ to be
independent. This is automatic for any such subset of generators
if the active words normally generate the free group.

**Bound.** Merge the rows along all $Z$ generators by ordinary
single-occurrence substitutions in distinct rows. Freely reduce
the resulting cyclic words on $A$. Suppose that except for $b$
generators, the $A$ generators admit distinct reduced pivot rows
with one occurrence of their pivot and otherwise only exceptions
or earlier generators in some order. Then at most
$$
                       C^n (2n)^b
$$
unlabelled registered records satisfy these requirements.
The bound allows arbitrary occurrences of all letters in the other
circuits. There is no cost per tree for naming its rows or its root.

More generally, **before** free reduction, suppressing the $Z$
poles gives a plane rotation on the other active ports. At fixed
unregistered input, the active mask, the type of each pole and
the full registrations of the $A$ poles leave at most $C^n$
choices for the missing registrations. This last assertion needs
no pivot hypothesis.

## Merging without knowing the pairing

Join the two rows using each $Z$ letter by an edge. A loop would
give a zero column. A cycle, including a parallel pair, would give
a column dependence. Thus we have a forest. Choose row directions
along each tree so each of its letters occurs once with each sign.
Inverting a row is allowed and the choices propagate from a root.

A port is active if its step occurs in a selected row. Discard
all other links, keeping the cyclic orders. At each $Z$ pole
connect its own two active ports locally, forgetting the
registration to the opposite pole. This suppresses a vertex of
degree two in the rotation, preserving the plane condition.
In the cyclic words the operation at the two poles of $z$ takes
$zU,z^{-1}V$ to $UV$, up to cyclic start. Indeed the two ends
joined at either pole belong to different rows and one is
incoming, the other outgoing. This is exactly eliminating $z$ by
the first equation and substituting in the second. Tree contraction
keeps the hypotheses true for the other edges. It follows that
these local connections give the merged words simultaneously,
without a single address identifying opposite $Z$ poles.
An empty merged word leaves a circuit without ports which can be
ignored.

## Inverting the suppression

Suppose all $A$ registrations have been given. Start from a $Z$
port, take its fixed link, cross registered $A$ poles and continue
to the next $Z$ port. Together with the local connections at $Z$
poles these traces give disjoint circuits visiting each $Z$ pole
once. Formally, throw out active rows with no $Z$ and delete all
$A$ symbols in the other **original** rows. The traces are the
links between successive surviving occurrences. The local
connections join those rows at the tree edges.

Each tree with an edge gives one circuit. On this circuit the two
poles of each generator are paired noncrossingly. To see both
facts, take a leaf row. It now contains just one occurrence,
so its one link joins the two poles of the leaf edge. These are
consecutive visits on the circuit. Removing them and joining the
loose ends at the other row gives precisely the smaller tree,
with the single-edge tree as the initial case. This also proves
the claims for a tree whose merged word had been empty.

The circuits can be started and directed deterministically from
the known ports. One bracket per visit recovers the missing
pairs. To extend to the full original ports, include one marked
corresponding port at each of the two poles and the order flag.
These marks over all pairs cost $O(n)$ bits. The argument up to
this point works for arbitrary fixed links.

## Recovering the other registrations

Encode the original rotation with $O(n)$ bits. Component by
component, record an ordered spanning tree, place the remaining
ends in its corners and record their noncrossing pairing in tree
contour order. Mark the active ports and both classes of poles.
All poles in the original record are assumed to have positive degree.
For each exceptional pair mark its source and give the address
of its partner in the original record. This costs at most $(2n)^b$
choices beyond the binary marks.

Apply the [free first-return argument](catalan-pairings-for-freely-trivial-port-excursions.md)
to the suppressed rotation. The argument also works with any
order flags. In the Cayley tree of $F(A)$ choose the orientation
of the copy at the root arbitrarily. Reverse all rotations in
a child copy relative to its parent exactly when the traversed
generator preserves order. This is consistent on the tree and
makes every splice reversing. For each pole the first returns
in the freely deleted intervals of the pivot rows therefore
pair ports noncrossingly. In detail, start the intervals at
the identity and split at visits to the identity. Between the
outgoing and returning crossing of a given first edge the paths
are disjoint on its far side, with the arrival pole unused for
further splices. Splicing the visited finite subtree on that
side keeps a plane rotation. The paths between ports of that
one pole cannot interlace. Thus brackets and blanks on each
pole encode all the outer jumps using $O(n)$ bits.

Mark both ports of each surviving pivot occurrence. Starting
at an unresolved mark, follow the suppressed fixed link and
then alternate local jumps or known registrations with fixed
links, stopping at the next pivot mark. Defer a trace that
needs an unknown registration. A completed trace follows
exactly the complementary interval of one reduced pivot row,
so the two marked poles are partners. The earliest still
unresolved generator always gives a completed trace. With the
full port marks mentioned above this determines the entire
$A$ registration. The preceding inversion finishes the count.

## Application to the factor readout

In the [factor assignment lift](reading-arbitrary-factor-assignments-on-one-block-of-the-cubic-mother.md)
each copy $s$ supplies two equations
$$
                 Z_s^{-1} U_s,\qquad Z_s^{-1} V_s H_s.
$$
Suppose that $U_s,V_s$ are equal in the free group on the other
generators. The merged row reduces to the cyclic reduction of
$H_s$. This holds regardless of the lengths or multiplicities
of the two paths. A forest of further two-use letters splitting
these equations is allowed as well.

For the potential basis with the root potential retained, take
$U_s=g_s^{-1}g_{Xs}$ and $H_s=g_{Xs}^{-1}g_{LX s}$. The root
singleton and all but one of the edges around the full cycle $L$
give the required pivots. This proves an exponential bound in
the **new total length** for arbitrary freely equal replacements
of both prefixes that preserve these reduced tails and admit the
rotation. If such records recover $h^d$ choices up to exponential
loss, their length must be $\Omega(d\log h)$.

The same calculation applies before the change to potentials.
Kill all fixed arrows by their singleton rows. The tail at $Xs=b_j$
first crosses the inverse of the arrow $l_j\to b_j$, with the
other swap steps fixed, and ends with a fixed inverse $A$ step.
These rows give the pivots for $l_j\to b_j$. The swap digons
next give the arrows $b_j\to l_j$. The tail at $Xs=l_j$ now
has just one unknown arrow, the $A$ step $b_{j-1}\to b_j$
read backwards. The long $A$ row is surplus. These statements
also hold on deleting the fixed arrows throughout and omitting
their singleton rows and generators.

The proof uses equality of the two paths in the free group
**before** any of these pivots are imposed. Equality only after
other equations have been used is a different condition.

[Checks of branching trees, lifted rotations and the decoder](verify_two_occurrence_forest.py)
