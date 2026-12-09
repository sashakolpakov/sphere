**The protected-copy proposal supports a local write, but I cannot prove the scalable protocol.** The unresolved step is preserving or rebuilding the *actual vertical curtains* after repeated writes. Fixing the bottom disk preserves interior source feet; it does not preserve the incidence structure needed for later cuts.

I read both requested notes. No files were edited and no census was run.

**What the protected copy establishes locally.** Suppose \(D\) is a triangulated disk, its product is embedded as stated, and all gluings have compatible triangulations. Then
\[
B'=(D\times I)\cup_D(b*D)
\]
is a PL ball, with boundary
\[
D'\ \cup\ (C\times I)\ \cup\ (b*C).
\]
An orientation-preserving half-turn of \(C\) extends over the annulus to the identity on its inner boundary, and hence gives the proposed boundary homeomorphism fixing \(D'\).

This establishes topological legality. It does **not** establish a bounded-cost simplicial mutation. For a chosen local model, one can triangulate the domain and image annuli to make the map simplicial. Both sides of the cut must then be made compatible with these meshes, including their incident tetrahedra. Constant annulus complexity alone does not bound that three-dimensional cost uniformly over successive states.

If \(w_i\) lies strictly inside the top disk \(D\), then it is an interior vertex of \(B'\). Its tether \(w_iw_i'\) can survive unchanged, with \(w_i'\) fixed. Meanwhile, boundary regluing changes the endpoints of the interior paths:
\[
U-w_i-V \quad\longmapsto\quad d-w_i-c.
\]
Thus the proposal genuinely separates endpoint reassignment from preservation of the source foot for one write.

**The vertical-edge trace exposes the renewal problem.** Write
\[
e_U=UU',\qquad e_V=VV'
\]
for the old vertical edge occurrences on the curtain. Cutting duplicates their boundary occurrences. On the moving boundary, the annular map \(h\) takes them to arcs
\[
h(e_U):d\longrightarrow U',
\qquad
h(e_V):c\longrightarrow V'.
\]
These may require subdivision into edge paths. They are not the old verticals \(dd'\) and \(cc'\). On the untouched side, the old occurrences still run from \(U\) to \(U'\) and from \(V\) to \(V'\).

The change concerns entire sectors of tetrahedron germs, not just edge names. At an interior point of \(e_U\), the old curtain cuts the circular edge link into moving and untouched intervals. After regluing:

- The untouched interval remains attached along \(e_U\).
- The moving interval is attached along \(h(e_U)\).
- The moving germs newly attached along \(e_U\) come from \(h^{-1}(e_U)\), in a mesh where this expression is simplicial.

In particular, the new star of \(e_U\) is generally not its old star. The same applies at \(e_V\).

This is precisely where crossing source/target intervals matter. Their curtains use different ports in those shared high-valence edge links. After the first write, a later curtain that formerly used both kinds of sectors cannot simply retain its old vertical edge and its old faces. Some of its required germs have moved to arcs with different upper endpoints. **A short upper cycle does not specify an existing curtain down to its old protected boundary.**

This trace does not prove that no replacement curtain exists. It proves that the original product chart is not an invariant supplied by the construction.

**Nested cancellation does not resolve that trace automatically.** Even granting a compatible transported inner cut, the familiar decomposition into outside, donor, and tail can give the regional endpoint action
\[
O:\mathrm{id},\qquad D:\tau,\qquad T:\mathrm{id}.
\]
That restores corridor endpoint names while preserving reassigned donor data.

But a later curtain can traverse the interfaces of these regions. To prove restoration of that curtain, one must also identify its face occurrences and show that their edge-link ports reconnect correctly. The regional permutation formula contains no such assertion.

The earlier note already exhibits the distinction: corridor labels recover while target edge occurrences undergo a band transfer. Here the protected bottom adds persistent feet, but does not by itself undo the corresponding reassignment of annular edge-star sectors.

**When an overlay really is required.** There are two different geometric requirements:

1. Preserve the original protected-coordinate curtains, or their specified transported traces, so future writes and the decoder can use them.
2. Merely find some new embedded curtain with the desired upper and lower boundaries.

The first requirement can force a common subdivision. If an old required trace and a new required seam run across the same boundary faces, both must become subcomplexes of a compatible mesh. Every *distinct transverse intersection* of those traces on that boundary needs a subdivision vertex. For \(K\) such intersection points, the resulting triangulation has an \(\Omega(K)\) size requirement. With a bounded number of arcs in each original face and ordinary transverse crossings, the surface overlay can be triangulated using \(O(F+K)\) triangles, where \(F\) also counts the input subdivision complexity.

That is only the surface account. Extending it into the incident three-dimensional triangulations is an additional charge. In particular, subdividing a shared edge affects all tetrahedron occurrences incident with that edge; its high valence cannot be ignored.

Two qualifications are essential:

- Sharing a vertical edge is not itself a collection of transverse intersections and does not establish a growing lower bound.
- Allowing arbitrary new curtains removes the immediate obligation to overlay old geometric traces. It replaces it with an unproved renewal lemma: construct those curtains, keep them compatible with the actual triangulation and source record, and bound their cost.

Thus the requirement forcing an overlay is **simultaneous retention of specified old traces and new cut boundaries in one mesh**, not merely fixation of \(D'\). I do not have a proof that every possible renewal strategy incurs \(\Omega(\log q)\) cost per write.

**The protected source order could give a valid decoder, conditionally.** Suppose the final triangulation actually contains:

- A marked source-order path or cycle through the protected feet;
- Identifiable tethers from those feet to the data vertices;
- Identifiable data paths whose endpoint incidences recover target classes.

Then the terminal table can recover an ordered sequence of target classes without receiving the mutation history. If these structures are selected using a fixed finite palette on simplex or flag occurrences, forgetting the marks has at most \(\exp(O(N))\) multiplicity, with an absolute constant. Naming the \(q\) classes separately can contribute a \(q!\) factor, which is harmless when \(q\) is fixed before taking \(s\to\infty\).

This requires the paths and tethers to remain actual subcomplexes. Abstractly persistent curves, arbitrary normal coordinates, or an externally supplied ordering do not establish the same multiplicity bound.

Consequently, a sufficient missing lemma would assert that **after every permitted write**, the resulting triangulation contains the next required curtains and the recoverable source structure, with total size
\[
N_s\le B(q)+A(q)s,\qquad A(q)=o(\log q),
\]
uniformly over all word prefixes, while realizing at least \(\exp(c\,s\log q)\) distinct terminal records for an absolute \(c>0\).

An arbitrarily large finite \(B(q)\) can pay for all initial address meshes and collars. It cannot absorb an unbounded sequence of state-dependent repairs unless those repairs have the required amortized bound.

The present candidate therefore has a valid local topological mechanism and a plausible conditional readout. **Reusable curtains with a sublogarithmic amortized tetrahedron cost remain unproved.** The edge-germ trace identifies the missing obligation, but does not constitute a no-go theorem for a stronger construction.