# Four independent permutations and one maximal cycle count

A sphere on a single alternating polygon gives a family of genuine sphere registrations obtained by completing four matchings at once. Both of the matchings defining the rim can vary. Within the family, a scalar statistic on the four permutations has an explicitly known maximum. **Every full-rim maximizer is a sphere.** This extends the [two-permutation completion](two-independent-matching-completions-of-a-signed-return-table.md) with its second rim matching no longer fixed.

## Fixed data and the completions

Take separately named sets of \(k\) rows and \(k\) columns with four bijections \(p_0,p_1,p_2,p_3\), and let \(P_j\) denote their zero-one matrices. Retain the signed integer matrix
\[
                         M=P_1+P_2-P_0-P_3.
\]
For a row \(i\) let \(m_i\) be the sum of its positive entries. It equals the total magnitude of its negative entries and is zero, one or two. At a row with \(m_i=2\) keep also the ordered assignments of its positive contributions to 1,2 and of its negative contributions to 0,3. This finite choice freezes that row, even when two entries of the same sign coincide.

At each row and at each column assign the uncancelled units of \(M\) to their signed colours. The two endpoints at each nonzero matrix entry must agree on those colours. Pair its remaining positive colours locally with its remaining negative colours. Each such pair specifies one of the four types \(10,13,20,23\). For each type pair its row occurrences bijectively to its column occurrences, discarding masks with unequal counts. The assignments in a fixed mask are precisely four independent bijections. Multiple pairs at one matrix entry are allowed. They contribute zero to \(M\). The prescriptions use at most a constant number of bits per row and column. Every completion is obtained this way: at each actual matrix entry cancel opposite-coloured units in pairs, assigning any surplus units their actual colours. The masks can overlap, while within a mask the resulting bijections are recoverable. In particular a row with \(m_i=0\) can participate in two independent permutations.

## The maximum and its multiplicity

Work on the columns, putting
\[
 a=p_1p_0^{-1},\quad b=p_2p_3^{-1},\qquad
 Q=p_2p_0^{-1},\quad d=p_1p_3^{-1},\qquad r=p_3p_0^{-1}.
\]
These satisfy \(d=ar^{-1}, b=Qr^{-1}\). Use the [alternating-polygon registration](positive-rim-shuffles-in-imprimitive-sphere-actions.md) determined by these data. We require \(c(r)=1\), where \(c\) counts cycles including singletons. Define
\[
      E=c(a)+c(b)+c(ba)+c(Q)+c(d)+c(dQ).
\]
Suppose the fixed \(M\) and the ordered frozen rows have one spherical completion with full rim, and write \(E_0\) for its value. Then every full-rim completion satisfies \(E\le E_0\), with equality exactly for spheres. This holds across all choices of the row and column masks that respect the ordered frozen rows. It does not require a sequence of intermediate full rims.

Indeed the presentation obtained by identifying all incidence vertices has one symbol \(x_j\) per column, with cyclic relator
\[
                     x_{p_1i}x_{p_0i}^{-1}x_{p_2i}x_{p_3i}^{-1}.
\]
For \(m_i=2\) the whole word is prescribed. For \(m_i=1\) an equal positive and negative letter cancels cyclically, leaving \(x_sx_t^{-1}\) up to cyclic rotation, where \(s,t\) are the positive and negative sites in that matrix row. At \(m_i=0\) the word freely reduces cyclically to the identity, since the signs alternate and the positive and negative multisets agree. Thus the entire group presentation up to normal equivalence is constant.

Let \(v\) be the total number of red \((a,b)\) and blue \((Q,d)\) components and \(g\) the sum of their orientable map genera. Their two Euler formulas give \(E=2k+2v-2g\). For a full rim the incidence complex is connected. Identifying its vertices adds a free factor of rank \(v-1\) to the fundamental group of the complex. On the original sphere the identified group is therefore free of rank \(v_0-1\), where \(E_0=2k+2v_0\). On every completion its component group is a subgroup of this free group and \(v\le v_0\). Equality of \(E,E_0\) implies both \(g=0\) and \(v=v_0\). The component group is then free with trivial abelianization and hence trivial. The native return criterion gives the sphere. Conversely a spherical outcome has planar components and a trivial group, so \(E=E_0\).

## Computing the target without a spherical seed

The abelian relation matrix of the group on column symbols is exactly \(M\). Put \(h=k-\operatorname{rank}_{\mathbb Q}M\). For every full-rim completion,
\[
                           E\le 2k+2h+2 .
\]
Indeed the free summand on vertex identifications gives \(v-1\le h\), regardless of freeness. If the group prescribed by the ordered frozen rows and the signed matrix is free, it is \(F_h\). The same rank argument then proves that **every full-rim** completion is spherical exactly when it attains the displayed bound. No initial sphere is required. Conversely, if the prescribed group is not free, no full-rim completion can give a sphere. This last assertion follows because a sphere would make it the vertex-identification free group.

In particular if all \(m_i\le1\), the group is automatically free. Form a graph on the columns with one edge from the negative to the positive site in every nonzero row. Then \(h\) is its number of components, including isolated columns. Each such edge identifies two parallel incidence edges: its freely shortened word is a closed path of length two in the red-blue incidence graph. Identify these edges throughout the incidence graph, leaving one edge per connected component of the column graph. On planar marginals the remaining quotient is the graph group of this resulting bipartite graph, so at full rim the tree criterion is equivalent to the maximal cycle count. More generally a certificate eliminating frozen relators by free substitutions and redundant rows also certifies that the signed-matrix target is exact.

To count *unmarked* objects, work in one mask including the signed and frozen data. Let \(G\) be its simultaneous automorphism group on the row and column sets, preserving all named colours, mask assignments and incidences. If \(Z\) named completions have \(c(r)=1\) and \(E=E_0\), there are at least \(Z/|G|\) orbits with that mask. Given the four coloured bijections, there are only \(C^k\) readings of the masks for an absolute \(C\): cancellation assignments at both endpoints have bounded size. Given a named original polygon table, choice of an odd-even polygon convention, a first site and the colour and shore names has at most polynomially many readings; the pair \(r,a,b\) determines the row-column equivalence class since one may normalize \(p_0=1\). Equivalently use the [fixed prime-block injection](a-fixed-short-return-in-full-two-block-wreath-actions.md) on \(k=6n\) sites, after identifying the rim with a standard named cycle. Each normalized named registration survives that injection with at most 48 unmarked readings. Consequently \(\log Z-\log|G|=\omega(k)\) on a sequence of masks suffices for a superexponential sphere lower bound. For the native-size argument the original polygon table uses \(4k\) tetrahedra and its fixed pair of alternating involutions has centralizer of size \(2k\). These costs do not depend on the number of different masks examined.

The [verifier](verify_four_permutation_completions.py) groups full-rim inputs by signed matrix and ordered frozen rows and compares the maximizing criterion in every sphere-containing group against direct three-sphere recognition.
