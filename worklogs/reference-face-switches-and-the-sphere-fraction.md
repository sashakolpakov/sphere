# A positive tree formula for the single-contour fraction

Start with any rooted four-colour sphere atom \(G\) on \(m\ge3\) black/white pairs. Keep its reference matching and the cyclic order of the other three colours. At each reference site prescribe an ordered list of **distinct** transpositions of two arrival colours. Independently include or skip each entry. An included entry splices one four-tetrahedron sphere onto the reference face and exchanges exactly those two arrivals. A list at one site may use two different exchanges involving a common colour. The whole final table is a sphere for every decision. We count the decisions whose contour is a single circuit. The original native contour may have any number of components.

Let \(E\) be the prescribed entries and give entry \(e\) weight \(u_e\ge0\). If \(C(U)\) counts circuits after selecting \(U\subseteq E\), set
\[
 Z_G(\mathbf u)=\sum_{C(U)=1}\prod_{e\in U}u_e.
\]
The following formula involves a directed tree sum with nonnegative terms. Use the \(3m\) original arrival states. Let \(P\) be the permutation matrix of their ordinary contour step and let \(T_e\) exchange the specified two states. In the row convention, form
\[
 M=\left(\prod_{e\in E}^{\rm encounter\ order}
       \frac{I+u_e T_e}{1+u_e}\right)P .
\]
Only the order of entries at the same site matters. Let \(\mathcal T_i\) range over directed spanning trees of these states with arrows pointing to one fixed root \(i\). Then
\[
 Z_G(\mathbf u)=\left(\prod_e(1+u_e)\right)
       \sum_{T\in\mathcal T_i}\prod_{(j,k)\in T}M_{jk}.                    \tag{1}
\]
Every selected subset gives a distinct ranked output, even if two subsets give the same effective permutation on the old arcs. Each inserted block is intrinsically separated by reference two-edge cuts. The old atom is the unique large class, and following the reference connections from its white to its black chamber reads the *ordered* list of inserted block types. Distinct scheduled transpositions at each site distinguish exactly the selected entries. The new chambers create no nonreference two-edge cut. After starting the single contour at the rooted core chamber in phase zero, the named permutation therefore has connected crossing graph. [Reference-face realization and inverse](reference-splices-and-directed-euler-tours.md)

## Why the tree weights give the exact fraction

Select the independent swaps with probabilities \(p_e=u_e/(1+u_e)\), and let \(Q\) be the resulting permutation matrix on the original arrival states. All new arcs belong to excursions between old arcs, so these circuits detect the complete contour. For each exterior power,
\[
                 \mathbb E\,[\wedge^k Q]=\wedge^k M.
\]
Indeed, a transposition differs from the identity by a matrix of rank one. Every minor of \(I+p(T-I)\) is affine in \(p\), since choosing the perturbation in two columns gives proportional columns. Its minors are consequently the expected minors of the random swap. Independence and multiplicativity of the exterior power prove the assertion for the whole product, including exchanges at a common site. The characteristic coefficients are traces of the exterior powers, so \(\mathbb E\det(I-zQ)=\det(I-zM)\).

For a permutation with cycle lengths \(l_j\) the determinant is \(\prod_j(1-z^{l_j})\). Dividing by \(1-z\) and taking \(z\to1\) gives \(3m\) for one cycle and zero otherwise. On the averaged side the limit is the sum of the principal cofactors of \(I-M\), by expanding the derivative at 1 (or expanding \(I-zM=(1-z)I+z(I-M)\)). All cofactors are equal because \(M\) is doubly stochastic. If the corank exceeds one they all vanish; at corank one the adjugate is proportional to the all-ones matrix. The directed matrix-tree theorem identifies each cofactor with the sum in (1). Thus the probability of one circuit is exactly the weight of the trees to a single fixed root. The normalization of the independent choices gives (1). [Directed matrix-tree theorem with outgoing Laplacian](https://ocw.mit.edu/courses/18-212-algebraic-combinatorics-spring-2019/4b3d3325c633bfb7fdea92ab6d6f6d1e_MIT18_212S19_lec29.pdf)

Setting all weights to \(u\) and taking a coefficient counts by the exact number of tetrahedra:
\[
 c_{m+2k}\ \ge\ \sum_{G\in B_m} [u^k] Z_G(u),
\]
for one prescribed schedule per rooted atom, where \(c_n\) counts named crossing-connected sphere records and \(B_m\) is the set of rooted atoms. Each selected exchange adds two pairs. The rational expression in (1) has nonnegative terms for positive weights; the defining polynomial itself has nonnegative integer coefficients. Recovering individual coefficients should use the polynomial identity. Estimating the tree weights over a growing atom stock is still necessary for a superexponential lower bound.

## An exact size distribution at every odd order

Let the three nonreference rows be \((A,A,1)\), where \(A\) is an \(m\)-cycle, \(m\ge3\) odd. The dual is a doubled cycle, a sphere atom: each two distinct matching types gives a Hamiltonian pair and both remaining matchings are noncrossing in that order. Its ordinary contour is full since its first return to a phase uses \(A^2\). At each column allow the single exchange of arrival colours 0 and 1. Suppress all other arrivals on the ordinary circuit. Starting at column zero, the retained columns are
\[
             0,1,\ldots,m-1,\quad 0,1,\ldots,m-1 .
\]
Indeed the 0-to-1 step advances by \(A\), and the 1-to-0 passage also advances by \(A\). Regarding the two occurrences of each column as two tracks over the cyclic column order, the unmodified circuit exchanges tracks after one complete turn. Each local exchange reverses the track choice once more. The result has a single circuit precisely when the number of selected exchanges is even. Thus
\[
                 Z_G(u)=\tfrac12\bigl((1+u)^m+(1-u)^m\bigr).
\]
All \(\binom{m}{k}\) placements for even \(k\) survive at exactly \(2m+4k\) tetrahedra. This family attains every choice allowed by permutation parity. The [exact checker](verify_reference_fraction.py) compares (1) with enumeration for rational, nonuniform weights, overlapping exchanges, and initial tables with several circuits.
