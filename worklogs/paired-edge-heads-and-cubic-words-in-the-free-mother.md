# Paired edge heads and cubic words in the free mother

The entire growth problem admits the following fixed input. Use a
connected plane multigraph with **one distinguished vertex of degree
$m$ and $m$ trivalent vertices**. Fix its rotations and orient each of
its $2m$ edges. Loops and parallel edges are allowed. A loop has two
different ends.

Choose a fixed-point-free involution $\pi$ on the $2m$ edges. There
are $(2m-1)!!$ candidates. For each pair exchange the heads of the
two edges, leaving all slots and their rotations fixed.

* Require exactly $m+1$ face cycles after these switches.
* Give each pair one free generator. At each trivalent vertex read
  the three incident slots in cyclic order, with exponent $+1$ at a
  tail and $-1$ at a head. Require that these $m$ words normally
  generate the free group of rank $m$.

Both readings of a slot before and after switching use the same
letter and sign. The distinguished vertex contributes **no word**.

Let $P_m$ maximize the number passing over a single fixed directed
map on named slots. With $S_N$ counting unmarked spheres and an
absolute $C$,
$$
         P_m\le 48(4m)S_{8m},\qquad
         S_N\le C^N\max_{1\le m\le18(2N+3)} P_m .               \tag{1}
$$
Thus it suffices to get unbounded $\log(1+P_m)/m$, even along a
subsequence. The group always has $m$ generators and $m$ relations
of total length $3m$. Each generator occurs at most twice with each sign.

## The mother and its stabilizer

Let $J$ be the specified rotation on the $4m$ slots, $A$ the original
edge involution, and $B$ the involution after switching. Use
$$
  F(t,p,q),\qquad(t,p,q)\longmapsto (J,A,B),\qquad
                  t,p,q,tp,tq,p^{-1}q
$$
as mother, action and list of first returns. The action is transitive
already under $J,A$. Each joint $A,B$ orbit is a regular Klein
quartet. Denote the slot letters with signs by $z_i$, so
$z_{A i}=z_{B i}=z_i^{-1}$. The fixed map gives $c(JA)=m+1$.
The only cycle test is $c(JB)=m+1$.

In any group the omitted word follows from the other vertex products.
Indeed contract the edges of a spanning tree of the fixed map towards
the distinguished vertex. If one endpoint word is one, deleting
the two opposite edge letters and splicing the cyclic lists preserves
the condition that the other word is one. At the last vertex the
remaining matching is noncrossing by the plane count, so its word
reduces freely. This reasoning applies even when different edges
have the same letter.

Put $u=JA,v=JB$. Full binary rank of the cubic words forces $u,v$
jointly transitive. To see this take a bit $h_i$ constant on each
joint orbit. Then $h_i+h_{A i}$ is constant on every quartet,
since $AB=u^{-1}v$. It equals $h_i+h_{J i}$ and therefore sums to
zero around every vertex. Full rank gives $h_i=h_{A i}$, hence $h$
is constant by transitivity of $J,A$.

Since $c(u)+c(v)+c(u^{-1}v)=2(m+1)+2m=4m+2$,
the [based Schreier calculation](square-roots-and-one-return-in-the-free-mother.md#the-schreier-calculation)
applies. Explicitly, normalize the composite $tp,tq$ arrows by
the last three returns. The pure $p,q$ returns identify the
$t$ labels exactly as $z_{A i}=z_{B i}=z_i^{-1}$. The $t$ returns
read precisely our vertex words. The point stabilizer modulo all
based returns is therefore the presented group.

By the [six-return transfer](a-single-walk-group-in-the-three-layer-action.md#the-mother-and-the-three-blocks)
there are at most $48 S_{8m}$ passing simultaneous conjugacy
classes. A single slot image identifies the fixed pair $J,A$ with
a representative on the named sites by transitivity. Then $B$
recovers $\pi$. This proves the first inequality of (1).

## Reversing the reduction

Use the [balanced square action](the-half-turn-and-two-noncrossing-matchings-in-the-free-mother.md#from-every-balanced-square-action)
from a one-vertex input, before numbering by a long cycle.
There are $k\le9(2N+3)$ quartets and $k+1$ cycles of $J$.
In the [original reduction](two-commuting-involutions-and-one-long-cycle-for-every-sphere.md#from-an-arbitrary-input-to-the-fixed-pair)
one vertex is distinguished and the other $k$ cycles have length
two or three. Both $J,A$ and $J,B$ give connected plane maps.
The full signed vertex presentation on the quartets is trivial,
by the square-root calculation after the half-turn selection.
Orient the two $A$ edges of each quartet from positive to negative.
The two $B$ edges are then exactly the ones obtained by exchanging
heads.

At each undistinguished vertex of degree two add a slot $a$ in
one gap and a new vertex $(b,c,d)$. Install
$$
                  A:(a\,b)(c\,d),\qquad B:(a\,d)(c\,b).
$$
Both maps acquire a bridge with a loop at the new vertex, preserving
connectivity and the plane counts. Use signs $+,-,+,-$ in the order
$a,b,c,d$. The new vertex product reduces to the inverse of the new
letter. Eliminating it restores exactly the previous vertex words.
This works for all degree-two vertices independently.

If there were $h$ such vertices, put $m=k+h\le2k$. We now have
$m$ undistinguished trivalent vertices. The remaining degree is
$4m-3m=m$. Marking the inserted quartets and their roles recovers
the original action by skipping the added slots. The number of
possible fixed directed plane maps up to isomorphism is exponential
in $m$. For example record a plane spanning tree, the intervening
slots in its contour, a noncrossing matching there, and the directions.
Choose one naming per map. The inserted roles and the inverse readings
in the two cited reductions also cost only exponentially many choices.
This proves the second inequality of (1).

## An unlabelled cubic graph suffices

For $m\ge3$, split the distinguished vertex along its order into
a path of $m-2$ trivalent vertices. Choose a starting slot. When
$m>3$, give two slots to each endpoint and one slot to each interior
vertex in order. For $m=3$ keep the vertex. Subdivide each original
edge once and join the subdivision vertices of paired edges. Forget
all roles, orders and directions. The resulting cubic multigraph
has $4m-2$ vertices. It can have parallel edges.

Let $D_m$ count just these abstract graph types arising from successes
over **all** the fixed maps. For some absolute $C_1$,
$$
                    P_m\le C_1^m D_m,\qquad
                    D_m\le 48(4m) S_{8m}.                       \tag{2}
$$
For the first inequality mark the extra matching and the distinguished
path with its direction, recording the order of the original slots at
each end. Deleting the matching, suppressing the indicated subdivision
vertices and contracting the path restores the original graph together
with its edge pairs. The rotations at the ordinary trivalent vertices
and the edge directions need only a bounded number of bits per edge.
A slot image determines its naming in the fixed map. Conversely the
action $(J,A,B)$ up to simultaneous conjugacy and a choice of one
slot at the distinguished vertex completely determine this cubic graph.
This proves (2). In particular, no part of a superexponential gain
has to come from the choice of a rotation at the high-degree vertex.

The [verifier](verify_paired_heads_cubic_words.py) checks the switches,
the omitted word, and the subdivision and inverse operations.
