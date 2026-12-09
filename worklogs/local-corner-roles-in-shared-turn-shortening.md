# Shared-turn shortening with local corner roles

The shared-turn theorem does not require a global bipartition of
true vertices. The following sufficient formulation separates its
actual incidence requirements from such a bipartition. It applies
to the fixed-fine rows of clone-first pooling once the remaining
cap interfaces have their own compatible row certificate.

## Sufficient local-role hypotheses

Start with a certified sphere split into h fixed tetrahedra and
actual mixed rows. Each active tetrahedron has two designated red
corner occurrences, forming its row core, and two designated blue
corner occurrences, forming its sector edge. Require:

1. The physical red core edges and physical blue sector edges
   used by active cells are disjoint sets. True vertices may have
   red occurrences in some cells and blue occurrences elsewhere.
2. Two-red face continuations are the literal continuations of
   the specified red-core rows, with the corner roles transported
   by their actual face maps. A row end meets the fixed exterior.
3. Every active-to-active bank-face pairing carries its designated
   red corner to the designated red corner and carries the two
   blue corner germs, including their physical sector edge, to
   the corresponding blue germs on the mate. These bank pairs
   have M compatible interval certificates. An exceptional
   role-changing interface must be fixed or separately charged;
   it is not automatically a compatible bank.
4. The actual bank rims are edge-simple, and a physical blue edge
   has multiplicity at most D in each initial row.

Under these hypotheses, the same relative reconstruction has size

    O(D^2 [h + sum_rows log(2+L_i)
                + sum_interfaces log(2+q_R)]).

In particular, if r+M+h=O(m) and total active length is
O(m polylog(g+1)), the stated bound has the same consequences
as the globally coloured formulation. This conditional statement
does not supply the missing cap-interface certificate in pooling.

Disjoint physical red and blue EDGE sets alone do not imply item
3. A face with roles R,R,B can be paired to one with roles R,B,B
so that its red core maps to a mixed edge and the other face's
blue edge also maps to a mixed edge. No red core then equals a
blue sector edge, but the role map is still wrong. The face table,
not the endpoint names, must rule this out.

## Why the proof is unchanged under these hypotheses

The random choices are made on physical blue edges and their two
endpoint germs. Item 3 transports these choices through a matched
bank, independently of any colour assigned to the underlying true
vertex elsewhere. Item 2 transports the two-red continuation.
Consequently a matched stack has the same parameter join P*I,
with consistent red and blue occurrences, used by the original
relative-ball exchange. Edge-simple banks exclude a one-port
fold. All additional identifications of boundary occurrences are
restored by the old exterior face maps after that exchange.

For a closed stack, the two distinct physical blue edges prevent
reversal of I. Every face containing its internal middle blue
corner is paired inside the stack with that role preserved. In
a manifold vertex link this is a whole connected component of
the link. Therefore that internal corner cannot also have a red
occurrence, or any other occurrence, in the retained exterior:
such an occurrence would require a second link component. This
justifies the helper-free closed-stack replacement even though
true vertex roles are not globally prescribed.

For a path stack, all original boundary occurrences are retained
by the three helpers. Its new blue shortcut is an interior
physical edge of the parameter replacement. It cannot acquire an
identification with an old exterior red core merely because their
true endpoint names agree. The new helper core is also a distinct
interior edge. The active cells keep their old red core edges,
and the replacement bank maps still preserve the local roles.

The physical-word expansion proving the multiplicity bound uses
only the blue edge identities and their transported endpoint
germs. The bank recurrence and the one-certificate-per-original-
interface argument likewise use the explicit role-preserving
face maps, not a colour on every occurrence of a true vertex.
Thus every step of the shared-turn and individual-lifetime proofs
continues to apply with the displayed hypotheses.
