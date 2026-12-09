# One-slot insertion is an exact boundary compression

Use right-to-left composition and the fourth-matching table
(1,A,B,D) on a set Omega. Assume its anchor (1,A,B) is connected
and planar. Put

    delta=B^(-1) A,   u=A^(-1) D,   v=B^(-1) D=delta u.

For old slots a,b,d, insert a new slot z immediately after a in A,
after b in B, and after d in D. The identity matching fixes z.
All old permutations in formulas below first fix z. Thus

    A'=A(a z),  B'=B(b z),  D'=D(d z),
    u'=(a z)u(d z),  v'=(b z)v(d z),
    delta'=(b z)delta(a z).                                (1)

Suppose

    a,d lie in one u-cycle;
    b,d lie in one v-cycle;
    a,b lie in one delta-cycle.                            (2)

Then every old planar residue containing the identity matching
remains planar, the new anchor stays connected, and the new group
is exactly the old group modulo one explicitly known relation.

## Exact cycle surgery and the planar converse

If a,d lie in one u-cycle, u' splits that cycle into

    (a,u(a),...,d),   (z,u(d),...,u^(-1)(a)).                (3)

The first interval is inclusive. For a=d it is the singleton a;
for u(d)=a the second cycle is the singleton z. Other u-cycles
are unchanged. Hence c(u')=c(u)+1. The same applies to v and
delta under (2), while c(A'),c(B'),c(D') equal their old counts.

For example the Euler count of the (1,A,D) residue is

    c(A)+c(D)+c(u)-|Omega|.

Under the first condition in (2) it stays constant and no old
component joins another: a,d already belong to one old
<A,D>-orbit. This proves planarity preservation for that residue.

There is an exact extra case in the general converse. Starting
from a planar (1,A,D) residue, insertion preserves planarity iff
either a,d share a u-cycle, or they belong to different old
<A,D>-orbits. In the latter case two u-cycles merge, its Euler
count decreases by two, and two old components join; genus stays
zero. If a,d lie in different u-cycles of one old component,
the component stays connected and gains one handle. The same
criterion holds for the other two residues. Since the fixed anchor
(1,A,B) is connected, its planar insertion condition is precisely
that a,b share a delta-cycle; it has no component-joining option.

The group calculation below uses the same-cycle hypotheses,
not those additional component-joining alternatives.

## The nonabelian relation, including its endpoints

The old group has generators y_i and positive cycle relations for
D,u,v, as in the [full return presentation](small-cycle-cosets-of-spherical-fourth-matchings.md).
Use generators x_i,x_z for the new table, and make the invertible
change of free generators

    y_i=x_i (i!=d),       y_d=x_d x_z.                     (4)

The D'-cycle words become exactly the old D-cycle words in y.
Let U be the inclusive u-interval from a to d, read in the old
y-generators, and let V be the inclusive v-interval from b to d.

Write U=P y_d and let Q be its complementary u-interval, so that
the old u-relation is P y_d Q=1. The two new relations in (3) are

    P x_d=1,       x_z Q=1.

Using (4), these are equivalent to the old u-relation together
with x_z=P y_d=U. Similarly the two new v-relations are equivalent
to the old v-relation together with x_z=V. Unchanged cycles retain
all their old relations. Eliminating x_z therefore gives exactly

    G_new = G_old / << U V^(-1) >>.                        (5)

No abelianization, normal-generation heuristic, or sphere
recognizer enters this calculation. The old y_d corresponds to
the product of the two new edge letters, not just to new x_d.

## The proposed one-generator kill is correct

Take a=d and b=v(d). The u-interval is y_d. The v-interval from
v(d) to d is a full old v-cycle, so V=1 in G_old. Thus

    G_new = G_old / << y_d >>.                            (6)

The first two conditions in (2) hold automatically. If p(i)
denotes the delta-cycle containing i, the anchor condition is
exactly p(d)=p(v(d)). Since v=delta u, this also equals
p(d)=p(u(d)).

## Actual topology on the fourth link

The old three-colour (A,B,D) residue is dual to an oriented
triangulated surface, the fourth vertex-link surface. Select its
three physical edges dual to the matching edges A_a,B_b,D_d.
The three conditions (2) say exactly that these three edges meet
at the appropriate three actual link vertices: u-,v-,delta-cycles
are those vertices. Their three vertex colours differ, so they
form an embedded triangular simple closed curve, including when
some slot names a,b,d coincide. Physical edges of different
matching colours remain distinct.

Inserting the new black and white z-vertices cuts the three old
matching edges and attaches their black ends to one new vertex
and their white ends to the other. On the link triangulation
this cuts along the selected triangle and caps its two banks by
the two new triangles. Orient the triangle in cyclic vertex-colour
order: along all three edges the black triangles lie on the same
bank, and the white triangles on the other. Thus the matching
reconnections cap the actual banks consistently, with no twist
choice. The fourth-link Euler characteristic
increases by two, agreeing with the three cycle increases and
one new slot in (1). If the triangle is nonseparating, genus
decreases by one. If separating, that surface component splits
into two and their total genus is unchanged.

After the spherical boundary links are capped, the corresponding
operation on the truncated three-manifold is a boundary
two-handle attachment, with any new spherical boundary retained
or capped as appropriate. Equation (5) is its exact effect on
fundamental group. The insertion costs precisely two additional
tetrahedra in the coloured face table.

## A substantive limitation: planar fourth links give no new relation

Suppose the OLD fourth residue is also planar. The two-family
group of u and v has the potential presentation

    y_i=Y_(p(i))^(-1) Y_(p(u(i))),

with one free root normalization per pair-map component; see
[the planar pair calculation](first-return-free-group-and-hamiltonian-anchor-count.md).
Since p(u(i))=p(v(i)), interval products telescope:

    U=Y_(p(a))^(-1) Y_(p(u(d))),
    V=Y_(p(b))^(-1) Y_(p(v(d))).

Condition (2) makes these two words equal already in the
two-family group, before D-relations are imposed. Hence (5)
preserves the old full group. In particular an allowed kill in
(6) kills a generator already trivial in that pair group.

Thus these insertions can perform genuine group compression
while the fourth link has positive genus. They cannot simplify
the fundamental group of an already nonspherical closed
three-manifold with all four residue families planar.

## Small exact model showing both useful and ineffective compression

On {1,2,3}, take

    A=(1 3),   B=(2 3),   D=(1 2).

Then u=delta=(1 2 3), v=(1 3 2). Each of the three residues
containing 1 is a connected sphere. The fourth residue is a
connected torus: its Euler count is 1+1+1-3=0. The full group is

    <y1,y2,y3 | y1 y2, y3, y1 y2 y3, y1 y3 y2> = Z,

with y2=y1^(-1) and y3=1. There is one delta-cycle, so every d
passes the corner condition for (6).

For d=1, insertion after a=1,b=3,d=1 gives

    A'=(1 4 3),  B'=(2 3 4),  D'=(1 4 2),

with unlisted slots fixed. It kills y1, so its full group is
trivial and the return-presentation sphere criterion proves S^3.

For d=3, insertion after a=3,b=2,d=3 instead gives

    A'=(1 3 4),  B'=(2 4 3),  D'=(1 2)(3 4).

It kills only the already trivial y3, leaving group Z. Direct
cycle/orbit calculation gives one spherical fourth-link component
in both cases (Euler characteristic two). Thus even completing
all link compressions to spheres does not by itself guarantee
the sphere: the chosen triangular compression curves must also
normally generate the old full group.

For efficient sphere lifts, the remaining precise target is a
large recoverable source of three-planar-link tables admitting
a linear number of these triangular compressions whose interval
relations normally generate the old group. Arbitrary boundary
curves are not three-edge triangles; making them such still
requires an actual cost bound. The insertion inverse itself has
the simple bound below.

## The insertion inverse needs only one subset mark

For any sequence of these insertions, each of A,B,D separately
deletes back to its old permutation by first return. Mark just
the old identity slots in the final table. First returns to that
subset recover the entire original triple, without chronology,
predecessor addresses or a list of compression curves.

Consequently a source of F_q unlabelled coloured tables lifted
using at most Cq new slots yields at least F_q/exp(O(q)) uncoloured
sphere outputs, after a pigeonhole over their O(q) possible sizes.
The subset has only exp(O(q)) choices; forgetting four tetrahedron
colours and bipartition has bounded ambiguity. For superlinear
insertion budgets r the same marking cost is exp(O(q+r)), so an
exp(Omega(q log q)) source still gives superexponential outputs
when r=o(q log q).

This resolves the source decoder for insertion-based lifts. The
remaining obligation is a rich source together with sufficiently
cheap successful compression chains. It does not provide such
chains for arbitrary input triples.

Routing independently checked the embedded triangular curve,
the black/white bank assignment and the surface-framed two-handle
interpretation. The two new tetrahedra meet on the identity-colour
face, so there is no additional local twisting parameter.
