# Realizing presentations with at most three occurrences per generator

Let \(P\) be a list of cyclic signed words. Count occurrences with multiplicity before free reduction. Suppose that every generator occurs at most three times in the entire list. There is an exact binary linear system for realizing the displayed words as a simultaneous disjoint attaching system on the boundary of a handlebody with the displayed generators as its meridian-dual basis. A solution constructs a compact orientable manifold with presentation \(P\). If the group is trivial, its spherical boundary components can be capped to obtain \(S^3\). This supplies the realization test for an algebraic lower-bound construction. Such a construction must also count what the triangulation retains.

## The rotation test

Use one vertex for each signed generator \(x^+\) and \(x^-\). For each consecutive pair of signed occurrences \(a,b\) add the edge from \(-a\) to \(b\), including the last-to-first pair in each row. The two germs of each occurrence provide a prescribed bijection from the incident darts at \(x^+\) to the darts at \(x^-\). Treat different occurrences and parallel edges separately.

Choose an arbitrary cyclic order of the occurrences at every positive vertex and its reverse at the negative vertex. Every allowable pair of orders is obtained by reversing both vertices for some subset of the generators of degree three. Write \(t_x\) for this bit. Degree one and degree two require no bit.

A plane realization of the resulting ribbon graph gives the attaching system. Cut small disks out of a sphere surrounding its vertices. The edges now give disjoint arcs on the punctured sphere. Attach a tube for each generator between its two disk boundaries. The opposite cyclic orders let the strands in the tube join corresponding occurrences disjointly. The closed curves are precisely the input rows. Attach their 2-handles to the handlebody. Conversely, cutting such an attaching system along the displayed meridian disks gives the required plane ribbon graph, with the two cyclic orders opposite under its occurrence bijection. The test concerns a realization with the given words and basis, including the prescribed order and multiplicity of visits. Isolated unused generators can be added as separate handles.

## Equations

Choose a spanning forest of the literal graph and its fundamental cycles \(C_i\), one for each edge outside the forest. At the initial cyclic orders let \(J_{ij}\) be the mod-two intersection number of \(C_i,C_j\) in the oriented ribbon surface. Contracting the forest produces one bouquet per nontrivial component. Its chord endpoints alternate exactly when \(J_{ij}=1\).

For a cubic literal vertex \(v\), put \(D_{ij}(v)=1\) if \(C_i,C_j\) use two different nonempty pairs of halfedges at \(v\), and put it equal to zero otherwise. The exact test is
\[
 J_{ij}+\sum_{x}t_x\bigl(D_{ij}(x^+)+D_{ij}(x^-)\bigr)=0
 \quad\text{in }\mathbb F_2,\qquad i<j.
\]

To verify the update, draw parallel displaced copies of the cycles on every shared band. The two copies can be taken to use a fixed order on each side of that band before and after a vertex reversal. In the vertex disk the intersection of their two joining arcs is the alternation parity of their four ends. Reversing the three blocks in the vertex order while preserving the internal order in every block has the effect of reversing the whole circle followed by reversing each block. Reversing the whole circle preserves alternation. Reversing a block containing both ends of one shared halfedge toggles alternation for that pair. Two different nonempty pairs of halfedges at a cubic vertex share one halfedge, and two equal pairs share two. This gives exactly \(D_{ij}(v)\). Contributions from the changed disks add. The formula also applies to a cycle using both halfedges of a loop at one vertex.

The \(C_i\) form a homology basis in each ribbon surface. Its mod-two intersection form has rank twice its genus. Thus the displayed equations are necessary and sufficient for all components to be planar. They give actual rotations by back substitution. The construction uses a number of cells linear in the total word length. In a planar realization, triangulate the punctured sphere along the given arcs, carry the strands over their tubes, and triangulate the 2-handles along their boundary subdivisions.

The checker computes the initial interlacements, the paired vertex corrections and a solution. It verifies every solution by direct Euler characteristic and compares the answer with all allowed rotations on 360 seeded examples, including 43 with no plane choice. [Implementation and checks](verify_cubic_presentation_link_rotations.py)
