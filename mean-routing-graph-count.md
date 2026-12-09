# Counting graphs routed through an enumerable host family

Fix bounds \(\Delta,b\). Let \(A_m\) be the number of isomorphism types of available (possibly disconnected) host graphs on \(m\) vertices, of maximum degree \(\Delta\). Count unlabelled guest graphs \(G\) on \(n\ge1\) vertices, also of maximum degree \(\Delta\), admitting the following data in one of these hosts \(K\) with at most \(s\) vertices:

* A placement of guest vertices on host vertices, using at most \(b\) guests per site.
* One host walk between the placed ends of each guest edge, of total length at most \(w\). A step uses a specified incident halfedge. A length-zero walk is allowed.

The number of guests is at most
\[
             \exp\bigl(O_{\Delta,b}(s+n+w)\bigr)
                  \sum_{m=1}^{s} A_m .
\]
Walks can share vertices or edges with unlimited congestion. Both graphs can have parallel edges, loops or isolates. In particular, bounded mean walk length through an exponentially countable family of linear-size hosts gives an **exponential guest count**, including when only the host's three-page subdivision is known to be linear and some heavily used host edges have large subdivision lengths.

## Reconstruction

For each host isomorphism type fix one numbered representative with fixed local port numbers on the halfedges. For example take a lexicographically minimal encoding among all possible numberings. Any routing in an isomorphic host transfers along an isomorphism to this representative. Its choice is unnecessary in the record. Record an occupancy in \(\{0,\ldots,b\}\) at each host site. Use numbered local slots for the occupants; all resulting guest vertices, including isolates, are now named by (site,slot).

Orient each guest edge, and list its walk at its source slot, ordering lists at a slot arbitrarily. Record the number of outgoing entries per slot, at most \(\Delta\) including loops. For each walk write its outgoing port numbers in order and an end marker specifying its destination slot at the reached site. Thus no destination *site name* is transmitted. The empty walk terminates at its source site and still specifies its destination slot. Local site occupancy and the with-repetitions edge list give a deterministic reconstruction. For a disconnected host a walk stays within its own component automatically.

Occupancies and list counts allow \((b+1)^s(\Delta+1)^n\) choices. The remaining stream has at most \(w+\Delta n\) symbols in an alphabet of size at most \(\Delta+b\), with one terminal symbol per edge. Allowing shorter streams or using one padding symbol gives the asserted bound. Rooting, an orientation or bounded-alphabet decorations on the guest cells may be added at a further exponential cost. There is no division by an automorphism group and no permutation of global guest names.

## Sphere graphs and iteration

For an \(N\)-tetrahedron face table one may use its dual or matched Whitehead graph, or the cubic graph of all meridian occurrences on its one-vertex recoding. They have bounded degree and size \(O(N)\). With the applicable rotations, matches, signs or equivalent face-table markings, each graph has at most exponentially many native interpretations. Hence an exponential bound for genuine spheres follows if each successful input admits a choice of such graph routable with \(b=O(1)\) and \(w=O(N)\) into an exponentially counted bounded-degree host family of size \(O(N)\). No restriction on an individual host edge's load or layout length is required for this counting implication. On the same hypotheses, constructing a linear three-page subdivision of the *guest* remains a separate issue. [Native graph comparison and layout transfer](routing-sphere-graphs-in-books.md) · [Exponential host classes from layouts](book-layouts-of-sphere-graphs.md)

The estimate also composes. If \(G_0,\ldots,G_t\) are successive hosts with uniformly bounded degrees and site multiplicities, then for a fixed final isomorphism type the logarithm of the number of recoverable initial graphs is \(O_{\Delta,b}(\sum_{i=0}^t |V(G_i)|+\sum_{i<t}w_i)\), allowing the intermediate sizes and length bounds to vary under the same total budget. Delimit the per-level finite-alphabet streams, parsing backwards. Occupancies give the next number of vertices and list counts determine where the port words end. Empty redundant levels may be omitted; each nonempty level uses at least one vertex. A geometric decrease in sizes and walks of bounded mean length per level thus preserve exponential counting over arbitrarily many levels. Such hosts have yet to be obtained from the normal-generation condition for all spheres.

## Variable host degrees and fibre sizes

Only the guest degree bound \(\Delta\) is needed if the budget accounts for the choices at the sites where they occur. Write \(b_v\) for the number of guests placed at \(v\), orient each routed edge, and define
\[
 E=\sum_v b_v\log_2(b_v+1)
   +\sum_{\text{walk steps departing }u}\log_2(\deg_K(u)+1).
\]
Among the same host isomorphism types, the number of guests admitting a witness with this cost at most \(E_0\) is at most
\[
             \exp(O_\Delta(s+n+E_0))\sum_{m\le s}A_m .
\]

On the fixed host representative write the occupancies with unary separators, using at most \(n+s\) bits. Write outgoing list counts as above. During a walk transmit one continue bit and a fixed-length local port at each visit with a departure. At the end transmit a stop bit and a fixed-length index among the occupants of the site reached. Self-loops have two distinct local ports. The decoder knows the alphabet sizes before reading each index, and sites with no occupant cannot occur as destinations. There are at most \(\Delta n\) terminations. At most \(\Delta b_v\) of them can fall at any one site, which bounds their total cost by the first sum times a constant depending only on \(\Delta\). The second sum pays for all continuation bits and all port indices. This argument also covers empty walks and disconnected hosts. Concatenating these codes gives the same multilevel result with the sum of the new per-stage budgets.

The two charges measure different ways that a short route can carry many choices. Placing one guest at each leaf of an \(n\)-leaf star routes every simple guest graph in two steps per edge. Each such route has one departure from a site of degree \(n\). Placing all guests at a single isolated site instead makes every walk empty, and moves all endpoint choices into the fibre index.
