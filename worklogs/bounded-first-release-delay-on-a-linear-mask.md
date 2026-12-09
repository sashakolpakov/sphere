# A linear clock mask can have uniformly bounded first-release delay

Use the fixed clean/dirty word program and its Gaussian-counted query forests. Write B=2^h, n=Bh and Q=Theta(n) for the total clean data queries. There are O(B) temporal nodes. Suppose q>=c n selected queries have distinct fixed parents; the parents need not occupy any prescribed packet parity in a given program.

At a clean parent node number its packets 0,...,m-1. Either semantic half of packet i becomes arm i in its corresponding dirty child. A dirty transition sends arm index i to floor(i/2), in child given by its low binary bit. Child zero continues dirty and child one is clean. Hence for i>0 the first release occurs after nu_2(i) zero-child transitions and then one one-child transition. The choice between the two semantic halves at the parent does not change this index calculation. Index zero and exhausted open ends are separately identifiable exceptions.

At one clean node the number of parent queries with nu_2(i)>=K, including the zero-index exception, is at most m/2^K+1. Summing over ALL clean query events gives

    number of such parents <= Q/2^K + O(B).

This bound holds for each individual program, before any fixed sparse mask is considered. Choose a constant K depending only on c, so the first term is less than q/4. For sufficiently large h the O(B) term is also less than q/4. Therefore every selected linear-size parent mask contains at least q/2 parents whose first dirty-to-clean release uses at most K transitions. In particular the geometry need not handle an unbounded preparatory delay on every retained selected clock.

## Fixing the surviving mask without losing the entropy margin

Start with the subfamily having fixed complementary depths and at least h^q exp(-C n) distinct selected clock records. For each program choose a q'=floor(q/2) subset of its bounded-delay parents. There are at most 2^q possible subsets. Pigeonhole one subset, retaining at least h^q exp(-C' n) full selected records. Fix the depths of the other q-q' queries, at a cost at most h^(q-q'). The resulting fixed subset has at least

    h^(q') exp(-C' n)

distinct clocks, fixed complementary depths, and the same constant K bound for every surviving program. This argument permits the parent packet indices and their residues to depend on the program. It assumes no probabilistic independence between those residues and the leaf clocks.

The reduced geometry must cover all finitely many relevant endpoint roles and index residues modulo 2^(K+1); restricting to just a single successful residue has not been justified. Ordinary semantic routing must be retained. A module using O_K(1) cells per selected report and an exp(O_K(n)) inverse is affordable because K is fixed. The tag still has to survive the possibly much longer time from first release until its own query, and any further guard contacts require their separate custody or bounded-contact argument.

The scheduling observation was supplied by the clock agent. Root independently checked the arm-index recursion, the global divisibility bound and the fixed-mask entropy calculation above. No source geometry or record pairing is asserted by this lemma.
