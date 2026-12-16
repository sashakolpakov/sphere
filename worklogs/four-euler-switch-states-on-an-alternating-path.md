# Four return states with a prescribed Euler circuit

Fix one of the full-cycle transporters on \(p=2k+1\) darts. Its \(k\) paired vertices give a matching of visits to an Euler circuit. If these chords split into three noncrossing classes, the transporter yields a genuine sphere table on \(24p\) tetrahedra with decoding multiplicity \(\exp(O(p))\). Take the Euler state and one state switching each class. Each site changes in just one of the four states, so the four-state compatibility condition is automatic. In the free basis after the Euler row, the region boundaries for a noncrossing class kill every chord generator of that class by leaf elimination. This proves nonabelian triviality in the actual four-state table. [Full-cycle count and free basis](full-cycle-transporters-and-shifted-coset-matchings.md) · [Simultaneous native realization](four-compatible-binary-states-in-one-imprimitive-action.md)

A different four-state choice is to split the chords into red and blue sets \(R,B\) and to switch neither, just red, just blue, or both. For this rectangle the exact sphere test is that **neither colour crosses itself**. This holds for all degrees with the Euler state as the first corner.

## A binary matrix for arbitrary switch sets

Let \(A\) have entries in \(\mathbb F_2\), with \(A_{ef}=1\) when the two chords alternate in the Euler order and zero otherwise, including the diagonal. For the state switching \(S\), the span of its relator exponent vectors, expressed in the chord basis modulo two, is exactly

\[
K_S=\ker A[S,S]\ \subseteq\ \mathbb F_2^S\ \subseteq\ \mathbb F_2^k .
\]

Here is a direct way to see equality. Choose any union of state circuits, and put \(h_i=1\) on its circle darts, indexed by their starting positions, and zero elsewhere. At an unswitched position \(i\), \(h_{i-1}=h_i\). At the ends \(i,j\) of a switched chord \(e\), the new continuation requires \(h_{i-1}=h_j\) and \(h_{j-1}=h_i\). The parity \(v_e\) of the chord traversals by the union is \(h_{i-1}+h_{j-1}\), so it is the change in \(h\) at each of \(i\) and \(j\). Conversely, prescribe \(v_e\) at both ends and integrate around the circle, choosing either initial value. It returns to the initial value since each change occurs twice. The two continuation equalities at \(e\) hold exactly when the sum of all changes between its ends, inclusive, vanishes. Only the chords crossing \(e\) contribute an odd number of changes to this sum. This gives the displayed kernel. Every assignment of darts constant on the state circuits arises from their union, as required.

Consequently \(\sum_i K_{S_i}=\mathbb F_2^k\) is a necessary test on any collection of additional states. Its cost is binary linear algebra on the chord crossing matrix. For the rectangle it is also sufficient.

## Exactly what the fourth corner adds on a rectangle

Write \(V=V_R\oplus V_B\) for the two coordinate spaces and regard the symmetric matrix as a map \(A:V\to V^*\). The required span is

\[
V=K_R+K_B+\ker A .
\]

If this holds then \(\operatorname{im} A=A(K_R)+A(K_B)\). The first summand lies entirely in \(V_B^*\), the second entirely in \(V_R^*\). The image therefore splits along the two coordinate blocks. By symmetry \(\ker A\) is its annihilator, and splits along those blocks as well. But \(\ker A\cap V_R\subset K_R\) and \(\ker A\cap V_B\subset K_B\). The displayed span forces \(K_R=V_R\) and \(K_B=V_B\). Thus \(A[R,R]=A[B,B]=0\). Conversely in this case the red and blue state words already kill their generators nonabelianly by the region argument.

For any fixed number \(q\) of noncrossing classes there are at most \(q^{2k}4^k\) such diagrams on a circle rooted at its unmatched site. Record the colour at each of its \(2k\) matched positions. In each colour the matching is recovered from at most one opening/closing bit per endpoint. In particular the three-class construction gives a uniform positive region of the four-state sphere test, and the disjoint rectangle with a full corner cannot supply factorial multiplicity. The unrestricted four-state test allows overlapping switch sets and allows choices with no full corner. [Direct checks from the switch words](verify_full_cycle_coset_matchings.py)
