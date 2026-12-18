# An exact finiteness test for the three-port cotree comparisons

Fix a rooted full clock on \(d\) sites, with successor \(s\). Use the five rows \(1,s^{-1},p,u,v\) of the nine-comparison mother, omitting the pair \(u,v\). Assume \(u,v\) are geodesic prefixes of \(p\). If every cycle of \(p\) has length at most three, there are at most \(C^d\) choices of \((p,u,v)\) with finite filled stabilizer. This includes simultaneous, input-dependent selections of both tips and every consequence of their joint equations. In particular it applies to the [three-port cotree presentation](three-ordered-pools-and-a-factorial-return-calculation.md#an-actual-nine-comparison-realization-with-only-cotree-variables-left) for every choice of input map and spanning tree.

Here is a more general criterion. In each cycle of \(p\), suppose each tip has at most one nontrivial cycle, and suppose one site lies on every nontrivial tip cycle there. When both tips are trivial, choose any site. Call this site the pivot. On each cycle of \(p\), let \(w\) cycle the union of the pivot and the two moved sets in the order inherited from \(p\), fixing the other sites. A singleton union means the identity. Write \(c(q)\) for the number of cycles including singletons, and put \(D(q)=d+1-c(q)-c(sq)\), with function composition. Then the following are equivalent.

1. The filled stabilizer is finite.
2. The filled stabilizer has zero rational first Betti number.
3. \(D(u)=D(v)=0\) and \(D(w)=D(p)\).
4. The filled stabilizer is trivial.

The exponential count holds under this general pivot condition as well, with arbitrarily long cycles. For lengths at most three the condition is automatic. Each nontrivial local tip is a transposition or the entire cyclic permutation, and any two moved sets intersect.

## One expansion for both tips

The [common arrow coordinates](two-geodesic-prefixes-in-the-nine-comparison-mother.md#common-arrow-coordinates-and-the-remaining-first-returns) give one site potential per site, normalized once per \(p\)-cycle. Starting at \(a\), the step for row \(q=p,u,v\) ends at \(s q(a)\) with weight \(z_a^{-1}z_{q(a)}\). Its orbit products are the only remaining relations. The geodesic assumption fixes the cyclic orientation on the support of a nontrivial tip cycle.

Write a cycle of \(p\) as \((i_0,i_1,\ldots,i_{l-1})\), starting at the pivot, and normalize \(z_{i_0}=1\). On the clock replace its pivot by consecutive slots \(b_1,\ldots,b_{l-1}\). Match \(b_j\) with \(i_j\) by a chord carrying the weight \(z_{i_j}\) from \(b_j\) to \(i_j\) and the inverse weight on the return. Keep singleton cycles as unused slots. Do this on every cycle, obtaining a matching \(M\) on at most \(2d\) slots.

For either tip activate just the chords to the other sites of its local cycle, or none if it is trivial. Write \(I,J\) for these two sets. To traverse a submatching, cross the active chord if present, then advance the clock by one expanded slot. Suppose the active indices at this pivot are \(j_1<\cdots<j_t\). Entry at the pivot passes unpaired slots and exits after \(i_{j_1}\) with weight \(z_{i_{j_1}}\). Entry at \(i_{j_a}\) for \(a<t\) exits after \(i_{j_{a+1}}\) with weight \(z_{i_{j_a}}^{-1}z_{i_{j_{a+1}}}\). The last active site exits after the pivot with inverse weight. Every inactive nonpivot site simply advances the clock; when there are no active indices, the pivot does likewise. These are exactly the original arrows for the indicated tip after suppressing extra pivot slots. There is no extra closed walk on suppressed slots, since any walk staying in a pivot interval advances strictly through that interval. The submatching \(I\cup J\) suppresses to \(w\) by the same calculation. Taking all chords gives \(p\). Thus the physical presentation is exactly the signed matching presentation for \(M,I,J\), including its nonabelian words.

The [interlacement-matrix test and encoding](cycle-restrictions-in-the-nine-comparison-mother.md#an-exact-rank-test) now apply directly to these chord sets. In particular the orbit-word exponent vectors of any submatching span the kernel of its skew interlacement matrix. In the quotient by the radical of the full form, zero first Betti number forces the images of the two submatchings' radicals to span the symplectic space. Each is isotropic, so each must have half the ambient dimension. Its own containing coordinate subspace is orthogonal to it and therefore equals it. This forces both principal submatrices to vanish and their union to have full ambient rank. Conversely, both submatchings are then noncrossing; peeling their innermost chords kills all their generators. Every insertion bringing their union up to \(M\) splits a successor cycle, since the rank is already full. Undoing these splits in reverse eliminates each remaining letter by a defining relation. The group is trivial.

For each of \(q=p,u,v,w\), its submatching has \(d-c(q)\) chords and exactly \(c(sq)\) successor cycles by suppression. The rank is the number of chords plus one minus the successor cycle count, which gives the claimed \(D(q)\). The encoding first marks the ends of \(I,J\) and records each as a noncrossing matching. Every remaining chord then splits a cycle of their known union; their matching is noncrossing separately in each successor cycle, with total length \(O(d)\). Mark pivot intervals and original clock boundaries using \(O(d)\) additional bits. Each pivot's ordered partners recover its whole \(p\)-cycle, and the two marked subsets recover the tips even if their choices on that cycle differ. This gives the absolute \(C^d\) count.

## Consequence for cotree repairs

In the three-port recurrence the tests \(X_i=1\), \(X_i=Y_i\), and \(Y_i=1\) may act in arbitrary combinations across the two tips. The criterion applies after all their identities are combined. With \(k\) dart indices there are \(3k\) sites, hence at most exponentially many distinct successful marked clock tables, already with an origin. The [inverse estimate for the tree splices](three-ordered-pools-and-a-factorial-return-calculation.md#neutral-cycles-can-all-have-lengths-two-and-three) costs another exponential factor. Thus even the number of input records admitting a successful choice is exponential for this realization. The same conclusion covers trivalent expansions of arbitrary dipoles and all other one-face maps used as inputs.

Four sites already allow a different local action. If \(p=(1\,2\,3\,4)\), the two tips \((1\,3)\) and \((2\,4)\) have disjoint supports, so this pivot theorem gives no count for their registrations. The [direct check](verify_common_pivot_returns.py) compares the numerical criterion against the nine original Schreier relation families, including tests with two genuinely partial tips on a longer cycle.

## The opposite-pair case has a two-permutation presentation

There is an exact test for the elementary four-port family with an alternating full clock. On two copies \(A,B\) of \(\{1,\ldots,2k\}\), fix a full index cycle \(c\) and use the clock
\[
     s(A_i)=B_i,\qquad s(B_i)=A_{ci}.
\]
Choose perfect matchings \(a,b\) noncrossing in the respective index orders \(c\). Use \(a\) on \(A\) as the first tip and \(b\) on \(B\) as the second, fixing the other shore. For any registration \(q\) with \(q a q^{-1}=b\) set
\[
       p(A_i)=B_{qi},\qquad p(B_j)=A_{a q^{-1}j}.
\]
Then \(p^2\) restricts to \(a,b\), and every \(p\)-cycle is one quartet alternating between its two opposite pairs. There are precisely \(2^k k!\) choices of \(q\) for each fixed pair of matchings. With the full clock rooted each registration yields a distinct table, since \(p\) reads off \(q\).

Use one generator \(X_{[i]}\) per pair \([i]=\{i,ai\}\). The physical return quotient has exactly the following families of relators:

* On each cycle of \(c q\), read \(X_{[i]}\) at each successive index \(i\).
* On each cycle of \(q^{-1}a\), read \(X_{[i]}^{-1}\) at each successive index \(i\).

Indeed the globally noncrossing tips identify the two potentials at each end of a quartet. Normalize the \(A\) value to one and use \(X_{[i]}\) as the \(B\) value in that quartet. The \(sp\)-step on \(A\) has permutation \(c q\) and the indicated positive weight. Index \(B\) as \(B_{qi}\); there the step has permutation \(q^{-1}a\) and inverse weight. This proves the presentation without an extra comparison. Its two indexing permutations have product \(ca\), independent of the registration. Normal generation on a superexponential fraction in the sense of an unbounded log count per \(k\) would give the desired lower bound by the nine-comparison transfer. No such estimate follows from the input count.
