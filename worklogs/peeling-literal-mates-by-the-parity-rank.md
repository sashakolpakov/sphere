# Recovering literal mates from the parity rank

For the [signed plane-map presentations](inverting-the-signed-presentation-by-chord-two-colouring.md), let \(m\) be the number of generator names. In the cyclically reduced presentation, set aside any collection of rows. Suppose that after choosing \(e\) exceptional generator names, each remaining name has these properties.

1. Its total multiplicity in each set-aside row is even.
2. It occurs at most twice in total in all the other rows.

The successful pairings admitting such a certificate with \(e\le e_0\) number at most
\[
                      \exp(O(m))\,e_0!
\]
across unlabelled plane maps or on one fixed named map. The set-aside rows and exceptional names may depend on the individual template. The constants are absolute.

In particular this covers a direct centrality certificate in which every variable outside a marked stock spends two of its four occurrences conjugating a pair of marker words. For example, a row \(g_i U_i g_i^{-1}V_i\) can use different words in the marked generators for \(U_i,V_i\). Other rows can involve any number of remaining generators in any order. It also covers arbitrary systems of binary-invisible laws using two occurrences per variable, without requiring those laws to be commutators.

## A decoder for successive single occurrences

The degree-four plane Whitehead graph \(W\) records each cyclic succession \(u,v\) by an edge oriented from \(-u\) to \(v\). After free reduction its oriented edges are representable by edge-disjoint trails of \(W\) at \(O(m)\) bit cost. Retain the raw graph and this reduced list of edges. At the end \(v\) of any reduced oriented edge, record the index of the outgoing edge at \(-v\) that continues its relator. The degree at the other literal is at most four, even when its identity is initially unknown. Thus all continuation indices use \(O(m)\) bits. [Literal graph, smoothing and reconstruction](whitehead-graph-comparisons-in-the-symmetric-pairing-sum.md)

Suppose the actual rows admit some ordering in which each step uses a previously unused relator containing just one occurrence of a new name and otherwise only names whose mates are already known. Its order need not be encoded. For each such row, cut its cyclic succession at that new letter \(v\). Mark its first oriented edge, whose tail is \(-v\), and its final oriented edge, whose head is \(v\). These two marks agree for a one-letter row. Marks on different rows concern disjoint edge occurrences. From each pending first edge follow the stored continuations, stopping on its marked final edge or when a needed literal mate is unknown. In the former case pair the head of the final edge with the tail of the first edge. A scan never continues across the cut in an expansion row and never enters another row, since the continuations come from the true relators. The assumed order guarantees completion by repeated scans. A fixed traversal of the known graph can choose the order of pending scans. The first and final flags per edge cost \(O(m)\) bits. This bound applies also to a long row, with a bounded number of bits per occurrence in the sum over all rows.

## Why the scans suffice here

Mark the signed literal vertices of the exceptional names by a bitmap. When \(e>0\), listing their mates among these \(2e\) vertices costs at most \((2e-1)!!\le 2^e e!\) choices. For \(e=0\), instead name one initial generator pair at polynomial cost when \(m>0\). At a success \(P=C_2\) every generator maps to the odd class. Imposing that any one known generator is trivial consequently trivializes the entire group.

At an intermediate stage let \(U\) be the nonempty set of unresolved names. After killing the already known generators the abelianization modulo two is zero. The rows outside the set-aside collection must therefore span \(\mathbb F_2^U\); set-aside rows give zero by property 1. If every outside row involving an unresolved generator had at least two unresolved occurrences, the at least \(|U|\) rows of nonzero parity needed for rank would use at least \(2|U|\) occurrences. Property 2 permits at most \(2|U|\). Equality throughout would give exactly two unresolved occurrences on each contributing row, and every parity row would annihilate the nonzero all-ones vector on \(U\). Thus there is a row with just one unresolved occurrence. After that name is resolved, the chosen row has no unresolved occurrences and cannot be needed in a later step. Induction gives precisely the expansion certificate above.

Finally reconstruct the raw signed template once all literal mates are known, using bounded local port choices, and then choose one of its at most \(2^m\) reconstructions. A dart root handles passage to a fixed named connected map. All choices other than registering the initial exceptional mates cost exponentially in \(m\).
