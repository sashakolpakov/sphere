# Ternary sphere diagrams with linearly many word-stopping sets

There are complete Heegaard diagrams of S^3 with connected planar cut
maps on both sides, at most three crossings on every red and blue curve,
and r disjoint sets of red names which each require a seed for any
registration rule using only erasure of registered names, free
cancellation inside one original return, and single-target forcing
inside that return. The examples have

    genus = 5r - 2,       crossings = 13r - 6.

The stronger persistent odd-run mechanism also cannot enter an unseeded
set: every return which meets it contains at least two distinct names
from that set, and no name occurs twice in any return. This is a
geometric limitation of that word rule even on ternary meridian
diagrams. It is not an entropy lower bound; these examples have a linear
description.

**Scope.** These are complete Heegaard meridian diagrams, including the
bounded-degree class used in [two-side registration](two-side-registration-for-short-meridians.md).
They are not asserted to be the native alternating 01/23 words of a
four-coloured crystallization. That native presentation has an omitted
base row, alternating signs and even return lengths. No transfer
preserving the stopping sets through that conversion is supplied here.
In particular this does not replace the native compulsory-row theorem
with a new native lower bound.

## An actual seven-crossing sphere module

Take a sphere with six red spots x+,x-,y+,y-,z+,z-. Draw these seven
oriented turn arcs:

    1: x+ -> y-        2: y+ -> x-
    3: y+ -> z-        4: z+ -> y-
    5: x+ -> y-        6: y+ -> z-        7: z+ -> x-.

Use the following positive cyclic rotations of arc ends:

    x+: (1,5)          x-: (2,7)
    y+: (2,3,6)        y-: (1,5,4)
    z+: (4,7)          z-: (3,6).

This is a connected plane map. Its simple support is the path
x+--y---z+--x---y+--z-, with the first and last edges doubled.
The displayed rotation has three faces (one of length ten and two
digons), hence Euler characteristic 6-7+3=2.

Glue each like-named pair of spots by the orientation-reversing circular
map whose crossing pairs are

    x: (2,1), (7,5)
    y: (1,2), (4,3), (5,6)
    z: (3,4), (6,7).

The first entry is incoming at the minus spot and the second outgoing
at the plus spot. These are indeed reversing circular maps, including
the degree-three y pair. The arcs become three disjoint simple blue
curves, with positive words

    C1 = xy,           C2 = yz,           C3 = xyz.

The genus is three. Their signed red intersection columns are
(1,1,0), (0,1,1), (1,1,1), with determinant one. Consequently the three
blue homology classes are independent. Cutting along them is connected:
a disconnected cut would give a nonzero relation by taking an oriented
component boundary. Euler characteristic then makes the cut planar, so
the blue curves are a complete meridian system for a second handlebody.

The resulting closed orientable three-manifold has presentation

    <x,y,z | xy, yz, xyz>.

It is trivial: xy=1 and xyz=1 imply z=1; then yz=1 gives y=1 and
xy=1 gives x=1. The three-dimensional Poincare theorem therefore makes
this actual manifold S^3. This uses the explicitly embedded diagram,
not an assertion that an arbitrary trivial presentation is geometric.

Already the module has red degrees (2,3,2), blue degrees (2,2,3), and
no repeated name in a return. Without a seed its individual words have
neither a free cancellation nor a pure-power exposure. The group
triviality uses relations together.

## Connecting many modules without opening their stopping sets

Write p_i=x_i y_i, q_i=y_i z_i, t_i=x_i y_i z_i. Use the words

    p_i p_(i+1)  (i<r),        p_r,        all q_i, all t_i.

Denote the first return by P_i, including P_r=p_r, and the other
returns by Q_i=q_i and T_i=t_i. Here is a direct all-size rotation
certificate. A return name at a plus spot means its outgoing turn; at
a minus spot it means its incoming turn. Set

    L_i = (Q_i,T_i,P_i,P_(i-1))       for i>1,
    L_1 = (Q_1,T_1,P_1).

Use these circular lists:

    y_i-: L_i                 y_i+: reverse(L_i)
    x_i+: reverse(L_i without Q_i)
    x_i-: L_i without Q_i
    z_i-: (Q_i,T_i)            z_i+: (T_i,Q_i).

Pair like-named return occurrences across every red spot pair. The
lists make every mating orientation-reversing. Turn arcs are supplied
by the actual consecutive letters of the specified words. This gives
an embedded genus-3r meridian drawing with 9r-2 crossings once its
planarity is checked below. For r=1 this chooses the mirror orientation
of the earlier base table.

For completeness, the new red cut map is connected, not merely a
disjoint collection of planar modules. Deleting closing turn 2 in
module i<r separates its support into

    A_i = {x_i+, y_i-, z_i+, x_i-},
    B_i = {y_i+, z_i-}.

The four-letter returns add cross turns B_i--A_(i+1) and B_(i+1)--A_i. The last
module retains A_r--B_r. On these 2r pieces the resulting support is
one zigzag path: start at B_1, move through A_2,B_3,A_4,..., cross the
last-module edge and return through the other parity to A_1. Internal
parallel arcs do not affect this connectivity. The simple support on
all 6r spots is consequently a tree. The only parallel bundles run
from x_i+ to y_i- and from y_i+ to z_i-. The displayed rotations put
each bundle consecutively at both ends and reverse its order between
them. They therefore give a plane embedding of the tree with these
bundles thickened. There are 3r-1 digon faces and one outer face, so
6r-(9r-2)+3r=2 also checks the genus.

The presentation is trivial: p_r=1 and p_i p_(i+1)=1 inductively force
every p_i=1; q_i=t_i=1 then kill x_i,y_i,z_i as in the single module.
Its abelianized square matrix is thus unimodular. As before, the blue
curves are independent, complete meridians; the closed manifold is S^3.
The connected plane cut map has disk faces, so the full diagram is
cellular. Cutting on the blue side gives a connected plane map as
well, since its faces are those same disk regions. This parameter
construction does not rely on an unrecorded placement of slide bands.

## Normalize to three crossings on both sides

Split each four-crossing blue curve p_i p_(i+1) by the geometric disk
stabilization, with the cut between its two two-letter blocks. With a
new red name u_i the two daughter words can be oriented as

    x_i y_i u_i^-1,           u_i x_(i+1) y_(i+1).

This adds one genus and two crossings per i<r. It only subdivides the
two cross turns by the two new u_i spots, so the red cut map stays
connected. Every blue curve now has degree at most three.

The only remaining red degrees greater than three are the y_i with
i>=2, each of degree four. Split each such red disk into two disks
along a two-versus-two consecutive partition of its actual four
crossings. The new blue co-core has word y_i,0 y_i,1^-1. Each old y_i
occurrence becomes its assigned alias. Both new red degrees are three.
The new two-letter return joins the daughter spots in each sign, so
these vertex splits also preserve connectedness of the cut map.
These are the actual [bounded-degree geometric stabilizations](bounded-degree-meridian-normalization.md),
not just matrix row or column operations.

There are r-1 moves in each phase. Hence the final genus and crossing
count are 5r-2 and 13r-6. Every curve has two or three crossings. The
local moves preserve cellularity and S^3.

## The exact stopping argument

For each i let U_i contain x_i,z_i and every alias of y_i. The r sets
U_i are disjoint. Inspecting the preceding words shows:

* Every return contains each individual red name at most once.
* Every return meets U_i in either zero names or at least two distinct
  names. The new equality return meets it in the two different aliases.
* These assertions hold for EVERY legal consecutive split of y_i.

Suppose no initial seed lies in U_i and consider a proposed first
registration of one of its names. Every other name in U_i is still
unknown, even if all names outside U_i have already been registered.
Deleting known names from any single return therefore leaves either
no U_i letter or at least two distinct U_i letters. None can cancel:
each name occurs only once in that return. A same-target forcing run
would need two occurrences of one unknown target, which are absent;
a pure-power word cannot result either. Permanent within-return
cancellations or stored parentheses cannot change these facts.
Thus no first registration inside U_i is possible. At least r seeds
are required, regardless of how much progress occurs outside a given
module and despite the connected chain returns.

Conversely r seeds suffice: register every x_i. The final p_r gives one
y_r alias; its equality return gives the other. The incoming u_(r-1)
return now registers u_(r-1), and its other return gives y_(r-1).
Continue backwards, using each equality return when present. Finally
q_i gives each z_i. Thus the minimum is exactly r for this word rule.

The example only blocks a universally sublinear seed COUNT inferred
from trivial group and short meridians. The linear chain and its fixed
module words supply an inexpensive seed dictionary. Combining different
returns, following geometric bands, or using that dictionary can bypass
the obstruction. An exponential bound on arbitrary registrations still
needs such an additional mechanism; neither its existence nor its
failure follows from this family.

The [small verifier](verify_ternary_word_stopping_modules.py) checks the
base rotation's three faces, all reversing mate orders and the three
blue circuits, plus the all-size chain rotation's face and digon counts.
It also checks the stated symbolic counts, degree bounds,
stopping-core predicates and an r-seed completion for r=1,...,8. Its
chosen alias partition is a symbolic representative; the proof above
covers every legal geometric consecutive partition. The script does
not perform a native crystallization conversion. The geometric local
normalizations are the previously audited disk stabilizations.
