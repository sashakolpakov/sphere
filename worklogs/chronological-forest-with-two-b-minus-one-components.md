# The complete chronological forest has only 2B-1 components

This is a combinatorial statement about the separated independent-leaf
word of height h. It identifies a stronger possible geometric baseline;
zero-weight identifications still need their actual material move.

Put B=2^h. The word has (2h+2)B original-leaf entries and hB cap entries,
so n=(3h+2)B. In every original leaf, the h designated gaps are disjoint
adjacent pairs, and the remaining h+1 rank-adjacent pairs are intact
native chunk edges. Every cap has a permanent chronological triple
l_i,c_i,r_i with l_i and r_i original-leaf entries. These hB triples
are disjoint in their original-entry endpoints.

Let F_leaf contain ALL intact native chunk edges and ALL direct pairs
l_i--r_i. This is the full combinatorial set, including pairs whose
corresponding actual paid transfer has weight zero. Delete the caps
from the full chronological word. Every F_leaf edge joins consecutive
entries of the resulting linear word. Hence F_leaf is a forest. Its
two edge types are distinct because the chunk edge lies inside one
original leaf and a cap pair joins the two different child subtrees.

There are (h+1)B+hB=(2h+1)B such edges on (2h+2)B vertices. Therefore
F_leaf has exactly B components. They are precisely the increasing
runs of the leaf-only chronological word: direct increasing adjacency
is either an unchanged native chunk pair or the two sides of a deleted
cap. Every other adjacency is an inherited right-to-left descent.
Equivalently, the interleaving construction preserves this description
inductively, and the hB permanent cap triples prevent adjacent caps
from creating an additional type of gap upon deletion.

On the cap vertices include every within-band rank-chain edge. There
is one nonempty cap band at each of the B-1 internal construction
nodes. The resulting cap forest therefore has B-1 components, and is
disjoint from F_leaf. The complete baseline F_0 has exactly

    2B-1 components,

with 3hB+1 edges on n vertices. Every prefix of its chronological
identifications joins distinct components, since the full graph is
a forest.

## Scope for the sphere construction

The [constant-cost external-wrapper policy](cap-band-conservation-and-the-upper-cycle-tail.md)
already implements the occupied compatible subset, including occupied
cap-rank and intact-chunk requests. An empty conceptual edge is not
automatically a permissible vertex merger in the actual triangulation.
One possible extension is to retain an empty far owner page, or an
empty temporary l_i wrapper through the single c_i-to-r_i interval,
then apply the same local move. Such helpers must have actual faces,
remain outside every intervening query path, and preserve native
readout. Until this is supplied, 2B-1 is the component count of the
COMPLETE combinatorial forest, not a proved count of true owner
classes in the output.

Even a realized small quotient would not itself bound the remaining
weighted loops or produce a superexponential sphere count. It would
give a precise starting point for a new compression argument. In
particular arbitrary cap-to-leaf identifications during the temporary
wrapper interval are not justified by the final component count.
