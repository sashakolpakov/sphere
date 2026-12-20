# The seed forest on disconnected return graphs

Use the [parallel turn decoder](parallel-turns-and-one-cycle-in-the-twisted-square.md)
with $n$ sites of degree at most three, fixed links $A$, and
a registration $C$ of the sites in pairs with port bijections.
The vertices of $Q$ are the $c$ components of the fixed graph.
Use one edge of $Q$ per registered pair, with loops and multiplicities.
Let $o$ be the number of components of $Q$.

Each alternating circuit of links and registrations gives a
binary circulation on $Q$, since a fixed link stays in one
component. Let $d$ be the codimension of their span in the binary
cycle space of $Q$. Equivalently, with $g=n/2$ pairs and the
pair-by-circuit matrix $M$ of that decoder,
$$
                  g-\operatorname{rank}_2 M=c-o+d.
$$
This counts circuits with multiplicity, even when a column vanishes.

**Theorem.** Suppose at most $r$ fixed links must be deleted to
make the fixed graph $K_4$-minor-free. Up to simultaneous renaming
of sites, the number of records with the indicated $n$ and with
the indicated upper bounds on $d,r$ is at most
$$
                          \exp(O(n))\,(d+r)!                     \tag{1}
$$
for planar fixed graphs. This includes all graphs in the case
$r=0$. It also bounds registrations of one such prescribed graph
up to its automorphisms.
The estimate permits bounded marks per site and per port, including
a choice of cyclic order. In particular for no deletions and
full cycle span the bound is exponential, with no restriction on
the number or sizes of components.

## Where the installations can go

Run the linked elimination and form its anonymous copies. By
the defect argument there are at most
$$
                            c-o+d+r
$$
seeds, each matching a physical block to its anonymous copy. This
includes degree-zero pairs. A known parallel pair, determined
from the fixed bypass marks, is installed for free. All uses of
the word component below refer to the **original** fixed graph,
before any discard or suppression.

Give every physical site its own component as owner. Give every
anonymous path a single owner, the component of its known
starting terminal $T$. There are three facts about this assignment.

1. Every physical splice block $p,q$ has a single owner. Indeed
   at the step making the splice the two sites are joined by
   current fixed links. Deleting links, bypassing at one site,
   and bypassing a parallel pair preserve membership in an
   original component. The same argument puts the two physical
   terminals of a known parallel removal in one component.
2. All fixed links and wires in the query graph, both physical
   and anonymous, are within owners. The local bypasses have
   this property too. Installing a block can join at most two
   owners. Initial installations other than seeds are within
   owners. An installation obtained by a query never joins
   different **current** components of owners, since the query
   has already traced a path between its endpoints using fixed
   links, wires, local bypasses and installed transitions.
3. At completion the identifications of owners give exactly the
   components of $Q$. Indeed a true anonymous path runs from
   $T$ to the other terminal through alternating registration
   pairs and physical splice pairs. The splice pairs already lie
   within owners. Installing all its blocks identifies each owner
   on that path with the owner of $T$. This has the same effect
   as joining the two owners of each original registration on the
   path. The paths exhaust the registrations. A path with no ports
   still identifies its two owners by its supplied terminal pair.

Draw the seed edges between the owners of the two corresponding
blocks. By 2 and 3 their graph on the $c$ components already has
exactly $o$ components. Choose a spanning forest of these edges.
Exactly $c-o$ seed edges are in it, leaving **at most $d+r$**
other seeds. For $d=r=0$ every seed is a forest edge. This statement
does not require that the seeds be selected in any particular order.

## Removing the addresses

Give each component a local description before assigning any
global names. Include its fixed graph, the marks for reconstructing
all physical parallel partners, the anonymous paths starting
there, the other local data of the decoder and the seed endpoints.
Each endpoint is one block and is used once. No correspondence
between different components is sent yet. In particular the
anonymous path includes only bounded local port numbers and
directions for successive steps. Its description never uses
the name of a site in a different component.

A connected planar graph of this degree has a linear-bit local
description. For instance mark a spanning tree and use its ordered
contour, the positions of the remaining port ends and a noncrossing
pairing of these ends. The contour can be obtained by contracting
the tree in a plane rotation. The remaining loops cannot interlace
there. Isolated vertices need a constant-size record.

For completeness all $K_4$-minor-free graphs here are planar. Delete loops and parallel copies temporarily. The
degree-two property in the linked proof permits successive
leaf deletions and suppressions in the simple graph. Restoring
vertices on edges, leaves and parallel copies or loops preserves
planarity.

Root the seed forest and order the children at each owner by the
local addresses of their endpoints. Mark which endpoints are for
children, which is the parent endpoint and which are for other
seeds. Give the local records in preorder, concatenated over the
trees. A unary length or the number of children at each owner
suffices to parse this order. The $i$-th child endpoint now
matches the parent endpoint at the root of the $i$-th child
subtree. This fixes the forest without any pair addresses.
For the $b\le d+r$ other seeds give the permutation between the
remaining physical and anonymous seed endpoints in their resulting
orders. This costs $b!$ possibilities. For every seed include the
bounded local bijection. The records now have a common numbering.
Choose the ideal query order of the original proof using that
numbering and append its conflict colours. The forest and all
local ordering choices can be made before the colouring.
The progress argument applies because the same true seeds have
been installed.

All local descriptions together have length $O(n)$ bits
apart from the single permutation on $b$ names. This proves
(1). Keeping distinct external names on the components can
cost more. Already on isolated sites every pairing satisfies
the cycle-space condition, but there is only one such record
up to simultaneous renaming.

[Checks of component ownership, the spanning forest and readback](verify_seed_forest.py)
