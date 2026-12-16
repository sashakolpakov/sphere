# Full cycles among the alternating-path transporters

Fix the alternating matchings on \(p=2k+1\) letters, with \(k\ge 1\),

\[
a=(1\,2)(3\,4)\cdots(2k-1\,2k),\qquad s=(2\,3)(4\,5)\cdots(2k\,2k+1).
\]

Among the \(2^k k!\) solutions to \(f s f^{-1}=a\), exactly \(2^{k-1}(k-1)!\) are full cycles. These are inequivalent even after simultaneous renaming of the three permutations \(a,s,f\). Thus imposing a single Euler circuit on this imprimitive construction costs exactly a factor \(2k\). The block system is the role system of the full action. The cycle \(f\) acts on the letters of a fibre. [Native transporter construction](three-role-transporters-and-incomparable-permutation-states.md)

Equivalently, fix a forward cycle \(P\) on \(2k+1\) positions. There are exactly that many matchings \(D\) with unmatched position zero for which \(D\) and \(P^{-1}DP\) together form one alternating path through all positions. Their proportion among all \((2k-1)!!\) matchings with that unmatched position is

\[
\frac{4^k}{2k\binom{2k}{k}}\sim\frac{\sqrt\pi}{2\sqrt{k}}.
\]

To pass from \(f\) to \(D\), read \(a\) in \(f\)-order starting at its unique fixed letter. In the reverse direction, the alternating path of \(D,P^{-1}DP\) has a unique isomorphism to the path of \(a,s\) preserving the two edge names. The unmatched position of \(D\) must map to the fixed letter of \(a\), after which the whole path is forced. Transporting \(P\) through this bijection recovers \(f\). The same path proves that the common centralizer of \(a,s\) is trivial.

## Counting the full cycles

Take uniform \(f\) on the transporter, a coset of the centralizer \(H=C_{S_p}(a)\). Let \(V\subset\mathbb R^p\) be the sum-zero permutation representation. If \(f\) has two or more cycles it fixes a nonzero vector in \(V\), whereas for a full cycle its characteristic polynomial on \(V\) is \(1+x+\cdots+x^{p-1}\). Consequently

\[
p\Pr(f\text{ full})=\mathbb E\det(I-f|_V)
=\sum_{j=0}^{p-1}(-1)^j\mathbb E\operatorname{tr}(f|_{\wedge^j V}).
\]

Averaging \(H\) in an exterior power projects onto its invariant vectors. Split \(V\) into the span of the \(k\) pair differences and a \(k\)-dimensional space \(U\) of vectors constant on each pair. Flipping one pair changes the sign of its difference, hence invariants of all flips in \(\wedge^j V\) lie in \(\wedge^j U\). A basis of \(U\) is given by the pair indicators minus twice the singleton indicator. Permuting the pairs permutes that basis. For \(j\ge 2\) a swap of two indices in any wedge monomial fixes its support and negates it, so every invariant coefficient vanishes. Thus the expected traces in degrees \(j\ge2\) are zero even for a nonidentity coset of \(H\).

The degree-zero trace is one. The degree-one trace of \(f\) is its number of fixed letters minus one. The fixed letter of \(s\) must go to the distinct fixed letter of \(a\). Neither can be fixed by \(f\), and each of the remaining \(p-2\) letters is fixed with probability \(1/(p-1)\). The expected trace is therefore \(-1/(p-1)\). Substitution gives \(\Pr(f\text{ full})=1/(p-1)\), as claimed.

## What the return words generate

For any transporter \(\pi\), form the directed graph \(G\) on \(a\)-orbits, with one dart \(i:[i]\to[\pi i]\) labelled by the generator \(X_{[i]}\). Its label map to the bouquet on the \(k+1\) generators induces an **isomorphism of free groups**. In fact the endpoints of the two equally labelled darts from each paired vertex must be identified by a graph fold. These \(k\) identifications on the \(k+1\) vertices form a tree. Their edges come from \(\pi a\pi^{-1}\) on \(a\)-orbits, and this is connected because \(\langle a,\pi a\pi^{-1}\rangle\) is conjugate to \(\langle s,a\rangle\). In any order, the next pair of endpoints is still distinct. Folding those two darts is a homotopy equivalence: the fold identifies a contractible two-edge fan with one edge when the start is distinct from both ends, or slides one edge around a loop and collapses a tree edge when the start is an end. After all folds each label occurs once in a one-vertex graph. This proof also works with repeated darts and loops. In particular attaching **any selected** state circuits gives exactly the quotient of the graph group by those circuits, including the choice of conjugating paths implicit in based circuit classes.

For a full-cycle transporter take its circle as Euler circuit of \(G\). Split the paired vertices back into their two visits and add an auxiliary edge between those visits. These auxiliary edges form a matching and collapsing them recovers \(G\). Kill the Euler circuit and use all but one circle edge as a spanning tree. There is now one free generator per chord. Switching a set \(S\) at the paired vertices inserts just the corresponding auxiliary edges, first in one direction and then in the opposite direction on the other pass. After tree reduction the entire state has exactly \(2|S|\) chord occurrences before free cancellation. Thus the Euler row and the \(k\) singleton-switch states kill the full nonabelian group with only \(2k\) reduced occurrences. Each singleton splits the Euler circle into two walks, labelled by the chord and its inverse.

More generally let one state switch a noncrossing collection of chords and leave every other vertex straight. Its circuits are the boundaries of the regions cut out by those chords in circle order. The region adjacency graph is a tree. A leaf relation kills its unique remaining chord letter; deleting that leaf and repeating kills the entire colour class. Partitioning the chords into noncrossing classes therefore uses just one state per class and still has \(2k\) reduced occurrences in total. The reduced words for singleton states alone contain no information about the circular order of the chord endpoints.

These two descriptions preserve the full-cycle inventory exactly. A native three-role table records the original transporter at linear size but supplies only its prescribed state families. The existing two-order sphere transfer charges retained **site occurrences** along its two schedules. The \(2k\) chord occurrences above count a quotient presentation after an entire Euler circuit has been killed. They do not give its site-occurrence budget or a simultaneous native realization of the singleton states. The exact enumeration supplies inputs for either approach while leaving that cost to be proved. [Two-order sphere transfer and cost](projecting-chord-relations-along-a-spanning-tree-of-pins.md)

[Independent enumeration and check of the folded and switched graphs](verify_full_cycle_coset_matchings.py)
