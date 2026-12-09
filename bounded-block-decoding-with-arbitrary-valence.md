# Raw block certificates can be decoded without a valence bound

Fix a numbered paired-port chart with \(2g\) nonempty spots and \(n\) ports. Supply \(s\) generator pairs as seeds. Suppose the other generators partition into ordered blocks \(B_j\), of sizes \(b_j\), with \(b_j\) distinct witness relators per block. After seed deletion their **raw words** must use only \(B_1\cup\cdots\cup B_j\), and their exponent matrix on \(B_j\) must be nonsingular over a field. Fields may differ between blocks. Numerical zeros in a triangular matrix are not enough: even or cancelling visits to later generators still count as raw visits.

Put \(P=\sum_j b_j\log(b_j+1)\). The number of completions admitting this certificate is at most
\[
                 \exp(O(n+P))(s+1)^s.
\]
If all \(b_j\le K\), one may use \(C^n(2K)^{g-s}(s+1)^s\). There is no valence bound. Blocks, witness assignments, fields and elimination orders are not transmitted.

**Rank and turn components.** A potential \(p\) constant on each component of the turn graph of a selected raw relator family gives the character \(a\mapsto p(a^+)-p(a^-)\). It vanishes on every selected word by telescoping around its turns. If the exponent vectors span every generator coordinate, these differences vanish for every potential. A component indicator then shows that both spots of every true pair lie in the same turn component. This works over any field.

**Marks at creation.** Preinstall the seeds. Their spot mask costs \(2^{2g}\), their pairing at most \((2s-1)!!\), and all shifts exponentially in \(n\). Replace paths through installed crossings by turns between outstanding ports. Give each initial or newly created turn one bit. On the intended execution mark it exactly when its original relator is a witness for block \(B_j\) and both endpoint spots belong to \(B_j\). Each turn has a unique original circuit as provenance; erasing letters preserves it. The decoder needs the bits, not the provenance. All marked edges stay inside single blocks.

Only \(O(n)\) turns are created: each new endpoint path traverses a removed port, these paths have disjoint interiors, and at most \(n\) ports are removed altogether. This holds for unbounded valence and simultaneous installation of many pairs. Supply new mark bits in the order of the physically named endpoints.

**Queue.** Queue each newly formed nonempty even-sized marked component in deterministic physical order. In the bounded-block version ignore sizes greater than \(2K\). An answer bit says whether its spot set is closed under the true mating. On yes, supply its internal matching and reversing shifts, install every pair in it, and mark the new turns. A no remains valid for that same spot set, because true partners do not change.

An installation deletes a whole component of the marked graph, with no old marked edge to any other component. All other changes are additions of marked edges. Thus only \(O(n)\) components are formed or changed. Drop duplicates and obsolete entries; the queue answers cost \(O(n)\) bits.

**Termination.** If any variable remains, take the first original block with remaining variables. Earlier blocks have all been erased. Its projected witnesses now use only its remaining variables. Restricting the rows of its nonsingular diagonal matrix leaves independent rows, so they still span all those coordinates. Every turn of these witnesses has been marked at its creation. The potential argument places each true mate in the same marked component. Extra marks remain inside the block. These components are closed under the true mating and have at most \(2b_j\) spots, so a valid queue candidate remains. Arbitrary true off-order installations only restrict additional rows and do not invalidate the argument.

**Cost.** A component with \(2u\) spots has at most \((2u-1)!!\le(2K)^u\) internal matchings. Every spot is retired once, so the product of all phase choices is exponential in \(n\). With variable block sizes the sum of \(u\log(u+1)\) within block \(j\) is at most \(b_j\log(b_j+1)\). All marks, answers, phases and seed-position masks cost \(\exp(O(n))\); internal matchings cost \(\exp(O(P))\); seed pairing gives the remaining factor. A record recovers all original mates and port maps. It may also decode uncertified completions, which only enlarges the upper bound.

For the [second corner chart](iterated-corner-potential-pairings.md), the initial physical records cost exponentially and \(n\le12(N+1)\). Original triangulations therefore have bound \(\exp(O(N+P))(s+1)^s\) under this certificate. No cancellation-distance budget is charged.

This is a counting decoder. Homological witnesses do not certify group-preserving deletions. It complements the [bounded-degree numerical block decoder](signed-port-count.md): the present proof permits arbitrary valence but requires raw support triangularity; that earlier proof permits algebraic cancellations in its zero blocks. Coverage of all spheres by \(P+s\log(s+1)=O(N)\) certificates remains open.

Independent audit: root, recognition and literature, 5 December 2026.
