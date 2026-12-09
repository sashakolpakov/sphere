# Two independent planar banks have a simultaneous sphere filling

Use the four-corner Borromean voltage chart on s sheets, with

    e00=A, e03=B, e30=C, e33=id,

and all other edge voltages identity. Suppose A is one full s-cycle and

    c(B) + c(B^(-1) A) = s+1,
    c(C) + c(C^(-1) A) = s+1.

Then the degree-16s Borromean exterior cover has an actual S^3 Dehn
filling using a geometrically triangular collection of 8s+1 third-cusp
longitude components. Their total literal rectangle length is at most
44s. Thus the full filling has O(s) tetrahedra.

The choices of B and C are genuinely independent. Each condition is the
noncrossing-permutation interval for the fixed cyclic order A, of size
Catalan(s). Hence there are Catalan(s)^2 numbered pairs and at least
Catalan(s)^2/(16s) covering classes after simultaneous renaming and
passage to the unbased C4*C4 action. This improves the available
independent-bank example, but its entropy is still only linear in s.

## One common material tree

Use the seven ordinary base edges

    01, 02, 10, 11, 13, 21, 31

as a tree in K4,4. Its s lifts, together with s-1 consecutive A-edges,
form a spanning tree of the full lifted graph. Begin with these edges
known. Here marking an additional edge means selecting a rectangle
elevation which crosses that edge once and has no other unknown edge.
Reversing the marking order is exactly the geometric 1/2-handle
cancellation criterion in
[the rectangle-peeling construction](rectangle-peeling-sphere-fillings-in-the-borromean-commutator-cover.md).

Mark the five ordinary pivots in this order:

| Rectangle type | New edge |
| --- | --- |
| 01 | 12 |
| 10 | 20 |
| 11 | 22 |
| 12 | 23 |
| 21 | 32 |

Each has s individual elevations. All other edges of its rectangle
are already known. Next the s elevations of rectangle 22 mark the
e33 edges, since their voltage is identity. These six groups use 6s
components of length four. The sole elevation of rectangle 00 follows
the full A-cycle; it marks its one remaining edge and has length 4s.
All A-edges are now known.

## The two banks now close independently

The residual A/B sheet graph has a connected planar cellular embedding
whose face boundaries are the A-cycle, the B-cycles and the
B^(-1)A-cycles. This is the same pair-of-pants ribbon construction as
in
[the planar dessin filling](opposite-borromean-voltages-and-planar-dessin-sphere-fillings.md),
with one cyclic orientation reversed. The displayed cycle-count equality
is precisely its Euler genus-zero condition.

Take the common tree consisting of the A-cycle with one edge omitted.
The complementary dual edges form a tree on the face disks. The pure
A face is a leaf of that dual tree, because exactly one of its boundary
edges lies outside the primal tree. Its edge has already been marked.
Remove that leaf. The remaining dual tree has s edges, all B-edges.
Successively take a leaf face, mark its one remaining unknown B-edge,
and delete it, omitting the final face. This selects s components from
the original rectangle families 02 and 03.

The identical argument in the A/C sheet graph selects s components
from rectangle families 20 and 30. Those curves use only A, C and
ordinary edges. They do not use any B-edge. Consequently either bank
can be processed after the other, with the same common A tree and
without any alteration of the other bank's registration.

All these are original material rectangle elevations. The ordinary
detours do not create extra visits to any A, B or C handle. A lifted
elementary rectangle is a simple cycle in the lifted K4,4 graph, so the
selected new edge is traversed geometrically once. The complete order
therefore gives 6s+1+s+s=8s+1 genuine cancellations. The two B families
have total length 8s, as do the two C families, yielding the bound

    24s + 4s + 8s + 8s = 44s.

The input perms remain in the covering inverse; they are not forgotten
because a later manifold-recognition argument cancels their handles.
As usual the original lifted cover and the actual filling charts may
be retained with a finite palette at exponential marking cost.

## Verifier and the next missing step

[verify_four_corner_rectangle_peeling.py](verify_four_corner_rectangle_peeling.py)
constructs all sixteen physical rectangle families, with total length
64s, and tests a spanning-tree/free-edge certificate without freely
reducing the paths. It separately computes the mod-two rank of the full
peripheral return matrix. Its fixed-one-clock tests gave 4,25,196
independent successful pairs for s=2,3,4, agreeing with Catalan(s)^2.
These computations motivated, but are not used to replace, the all-size
dual-tree argument above.

If A has several cycles, its known edges do not connect all sheet
components. The independent bank argument then leaves handles coupling
the A-cycle components. They cannot be discarded or filled by a free
renaming. The final four-letter rectangle family is a possible source
of actual cancellations for them, but no factorial independent-order
family passing that remaining condition is established here.
