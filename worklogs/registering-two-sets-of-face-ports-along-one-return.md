# Registering two sets of face ports along one return

Fix two connected flag actions with free finite factors. On each choose
\(k\ge1\) distinct physical face ports. Join corresponding ports by the
two crossed matchings per face used in the [regular five-tetrahedron
connector](exponentially-many-completions-of-one-alternating-modular-pair.md).
The pairing of the \(k\) faces and the corner identification at each
pair may vary. Both tables and both sets of ports are fixed.

Suppose each first-side port has one designated corner on a common
unoriented \(p=BC\) return, which visits these \(k\) corners exactly
once in cyclic order and encounters no other cut corner. At all except
\(d\) ports, each of the two remaining corners has its own unoriented
\(p\) return containing just that one cut corner. At the \(d\)
exceptional ports the secondary corners are unrestricted.

A passing registration transports the cyclic order of the designated
corners to pieces of second-side returns with at most \(4+24d\) breaks
on its \(2k\) directed sites. There are at most
\(6^{O(k)}(2k)^{O(d+1)}\) passing registrations. For \(d=0\) the
target corners belong to one unoriented return and their order and
orientations are fixed by one initial directed corner. This gives at
most \(6^{O(k)}\,2k\) registrations.

## The rank seen by the projections

In the old graph whose vertices are \(\langle A,B\rangle\)-orbits, a
paired pair of \(A\)-triples is an edge. Map the graph after joining to
a graph \(D\) with two vertices and \(k\) edges: send each old side
to its own vertex, and both crossed edges at port \(i\) to edge \(i\).
The new \(p\)-returns are the native relators. For a pass their binary
classes span the image of the graph cycle space in
\(H_1(D;\mathbb F_2)\), by the
[mother-group presentation](mother-group-permutation-coordinates.md).

Cutting the selected faces can disconnect either side. At each of the
\(k-d\) ordinary ports, the first-side endpoints are still joined in
the fully cut first-side graph: the rest of a secondary return bypasses
that face without encountering another cut. The two crossed edges at
this port and that bypass give a path between the two second-side
endpoints with cancelling projected label \(i^{-1}i\), or its reverse.

Collapse the connected open components on each side, also allowing
these null-labelled connections within the second side. Every such
connection lifts to a path whose projection cancels. Each side now has
at most \(d+1\) pieces, since only the \(d\) exceptional old edges may
still need restoring. Retain two distinguished crossed edges per port.
Cycles in the graph on those pieces lift up to their projected class in
\(H_1(D;\mathbb F_2)\). Identifying all pieces on each side introduces
at most \(2d\) cycle-space dimensions. Identifying the parallel copies
of each edge then surjects on \(H_1(D;\mathbb F_2)\). At least
\(k-1-2d\) independent projected relators are therefore necessary.

Temporarily route the exceptional secondary corners as if each had its
own once-cut return. A previous unoriented relator is unchanged unless
it used one of at most \(4d\) exceptional secondary directed ends.
Consequently the modified system still contains at least \(k-1-6d\)
independent projected relators. This comparison only changes walks in
\(D\) and requires no passing action after the change.

## The two directed orders

At every port let the target corner be the second-side corner matched
to the designated one. Each corner has two directed ends exchanged by
\(C\). In the modified system a passage from the second side to a
secondary corner comes straight back via its partner at the same
port. In \(D\) the two steps cancel; inside the second side the return
resumes its old circuit. Every nonzero projected class thus uses a
designated corner.

Let \(\alpha,\beta\) be the old first returns on the first and second
sets of \(2k\) designated ends and let \(\sigma\) be the identification
from the first set to the second, commuting with reversal \(C\). The
two crossings induce, with rightmost factors acting first,
\[
                        W=\alpha\sigma^{-1}\beta^{-1}\sigma .
\]
Indeed, crossing at \(x\) gives \(B\sigma x\), the old \(BC\)
successor of \(C\sigma x\). The two crossing-and-return maps are
\(\beta C\sigma\) and \(\alpha C\sigma^{-1}\). Reversal conjugates
each old first return to its inverse. This proves the formula,
including the transparent shortcuts just described.

The union of the two perfect matchings \(\alpha C\) and
\(\sigma^{-1}\beta C\sigma\) on the designated ends consists of
alternating polygons. The matchings have no fixed point because
\(C\) exchanges the two directions of each old edge return.
Every polygon, including a double edge, gives two \(W\)-cycles and one
unoriented relator. Hence the transposition length satisfies
\[
                          |W|=2k-c(W)\le2+12d.
\]
The two directed orders therefore agree at all but at most
\(2|W|\) sites after transporting by \(\sigma\).

Choose the target corner at each second-side face in at most \(3^k\)
ways, determining \(\beta\). There are at most
\((1+(2k)^2)^{2+12d}\) choices for \(W\). Since \(\alpha\) has two
cycles, \(c(\beta)\le2+|W|\). Given \(W\), any two possible
conjugators differ by a centralizer element, determined by the image
of one initial site in each cycle. This gives at most
\((2k)^{c(\beta)}\) choices. The remaining local identifications cost
a constant per port.

## The exact order for \(d=0\)

The projected classes now span all of \(H_1(D;\mathbb F_2)\). Suppose
the target corners belong to \(t\) unoriented second-side returns.
Their orders and the first-side order give a signed rotation system
with one first-side vertex, \(t\) second-side vertices, and \(k\)
edges. A ribbon records the corner identification, with its two sides
the two directed ends already used above. Its boundary walks are the
alternating polygons. The underlying graph is connected.

If there are \(f\) boundary walks, their binary span has dimension
\(f-1\). Every edge has two incident boundary sides, and the only
dependence is the sum of all boundaries by connectivity of the dual
graph, including when some edges meet the same boundary twice.
Consequently \(f-1\le k-t\), the cycle rank before identifying the
second-side vertices. All nonzero projected classes come from these
boundaries, so \(f-1\ge k-1\). This forces \(t=1\) and \(f=k\).
All alternating polygons are double edges, hence \(W=1\).
One directed initial image fixes the conjugator on the whole first
\(\alpha\)-cycle; reversing ends fixes the other cycle. There are at
most \(2k\) possible identifications per choice of target corners.

## Ports with disjoint return sets

For any connected assembly graph \(D\), suppose the projection onto
\(\pi_1(D)\) is surjective. This holds, for example, if each dual
graph stays connected after all cuts. At each vertex generate an
equivalence relation on its incident ports by pairs visited by the
same old return. Split the vertex by these classes to form \(D^*\).
Each projected new return lifts to \(D^*\). Attach all split
vertices back to their original vertex with incidence edges. Killing
the fundamental group of each connected component of \(D^*\) and
contracting it to a point gives a free quotient of the filled group,
of rank \(\beta_1(D)-\beta_1(D^*)\). This follows as well by subtracting
the graph cycle ranks before and after contracting those components.

For two connected-open blocks joined through \(k\) ports, if no old
first-side return visits two ports this gives a quotient \(F_{k-1}\).
The same holds for an arbitrary second block when every first-side
port additionally has a once-cut return. The bypass at every port
then makes the cut first side connected and recovers every missing
second-side connection with null projected label. This yields the
required surjection on graph fundamental groups.
