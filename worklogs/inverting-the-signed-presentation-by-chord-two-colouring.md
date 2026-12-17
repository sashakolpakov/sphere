# Which signed presentations come from a plane edge pairing?

There is a quadratic-time inverse to the [half presentation](pairing-the-edges-of-one-plane-map-in-the-universal-commutator-sum.md). Start with nonempty cyclic rows of ordered pairs of signed letters. Each of \(m\) variable names occurs twice in the first positions and twice in the second positions altogether. Keep the raw words, including repetitions and cancellations. The inverse finds a realizing plane map and edge pairing when one exists and gives the exact number of predecessor assignments on the marked occurrences.

### One switch per generator

Index the \(2m\) factor occurrences by \(t\). Write their signed letters as \((a_t,b_t)\), and let \(k(t)\) be the next factor of its row. Give \(t\) two darts \(t^0,t^1\) interchanged by \(h\), with literal labels \(-a_t,a_t\), respectively. Across the two occurrences of each first-position variable, the edge reversal \(c\) pairs darts of equal literal label. For every target \(t\) choose \(p_t\) in a source pair of the same variable as \(b_t\), selecting the dart of label \(b_t\). Use the two source pairs of that variable bijectively for its two targets. Define
\[
                A p_t=t^0,\qquad A h p_t=k(t)^1 .
\]
These assignments are permutations. They make \(hAhA^{-1}(t^0)=k(t)^0\) and give the prescribed factor at \(t^0\). Every realization with these named source occurrences and selected cycles has exactly this form. There are two bijections per name. Switching the choice for a name replaces \(A\) by \(A\) composed on the right with the two edge transpositions of \(c\) at that name.

### One signed graph tests all the switches

Use any initial assignment with rotation \(A_0\). Connected components are invariant: in the presence of the \(c\)-arrow one can follow the new rotation from the appropriate end of an edge to follow any old arrow, and conversely. In the connected case take a spanning tree \(T\) of the underlying graph. Write \(c_S\) for the product of the edge transpositions in an edge subset \(S\). The rotation \(B=A_0c_T\) is one cycle: it follows the boundary of a thickened spanning tree with the remaining dart ends marked. Put the \(2m\) chords of \(c\) on this circle. For each variable \(i\) let \(p_i\) be its switch bit, and give its two chords the colours \(y_e=p_i\oplus{\bf1}_{e\in T}\).

The new rotation is \(B c_{\{e:y_e=1\}}\). It is planar exactly when **every interlacing pair of chords has different colours**. Indeed the vertex and face counts are the numbers of cycles of \(B c_S\) and \(B c_{S^c}\) for \(S=\{e:y_e=1\}\). Inserting \(|S|\) transpositions into a circle produces at most \(1+|S|\) cycles, with equality precisely if the chords in \(S\) do not interlace. For interlacing chords insert those two first: the first splits the circle and the second merges it. For a noncrossing family every chord splits a boundary cycle by induction on innermost chords. Planarity requires the two maxima to be attained. This is the orientable bouquet partial-dual criterion with one shared switch per quartet. [Yan and Jin, partial-dual polynomials and signed intersection graphs](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/partialdual-polynomials-and-signed-intersection-graphs/D49EF2638B6ABDCF47519FA15196024D)

Each interlacing \(e,f\) thus imposes \(p_{i(e)}\oplus p_{i(f)}=1\oplus{\bf1}_{e\in T}\oplus{\bf1}_{f\in T}\). Propagate the equations on the \(m\) variable names. An inconsistent equation rules out the template. Otherwise there are exactly \(2^b\) marked assignments where \(b\) counts components including isolated names. One bit vector returns \(A,c,h\) explicitly. The crossing pairs can be listed in \(O(m^2)\) time and space.

### Counting unlabelled inputs

Quotient templates by renaming and inverting variables, permuting rows, and cyclically choosing their origins in factor positions. At a given pairing, selecting one of the two cycles in each alternating circuit and choosing each variable's positive edge cost at most \(2^{3m}\) in total. Conversely each unlabelled template has at most \(2^m\) unlabelled lifts, by fixing one named representative before running the test. Thus superexponential sphere growth is equivalent to superexponential growth of unlabelled templates that pass the signed graph test and present \(C_2\). One may require rows of at most two factors by the bounded universal transfer. Numerical order introduced in constructing a template must be recoverable or separately charged.

[Reconstruction](invert_plane_pairing_presentation.py) · [Direct checks](verify_inverse_plane_pairing_presentation.py)

The checker recovered a plane lift on every pairing of every map through six edges. At six edges the 248,520 inputs supplied 165,070 distinct named templates in the checker’s conventions. For each distinct template it compares the predicted multiplicity with all predecessor assignments and checks the individual signed letters, row successors and medial edges. It also tests 1,000 independently generated templates with one through eight variables, including 738 with no plane realization.
