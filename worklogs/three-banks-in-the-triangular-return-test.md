# Three banks in the triangular return test

Use the [cut bound for triangular Schreier returns](cancellation-of-matching-entropy-across-a-whitehead-cut.md#simultaneous-matches-between-several-banks). Partition the poles of the fixed cubic turn graph into three banks \(A,B,C\). Fix all pairs internal to each bank, the destination bank of every remaining pole, and its port permutation. There are \(m\) pairs between banks and \(t\) turn edges between banks. Count completions whose alternating circuits all read triangles and whose presented group has rational first Betti number at most \(b\).

A triangle containing a turn edge between banks is exceptional. Fix the mask of the ports of crossing pairs used in exceptional triangles. In a valid completion at most \(6t\) of the \(6m\) ports are marked. At an unmarked port, trace turn edges through the known internal pairs in its bank to the next crossing pole. When both endpoints have the same destination bank, their two crossings form an ordinary two-bank identification. For a bank pair \(XY\), let \(c_{XY}\) count the connected components of these identifications on the \(X\) shore, including isolated crossing poles. For any valid mask the count agrees on the \(Y\) shore.

**Bound.** Put \(M=\max(1,m)\). For the specified mask the number of completions is at most
\[
 M^{\min(c_{AB},c_{BC},c_{CA})+b+t}.
\]
To omit the mask, sum this bound over the admissible masks. There are at most \(\sum_{j=0}^{\min(6t,6m)}\binom{6m}{j}\) of them. The exponent is independent of the number of good triangles using all three banks.

**Proof.** Choose a type with the fewest classes, say \(AB\). Specify the mate of one pole in each of its \(c_{AB}\) classes. Following the two copies of an ordinary identification with the prescribed port permutations forces the mate at its other end. Thus there are at most \(M^{c_{AB}}\) registrations of this type. Fix one and count its preimages among full completions.

On the remaining crossing poles in \(A\) and \(B\), all destined for \(C\), form a graph \(D\) with numbered incidences. Keep the ordinary \(AC\) and \(BC\) identification edges on these shores. For every installed \(AB\) pair, start at corresponding unmarked ports in \(A\) and \(B\) and trace within the two banks. If the traces end at poles destined for \(C\), join those endpoints in \(D\), retaining their end port numbers. Each good three-bank triangle supplies exactly one such edge. At \(C\) the within-bank traces on its unmarked crossing ports give a second numbered graph. In any completion the remaining mate map identifies these two graphs with the prescribed port transfers: the trace in \(C\) is precisely the third part of each three-bank circuit, or the other part of an ordinary circuit. Hence one image choice per component of \(D\) propagates all remaining mates, including in the presence of parallel edges or loops.

Let \(d\) be the number of these components. In the presented group set all internal and \(AB\) generators equal to one. Orient all remaining generators towards \(C\). In the rational abelianization every good nonempty row now identifies exactly the two generators joined by its edge of \(D\): the two crossings enter and leave \(C\) in opposite directions. Before imposing the exceptional rows, the quotient therefore has dimension exactly \(d\). At most \(t\) exceptional rows remain. The result is a quotient of the original abelianization, so \(d-t\le b\). There are at most \(M^{b+t}\) preimages of the chosen \(AB\) registration. Multiplication gives the bound.

For example, when \(b,t\) are bounded and \(m\ge2\), \(\min c_{XY}=O(m/\log m)\) suffices for an exponential number of registrations for the fixed data. This permits a linear number of three-bank triangles.
