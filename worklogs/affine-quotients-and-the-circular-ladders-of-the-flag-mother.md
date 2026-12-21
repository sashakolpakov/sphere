# Affine quotients and the circular ladders of the flag mother

A possible exponential count is to express the flag action as a
registration of circular ladders, erase dependent columns, then
use the [parallel turn theorem](parallel-turns-and-one-cycle-in-the-twisted-square.md).
There is a linear obstruction, even allowing an arbitrary choice of
columns and extra link deletions. The proof uses the group with
**one letter per column** and a relation at each registration.

## The bound and the obstruction

Use the [flag mother](mother-group-permutation-coordinates.md),
$u=ab$, $v=at$, $\sigma=uv$, $B=va$. Write $N$ for the number of
packets, $V$ for the number of vertex residues and $E=N+V$ for the
number of alternating $u,v$ circuits. Use the normal-generation test.
The packet graph $Q$ has the $2N$ faces $F$ as edges.
Take another graph $R$ with the packets $T$ and vertices $x$ as nodes,
the same edges $F$ and the $4N$ corner incidences $C_{Tx}$ as edges.

At each flag use three ports in cyclic order
$(v,\sigma\text{ out},\sigma\text{ in})$. The fixed links are the
$v$ pairs and directed $\sigma$ steps from out to in. The component
for a circuit $e$ is a circular ladder of $s_e$ rungs, one per
$v$ pair on it. Indeed $v\sigma v=\sigma^{-1}$ and each circuit
has two $\sigma$ cycles. Use this plane rotation, including the
cases $s_e=1,2$. Register the sites by $B$ with rung ports
corresponding and out matched to in.

The alternating circuits of fixed links and registrations are
indexed by the edges of $R$. The rung circuits use $vB=a$, one per
face, and the rail circuits use $\sigma B=ua$, one per corner.
In the first case each circuit uses both $a$ triples of its face.
In the second, following each directed rail yields one cycle of
$ua$ of length three. Thus erasing a column deletes **three**
fixed links, possibly on several ladders.

Choose a set $H$ of columns and erase them. Let $r$ be a number of
additional fixed links whose deletion suffices to exclude $K_4$
minors in the resulting fixed graph. Then:

* The number of action classes admitting $\beta(H)+r\le d$ is at
  most $C^N d!$, with $\beta$ the graph cycle rank in $R$.
* There are passing actions with bounded $s_e$ for which
  $\beta(H)+r=\Omega(N)$ for **every** such choice.

Here is the quantitative assertion behind the second claim.
For this assertion work in the simplicial case. Write $H_0$ for
a spanning tree in $R$ extending a maximal forest of $H$.
Let $W$ be the set of ladders still containing a $K_4$ minor
after erasing just $H_0$. Then $|W|\le3\beta(H)+r$.

For an arbitrary list $L$ of original edges put
$G_L=\pi_1(Q)/\langle\!\langle w_e:e\notin L\rangle\!\rangle$
where $w_e$ are the first returns. Let $X$ be the vertices
incident to $L$, $n_x$ the number of packets at $x$.
In any scalar affine image of $G_L$ over $\mathbb C$, let $h$
be the dimension spanned by the vectors $(1-\lambda,b)$
of transformations $z\mapsto\lambda z+b$. Then
$$
                     h\le 3\sum_{e\in W}s_e+12\sum_{x\in X}n_x .       \tag{1}
$$
The same estimate applies if $W$ contains additional ladders.

## The column dependencies

Orient the face edges arbitrarily and the corner edges from packet
to vertex. Give each a letter with the inverse for reverse traversal.
On a rung at a flag of packet $T$ crossing $F:T\to U$ put $f$ for
that oriented edge. Give the incoming rail port at this flag the
inverse letter of its $ua$ cycle, and the outgoing rail port the
positive letter of the $ua$ cycle at the next flag $\sigma i$.
These are inverse readings across every fixed link and every
registration, since $ua=\sigma B$. A row in cyclic order reads
$$
                    f C_{Ux} C_{Tx}^{-1}=1,                         \tag{2}
$$
and its mate reads the inverse. Here $x$ is well defined by the
orbits of $\langle\sigma,B\rangle$.

Over either $\mathbb F_2$ or $\mathbb F_3$, the kernel on columns
of the signed row matrix is exactly the space of gradients on $R$.
Indeed summing (2) additively around one $\sigma$ cycle telescopes
the corner entries, so the face assignment vanishes on each return.
Those returns span the integral cycle space of $Q$ by normal
generation. Subtract a packet gradient, leaving the faces zero.
The corner values are now constant at each vertex, as required.

The $6N$ rows are the edges of the graph on ladder owners given by
the registrations. It is connected by transitivity. Each signed
column is a circulation there, orienting edges by choosing the
first site in their row. Their rank $6N-(E-1)$ is the full cycle
rank. Erasing $H$ drops the rank by exactly $\beta(H)$, since the
gradients restrict to a space of dimension $|H|-\beta(H)$ on it.

This proves the counting assertion by the
[seed forest proof](the-seed-forest-on-disconnected-return-graphs.md).
Keep the original ladder owners even after erasures. All physical
fixed paths stay within these owners and the registrations still
connect them. The original ladders and the erased ports are local
data costing $O(N)$ bits. The row defect before the $r$ extra cuts
is $E-1+\beta(H)$ and the forest absorbs $E-1$ seeds. The recovered
registration restores every original $B$ pair even if no port
remains on it. Hence $a=vB$ and the other generators follow.
For (1), replacing $H$ by $H_0$ can restore links from only
$\beta(H)$ columns, proving the stated bound on $|W|$.

## A lemma on the transposed equations

Consider plane fixed graphs of degrees at most three with an owner
for each component, allowing several components per owner. Links
pair ports, and registrations pair sites with cyclic orders reversed.
Each alternating circuit has a symbol read with opposite signs across
either kind of pairing. The relation for a registration reads the
letters at one site in cyclic order. Assume the signed columns span
the cycle space of the registration graph on owners over **both**
fields above. Protect any set of owners so that the other fixed graphs
are $K_4$-minor-free. Allow equations to be omitted only at pairs
of protected sites.

For a scalar affine assignment satisfying the retained equations,
let $h$ count the dimension above on all assigned symbols. Let
$\nu$ be the binary nullity on symbols using the retained equations,
also pinning to zero every symbol assigned the identity transformation.
If $p$ sites are protected, then
$$
                            h\le \nu+3p/2.                          \tag{3}
$$

Indeed $D(g)=(1-\lambda_g,b_g)$ satisfies
$D(gh)=D(g)+\lambda_g D(h)$ and vanishes precisely at the identity.
With only protected sites left, each circuit needs two ports, giving
(3). Symbols occurring nowhere, if kept, contribute at most one to
$h$ each and contribute one to $\nu$ when nonidentity.

Use the following reductions at unprotected sites. Full cycle span
always refers to **all** rows including omitted ones. Only retained
equations are used to change the assignment. There will be one
symbol per physical circuit in each resulting system.

* A zero-port row is a bridge and can be removed. At degree one
  set the symbol to the identity and delete its entire circuit
  and row. A loop at a site gives adjacent inverse letters.
  Cancel them, bypassing the two corresponding ports of its mate,
  and apply the degree-zero or degree-one rule to the remaining
  row. If the third letter belongs to the loop circuit, erase
  the entire circuit. A disappearing free symbol may be kept as
  an isolated symbol. We use the same convention if a degree-two
  bypass removes both monogons and their identified symbol no
  longer occurs.
* A degree-two word $AB$ in different symbols identifies $B=A^{-1}$.
  Bypass at both sites, merging the two circuits. This preserves
  $h,\nu$ since the identity pins agree. If the two letters use
  the same symbol the row is zero modulo two, hence a bridge by
  cycle span. A closed circuit crosses a bridge equally in each
  direction, so the letters are inverse. Handle the resulting
  split as described below.

These are ordinary column pivots when the row is nonzero.
In particular the column operations take the whole image with
the removed coordinate zero, then project away that coordinate.
This is the full cycle space on the remaining graph. The identity
pins agree with eliminating a variable forced to be the identity.
A bridge needs no pivot.

If every remaining unprotected site is cubic without loops, choose
two joined by parallel links bounding an empty digon. To see this,
a simple $K_4$-minor-free graph has a vertex of degree at most two
outside any specified edge, by the
[degree lemma](parallel-turns-and-one-cycle-in-the-twisted-square.md#the-fixed-graph-theorem).
Take a side of a parallel pair containing the fewest vertices of
its connected component. A third parallel link can always be
handled by taking two consecutive links of the triple. If nonempty, at most one of the two exterior
ports enters that side, since otherwise the other side is empty.
The graph strictly on that side therefore has all degrees three
except at most one degree two. It cannot be simple, by the degree
lemma applied at that exception. An internal parallel pair gives
a smaller side, a contradiction.

Write the cyclic orders there as $(0,1,2)$ and $(0,2,1)$ with
ports $1,2$ joined across. Call the two sites $p_1,p_2$.

* If mates, the registration permutes the indices cyclically.
  A nonidentity shift gives a single symbol cubed, because the
  two interior links identify all three letters with the same
  sign. This row is zero modulo three, impossible at an owner
  loop. For the identity permutation the two interior symbols are
  private monogons. Drop the row and the private letters, bypassing
  the exterior. This projects the full matrix onto the other rows.
  If both private symbols are nonidentity, $\nu$ drops by one
  and $h$ drops by at most one. If at least one is identity the
  other is determined by the exterior letter, so neither dimension
  changes. This uses the identity pins also on the exterior.
* Otherwise the two words are $A X Y$ and $B Y^{-1}X^{-1}$.
  Replace the first by $AB$ and keep the second. This is exact
  over every group. Splice the two former mates by corresponding
  indices and bypass the exterior ports of $p_1,p_2$. The new
  registration reverses orders and, after $B=A^{-1}$, its word
  is the retained word up to inversion and rotation. The two
  interior strands are just compressed. This is the degree-two
  rule on $AB$, including the same-symbol case. To see cycle span,
  orient both old rows out of the common owner $O$, to owners
  $P,Q$ respectively. Replace the second edge by $P\to Q$ and
  keep the first. Adding the second coordinate into the first
  is precisely the change of circulation coordinates. Apply the
  degree-two argument in this graph.

**The bridge split.** In the same-symbol case the edge about to
be removed is a bridge, including in the changed graph of a splice.
All other circuits stay on one side or the other. The shared circuit
crosses the bridge exactly twice. Bypassing closes its two pieces
separately, one on each side, ignoring any empty piece. For a splice
one piece uses the retained third crossing, the other uses the
exterior bypass. Give each nonempty piece its own symbol, with the
old value in the inherited direction. Full cycle span in each child
follows by projecting onto that side. The two children now share
at most one assigned symbol. If shared and nonidentity, the two
vector spans intersect on its nonzero vector. Thus $h$ is at most
the sum of the child dimensions minus one, while $\nu$ is at least
the sum of child nullities minus one by imposing agreement. If
the shared symbol is identity, its two values are already pinned
and there is no subtraction on either side. In the absence of a
shared symbol the dimensions satisfy the same inequalities without
subtraction. The protected site counts add to at most the old one.
This proves (3) by
induction. Every fixed graph operation is a deletion or suppression
after retaining at most one link of a parallel pair, hence preserves
the required minor exclusion and the inherited rotations.

## Application to simultaneous quotients

Represent a scalar affine image of $G_L$ by edge labels on $Q$,
pinning a packet tree. At $x\notin X$ the labels on $Q_x$ have
trivial products on all its face circuits, which are returns away
from $L$. By the [plane graph argument](normal-generation-and-the-cost-of-packet-squares.md#reading-the-free-group-from-the-angle-order)
they are potentials. Choose the $C_{Tx}$ to satisfy (2) there.
Choose arbitrary corner labels at $X$, omitting those equations.
Change gauges on $R$ to pin $H_0$, keeping the base gauge fixed.
The remaining letters still generate the original image or a group
containing it, by telescoping on based walks.

Erasing $H_0$ retains full cycle span in both fields and leaves
zero binary nullity before omissions. At most $3\sum_{x\in X} n_x$
equations were omitted, counting even the packet readings.
Protect $W$ and all ladders at edges incident to $X$. Every omitted
row has both sites protected. The latter ladders use at most
$6\sum_{x\in X} n_x$ sites, by the three edge occurrences at a
packet corner and two sites per visit. Equation (3) gives (1).

Use the [simultaneous return quotients](recovering-dual-graphs-from-short-ordered-cycle-bases.md)
with $t$ disjoint lists, $N=\Theta(t)$. Each $G_{L_j}$ has the
[amalgam presentation](../many-nonlocal-face-pairings.md#a-sphere-with-many-high-rank-disjoint-knots)
with $a b_i a=b_i a b_i$ for $1\le i\le t$. Take a primitive
sixth root $\alpha$, send $a$ to $(\alpha,0)$ and $b_i$ to
$(\alpha,e_i)$ in scalar affine coordinates on $\mathbb C^t$.
The braid equations use $\alpha=1+\alpha^2$, giving $h=t+1$.
Since the vertex sets are disjoint, (1) implies
$$
                      t(t+1)\le 3t\sum_{e\in W}s_e+48N .
$$
The cited template family can use bounded incidence. Use disjoint
boundary sets on each constant block so each boundary identification
joins only two blocks. In the disk table with $t$ extra names,
repeatedly star a triangle using its three most recent names,
always replacing the oldest name for the next triangle. Each name
participates in at most three further starrings. The fixed products
and fixed subdivisions thus keep all $s_e$ bounded. This proves
the second claim. The weighted obstruction itself needs no bound
on the $s_e$.

The [checker](verify_affine_flag_ladders.py) uses scalar affine
labels over $\mathbb F_7$, where $3$ satisfies the same sixth-root
identity. It rebuilds the circuits and checks both cycle ranks and
the direction of the dimension inequality at every reduction,
including the two kinds of bridge split.
