# Arbitrary primitive slopes in a reflected layer

In the [one-layer calculation](free-group-of-one-reflected-dihedral-layer.md)
every alternating cycle has two commuting letters $z,d$ before its
supplementary walks are installed. One can impose
$$
                      z^a=d^b,\qquad \gcd(a,b)=1
$$
independently on each cycle of either calculation. On a cycle with
$k$ pairs the cost in additional walk occurrences is exactly
$$
                  2(k-1)|a|+2|b|+2|a-b| .                        \tag{1}
$$
Thus all choices with bounded $|a|$ and $|b|=O(k)$ have linear total
cost. The single-layer quotient is still free of the same rank.
The choices affect its quotient map, which matters when two completions
are used on opposite sides.

## Inputs with two sides

Use the complete tripartite graph on three sets of size $n$, with
$n$ odd. Let $K,M$ be two Latin triangle systems, each using every
edge once. Name the classes $X,Y,Z$ cyclically. Index the $K$ triangles
by their $XY$ edges. In the $M$ triangle at $XY$ address $t$ let
$Rt,St$ be the $K$ addresses on $XZ,YZ$. Assume $R,S,D=SR^{-1}$
are full cycles on their lines, namely the address sets at individual
$X,Y,Z$ vertices. The local graph is now a single alternating cycle
at each vertex. There are two available sides. Each use of a side
puts all its extra occurrences in one corresponding gap of the edge
orders, preserving opposite orders at the endpoints. One can use the
two sides independently, including different cyclic names for the
classes.

For one side assume an involution $E$ preserving each $Z$ line with
$ERE=S$. This gives $EDE=D^{-1}$. As in the one-layer calculation
use any reflection $X$ on each $R$ line, $Y=EXE$, $F=R^{-1}X$,
$G=S^{-1}Y=EFE$. Here $X,Y$ as permutations denote the main turns
at those classes. The proof there uses only these hypotheses, so a
four-layer construction is unnecessary. The main matchings are
noncrossing. Each reverses the corresponding cyclic order, and a
reflection of an odd full cycle and its product with that cycle
have $(n+1)/2$ cycles each. Thus the new turns split the old face
the required $n$ times.

Each old $K$ turn in that face now lies in a quadrangle or a digon.
For instance at $X$ the two $K$ turns at $t,Xt$ and their main turns
give one quadrangle when $Xt\ne t$. If $Xt=t$ there is a digon.
The same rule applies to $M$ with the main permutation written in
$M$ addresses. These account for the whole face: there are $(n+1)/2$
regions of each type. All subsequent insertions below are made
inside these regions.

## The two paths at each step

For the $K$ calculation use $(P,Q)=(X,Y)$ and write
$\Omega$ for the $XY$ addresses. For $M$ use $(F,G)$ on the same
set, now interpreted as $M$ triangles. In the second calculation
the actual $XZ,YZ$ edges at $i$ have $K$ addresses $Ri,Si$.
At $Z$ the main involution in $M$ addresses is still $E$, since
$S^{-1}ER=E$.

Use the gauge $\gamma=1$ of the one-layer calculation. In either
type write $\xi,\eta,\delta$ for the turn labels at $X,Y,Z$ between
the paired addresses of $P,Q,E$. In particular in the $M$ case
these are $f,g,e$ in that calculation. Indeed one may normalize
the $M$ potentials to agree with the $K$ potentials at $X,Y$ on
their common $XY$ edge. The $Z$ potential then changes from the
one at $Ri$ by left multiplication by $u_i$, or from the one at
$Si$ by $v_i$. The $Z$ turn to $Ei$ is consequently
$u_i\epsilon_{Ri}v_{Ei}^{-1}=e_i$. The identities needed here are
$$
        \eta_{Ei}=\delta_i^{-1}\xi_i,\qquad
        \delta_{Pi}=\xi_i^{-1}\delta_i^{-1}\xi_i,\qquad
        \delta_{Ei}=\delta_i^{-1}.                               \tag{2}
$$

Fix a cyclic component of the $P,E$ graph. Write its steps as
$p_i\xrightarrow{P}q_i\xrightarrow{E}p_{i+1}$ modulo $k$.
Here $k\ge2$: $E$ maps an $R$ line to an $S$ line, intersecting
it in only one point. It cannot exchange two different addresses
on a single $R$ line. Put $x_i=\xi_{p_i}$, $d_i=\delta_{p_i}$,
$d=d_0$ and $z=x_0\cdots x_{k-1}$. Equation (2) gives
$d_{i+1}=x_i^{-1}d_i x_i$ and $zd=dz$.

Denote by $C_i$ the $Z$ quadrangle for the pair $p_i,q_{i-1}$.
This notation distinguishes regions even if their original vertex
is the same. Two paths between $C_i$ and $C_{i+1}$ are available.

* $U_i$ uses the two $XZ$ edges at $p_i,q_i$. Through $X$ it goes
  from $p_i$ to $q_i$, and at the far end through $Z$ to $p_{i+1}$.
  Its product in address coordinates is $x_i d_{i+1}^{-1}$.
* $V_i$ uses the two $YZ$ edges at $q_{i-1},p_{i+1}$. It goes from
  $p_i$ to $q_{i-1}$ through $Z$ and then to $p_{i+1}$ through
  $Y$, since $Q=EPE$. Its product is
  $d_i\eta_{Ep_i}=x_i$.

These products use $p_i$ as the reference at $C_i$, even when
a path enters at the other address. Reference changes cancel
at a concatenation since the two $E$ labels are inverse. At an
internal $X$ or $Y$ the path joins two opposite slots of its own
quadrangle.

## The primitive relation

Keep $U_0,V_0$ from $C_0$ to $C_1$ and the return path
$W=V_1\cdots V_{k-1}$. The two loop products are
$$
                            U_0W=d^{-1}z,\qquad V_0W=z .
$$
At each $C_i$ the four slots in order are
$U_i,V_{i-1},U_{i-1},V_i$ or the simultaneous reverse. This follows
by alternating an old turn and a main turn. The direction is
consistent since all $XZ$ edges have the same order convention at
$Z$. Consequently the three retained slots have the **same** cyclic
order $U_0,W,V_0$ at both ends.

Use signed counts $b,a-b,a$ on $U_0,V_0,W$ respectively. The
[three-path pairing](primitive-walks-after-four-dihedral-deletions.md#opening-the-two-layers)
gives one closed walk. In detail, take parallel copies, reversing
the interval order at internal turns. Each path then reverses its
interval order between the ends, using opposite orders along each
edge as well. At either end the largest bundle has size equal to
the sum of the other two. Pair it in reverse order against those
two consecutive intervals. This is noncrossing, and the same
cyclic order at the ends makes the return on the largest bundle
a rotation by one smaller size up to sign. The sizes are coprime,
so it is transitive. If one is zero the other two have size one.
Orient the resulting walk for the signed counts. Because the two
loop products commute, its product, up to conjugacy, is
$(d^{-1}z)^b z^{a-b}=z^a d^{-b}$. Summing path lengths gives (1).

Different components use different quadrangles at all three classes:
$Q=EPE$ preserves each component. The $K$ and $M$ constructions also
use disjoint regions with separate occurrence intervals on every
edge. Path components require no additional relation, by (2) and
the fixed-point conditions. On cyclic components the presentation
$\langle z,d\mid zd=dz,\ z^a=d^b\rangle$ is infinite cyclic by
coprimality. Thus the graph reduction in the one-layer calculation
still gives the free rank $(n-1)(n-2)/2$.

## Two finite tests on opposite sides

Let $A,B,C$ be the original classes and use symmetric Latin triples.
On the first side take $X,Y,Z=B,C,A$, and on the second take
$X,Y,Z=C,A,B$. In $K$ addresses write $T_J$ for swapping the two
classes other than $J$. Use $E=T_Z$ and the main turn
$X=R^s T_X$ with the indicated phase $s$. The swaps preserve the
two systems, giving both $ERE=S$ and the reversal of $R$ by $T_X$.

The first example has entries in $\mathbb Z/15$. The $K$ triples
satisfy $u+v+w=0$. The $M$ triples satisfy $u+v+w=-h$ where
$h=11$ when the entries reduce to $\{0,1,3\}$ modulo five, and
$h=1$ otherwise. In either case the sum modulo five is $-1$, so
any two entries uniquely determine the third. The second example
uses $\mathbb F_5^2$. Again $K$ has zero sum. For $M$ the sum is
$(-1,-t)$, where $t$ is the number of zeros among the three first
coordinates. First solve for the missing first coordinate and then
for its second coordinate.

For each cycle take either the walk of $z$ or that of $d$, with
inversion immaterial. The [checker](verify_reflected_primitive_slopes.py)
projects their two binary rows modulo the triangles and main walks
and picks independent representatives by augmenting exchanges.
It directly rechecks the rank on the actual resulting walks and
checks the opposite edge orders and every local plane count. The
last two columns give the dimensions left after pinning, computed
with oriented rows over the indicated fields.

| $n$ | Phases | Choices | Total length | Binary rank | mod 3 | mod 5 |
|---:|---:|---:|---:|---:|---:|---:|
| 15 | $-2,5$ | 50 | 3222 | 631 | 14 | 0 |
| 25 | $-1,5$ | 298 | 9492 | 1801 | 0 | 10 |

The binary rank equals the cycle rank $3n^2-3n+1$ in both cases.
The positive dimensions at other primes show that these specific
choices leave nontrivial groups. The full integral and nonabelian
tests remain necessary for a lower construction.

## Translated centres and an exact folded quotient

Here is a different specialization with constant offset. Use labels
in $\mathbb Z/n$ and let $K,M$ have sums $0,-1$ respectively. Use
the same two cyclic choices of $X,Y,Z$ as in the tests above, now
with phase zero on both sides. On the first side the turns use the
original coordinates. On the second side they use coordinates
$(A+\tau,B-\tau,C)$, also preserving both sums. Set $h=\gcd(n,\tau)$.

For **every** choice of primitive slopes the resulting group surjects
onto the free group of rank
$$
                         \left\lfloor\frac{(h-1)(h-2)}6\right\rfloor .
                                                                    \tag{3}
$$
In fact this is exactly the quotient obtained by imposing **both**
$z=1$ and $d=1$ in each component. Imposing both is an algebraic
comparison and need not give a legal simultaneous insertion.
For example the obstruction has rank two for $(n,\tau)=(15,5)$
and zero for $(9,3)$. Rank zero here concerns the comparison
quotient only.

### The two swaps

Work in the common coordinates $(A+\tau,B,C)$. The old sums are
now $\tau,\tau-1$. Each side's own coordinates are obtained by
subtracting $\tau$ from its $Z$ coordinate alone. Hence $E$ on
either side exchanges the $X,Y$ labels in the common coordinates.
The other two coordinates $X,Y$ are unchanged in that side's
own frame.

First impose all $d=1$ in both sectors of one side. Then in the
gauge $\gamma=1$, (2) gives $\epsilon=e=1$ and the $Y$ turn
labels are the $E$-translates of the $X$ labels, for both $X$
and $F$ turns. Write $U_i^J$ for the $K$ potential in class $J$
at address $i$. On each $X$ line of fixed numerical label $x$,
$$
                     (U_i^X)^{-1}U_{Ei}^Y=\ell_x
$$
is constant, since this is true along both sets of paired turns
and together they connect the line. Also $U_{Ei}^Z=U_i^Z$ by
$\epsilon_i=1$. At the position with equal $X,Y$ labels,
$\ell_x$ is just the edge label $X(x)\to Y(x)$. Consequently,
after setting these edges to one, every original edge label is
unchanged under simultaneous exchange of the classes $X,Y$ with
their numerical labels carried along. This follows by taking the
differences of the displayed potentials at $i,Ei$. The assertion
persists under any further vertex gauge common to $X(x),Y(x)$.

The two sets of equal-label edges used for the two sides form a
tree on the three copies of each name. Pin them simultaneously.
The two transpositions generate all permutations of the three
classes. Thus we have one label $l(x,y)$ on an ordered pair of
names, independent of the ordered pair of distinct classes used
to read it. It satisfies
$$
             l(x,x)=1,\quad l(y,x)=l(x,y)^{-1}.
$$
The remaining coordinate changes are one per name.

### The two additional sums

At phase zero in either side's own coordinates, on both the $K$
and the $M$ triples, $P$ exchanges the other two numerical labels
at fixed $X$. For $K$ this is the definition of the turn. For
$M$ the same statement follows by changing the outgoing $XZ$
address by $R^{-1}$, which converts the $K$ complementary entry
into the $M$ complementary entry. Also $E$ exchanges the other
two labels at fixed $Z$. Thus each triple of distinct labels of
sum $s=0$ or $-1$ in that frame gives a six-element alternating
component. A triple with repeats has no triangle condition left
to check after folding.

In the order $Z,X,Y$ write such a triple as $(a,b,c)$.
Successive $p_i$ are $(a,b,c),(c,a,b),(b,c,a)$. The walk
$V_0V_1V_2$ visits, in common coordinates,
$$
                     a+\tau,\ b,\ c+\tau,\ a,\ b+\tau,\ c .
$$
Using the old triangles of sum $s+\tau$ to omit the three shifted
vertices, the relation $z=1$ becomes the triangle on $b,a,c$.
We therefore have all triangles of the four sums
$0,-1,\tau,\tau-1$.

### Reduction to the common divisor

For fixed $x$ put $F_x(y)=l(x,y)l(y,x+\tau)$. If $y+z$ is
$-x$ or $-1-x$, applying triangles to $(x,y,z)$ and
$(x+\tau,y,z)$ gives $F_x(y)=F_x(z)$. The two corresponding
involutions of $y$ generate translation by one. Thus
$$
                     F_x(y)=F_x(x)=l(x,x+\tau)
$$
for every $y$. In each coset of $\langle\tau\rangle$ pin the
edges from a representative to the other names. Taking $y$ to
be that representative shows $l(x,x+\tau)=1$, hence
$l(x,y)=l(x+\tau,y)$. The labels descend to $\mathbb Z/h$.
The resulting presentation is on the complete graph on these
$h$ names with all triangles on distinct names of sums $0,-1$.
Every such triple lifts to one of the specified sums modulo $n$
by choosing two lifts and solving for the third.

Conversely any labels on this smaller graph satisfying the two
families give a solution by pulling back. All old triangles hold.
At each main turn the two neighbours of the turn have the same
reduced name, since the frames agree after reduction. The walks
therefore have product one. The $z$ walks hold by the calculation
of the preceding subsection. For the $d$ walks, $U_i$ and $V_i$
have the same sequence of reduced labels, so their products agree.
This verifies both comparison relations. Completing the stated
pins by the same tree on coset representatives gives inverse
assignments in arbitrary groups, proving the presentation claim.

### Free rank

For $h=1$ the graph is a point. For $h>1$ every unordered edge of
the complete graph is in at most one distinct-label triangle of
each sum. Every component of the adjacency graph of the triangles
has a boundary edge belonging to only one triangle. To see this,
before forgetting order and repeats, join the ordered triples of
the two sums when they agree in two positions. This graph is
connected: alternating the changed position between the third and
one of the first two gives unit moves in the first two coordinates
at fixed sum. From a distinct-label triple follow a path to a
triple with a repeat and stop at the first repeat. The preceding
steps descend to adjacent triangles, and the last shared edge
is a boundary edge. Deleting a triangle with its boundary edge
eliminates one graph generator freely. The remaining components
still have boundary edges, so the process removes all triangles.
The graph stays connected since the other two sides of each
deleted triangle provide a detour.

For sum $s$ the number of triangles is
$(h^2-3h+2t_s)/6$ with $t_s=\#\{x:3x=s\}$, by inclusion-exclusion
on equal coordinates. Subtracting the counts for $0,-1$ from
$(h-1)(h-2)/2$ gives (3), since $t_0+t_{-1}$ is two if $3\nmid h$
and three otherwise.
