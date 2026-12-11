# Separate red and green readings retain factorial information

Measuring the tubes separately gives a related criterion when the matched readings identify the sets of earlier ranks with sparse errors or low-rank corrections. [Counting from individual tubes](calibrating-individual-tube-flows-at-spatial-prefixes.md)

Suppose a marked \(N\)-tetrahedron sphere gives two ordered lists of numbers \(R_1,\ldots,R_m\) and \(G_1,\ldots,G_m\). These can be the linking values of separated probe halves closed using a common return path, oriented so that the two returns cancel. Knowledge of the true endpoint pairing is unnecessary. Assume that for the permutation \(j=\pi(i)\) of the rectangular input,
\[
 R_i+G_j=d_i,\qquad d_i=\#\{h<i:\pi(h)<j\}.
\]
Even though neither list needs to determine the other, at least
\[
                \exp\bigl((\tfrac14-o(1))m\log m\bigr)
\]
distinct readings occur on the full permutation source as \(m\to\infty\). The same conclusion holds on the typical subfamily constructed below. It gives a superexponential sphere bound if \(N=o(m\log m)\) uniformly on that subfamily and the number of marked readings per unlabelled mesh is \(\exp(O(N+m))\). Material realizations of the lists, the identity for the true match, and their marking cost are geometric hypotheses.

### A factorial stock with nearly uniform rectangles

In a uniformly random permutation let \(C(u,v)\) count ranks at most \(v\) in the first \(u\) positions. Its expectation is \(uv/m\). With probability at least \(1/2\) for all large \(m\), simultaneously for every \(u,v\),
\[
                |C(u,v)-uv/m|\le E,\qquad
                E=\sqrt{8m\log(m+1)} .
\]
For a fixed rectangle expose the first \(u<m\) ranks in order and take the conditional expectation of its count. When the \(k\)-th rank is revealed, the conditional expectations for a success and failure differ by \((m-u)/(m-k)\le1\), from the expected successes in the remaining sample. Hence the martingale difference has mean zero and absolute value at most one. By convexity its conditional exponential moment at \(t\) is at most \(\cosh t\le e^{t^2/2}\). Multiplication of these bounds and optimization in \(t\) give a two-sided tail at most \(2e^{-E^2/(2m)}\). The cases with \(u=0,m\) are deterministic. A union bound over \((m+1)^2\) rectangles proves the claim. We keep all the resulting typical permutations, at least \(m!/2\) of them.

### Counting the possible pairings for any two lists

Fix the lists. For each feasible pair \((i,j)\) of a typical permutation, its digit is \(C(i-1,j-1)\), so
\[
 \left|G_j-\left(\frac{(i-1)(j-1)}m-R_i\right)\right|\le E.
\]
Think of the green readings as \(m\) points \((j-1,G_j)\). Each red position supplies a strip about a line of known slope \((i-1)/m\) and possibly arbitrary intercept. Two red positions \(i,i'\) can share at most
\[
               \min\left(m,1+\frac{4Em}{|i-i'|}\right)
\]
green positions. Subtract the two strip inequalities: the allowed integer \(j-1\) lies in an interval of length at most \(4Em/|i-i'|\).

Let \(L\) be the number of red-green pairs lying in these strips, and write \(c_j\) for the number at green position \(j\). Summing the intersection bound over pairs of rows gives
\[
  \sum_j\binom{c_j}{2}=O\bigl(m^2(1+E\log m)\bigr),\qquad
  L^2\le m\sum_j c_j^2 .
\]
Consequently \(L/m=O(\sqrt{m(1+E\log m)})=m^{3/4+o(1)}\). A compatible matching chooses one green neighbour independently at each red position before imposing the distinctness constraint. By the arithmetic-geometric mean bound on the product of the red degrees, at most \((L/m)^m\) permutations are feasible. Dividing \(m!/2\) by this number proves the stated count.

### Subquadratic total error and signed changes

Suppose instead the total error in the matched equalities is at most \(D_m=o(m^2)\). Discard at most \(\sqrt{D_m}\) rows with error greater than \(\sqrt{D_m}\), and use strip half-width \(T=E+\sqrt{D_m}=o(m)\) on the rest. The capped row-intersection bound, summed first for distances up to \(1+4T\) and then by the harmonic sum at larger distances, gives
\[
 \frac{L}{m^2}=O\left(\sqrt{\frac{1+T}{m}\left(1+\log\frac{m}{1+T}\right)}\right)=o(1).
\]
Guess the exceptional rows in at most \(2^m\) ways. For any such set of \(b=o(m)\) rows there are at most \(m^b(L/(m-b))^{m-b}\) assignments. Thus the log number of readings is at least \((m-b)\log(m^2/L)-O(m)\), using the worst allowable \(b\). This grows faster than every constant multiple of \(m\). In particular linear-size spheres would suffice even at this error level and with the two lists unpaired.

The [later-crossing identity](later-crossing-corrections-to-insertion-digits.md) can add a known term depending on the red position, a term \(k_i(j-1)\), and change the coefficient of \(d_i\) to \(1-k_i\). For a fixed integer \(k\ne1\), subtract \(k(j-1)\) from the green coordinate in that group and use the line slopes \((1-k)(i-1)/m\). The normalized error is divided by \(|1-k|\), and the pairwise slope differences have the same lower bound after normalization. If the coefficients come from a fixed finite set, guessing their row assignments costs only \(\exp(O(m))\). On any fixed positive fraction of nondegenerate rows, the union of their finitely many admissible graphs still has \(O(m^{7/4+o(1)})\) pairs at the original error \(E\). Let all other rows choose arbitrarily. The retained fraction gives a positive multiple of \(m\log m\) in the log number of readings. With \(k_i=1\), the digit coefficient vanishes. Pure rank data on every row are compatible with the very same lists for every permutation, for example \(R_i=0,\ G_j=j-1\). Determining the actual signed geometric change is therefore essential when the halves are unpaired.
