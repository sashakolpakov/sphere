# A positive homology weight evaluated on the entire strip

Let a fixed rooted plane cubic support have \(2g\) spots and a supplied vertex order of cutwidth at most four. For each pairing \(\theta\) with its reversing phases, let \(c\) be its number of blue circuits, \(\Pi_\theta\) its actual return quotient and \(D\) its signed \(g\times c\) return matrix. Write \(h_H(\theta)=|\operatorname{Hom}(\Pi_\theta,H)|\). For every positive integer \(q\) and finite group \(H\), the transfer below computes
\[
 Z(q,H)=\sum_\theta(2q|H|)^c K_\theta h_H(\theta)
\]
with nonnegative integral weights satisfying
\[
\begin{aligned}
 0\le K_\theta&\le 50^g,\\
 K_\theta>0&\quad\Longleftrightarrow\quad
                    \operatorname{rank}_{\mathbb Q}D=c,\\
 K_\theta&=\left(\prod_{\gamma}\ell_\gamma\right)(\det D)^2
                      \qquad(c=g).
\end{aligned}
\]
Here \(\ell_\gamma\) is the raw length of the circuit. All complete pairings are included. At fixed \(q,H\) the evaluation uses polynomial bit time in \(g\), including the sum over all word-marked path-stacked supports. The polynomial \(Z(q,H)\) has degree at most \(g\). Its leading coefficient divided by \((2|H|)^g\) is exactly the indicated positive homomorphism moment on records with one spherical blue compression component and vanishing rational first homology. On a native support those are the one-vertex rational homology spheres.

In particular every closed positive-Betti manifold contributes zero even before extracting the coefficient. Positive-genus boundary with \(H_2=0\) can still contribute to the lower coefficients. The fixed-\(q\) transfer is a positive upper bound on the leading coefficient after division by \(q^g\); an asymptotic bound on its size or control of those lower coefficients is a separate question.

## A sparse bordered determinant

Orient each blue circuit. The \(3g\) physical support edges occur once apiece. At a glued seam the three strands specify consecutive ordinary edges \(e\to f\), where \(e\) arrives at one of the paired spots and \(f\) leaves the other. Write \(P\) for this permutation of ordinary edges, and let \(L=2I-P-P^{\mathsf T}\). It is the Laplacian of the disjoint blue cycles, with two parallel links at length two and zero Laplacian at length one. Choose an orientation of each seam. Its row in \(C\), a matrix with \(3g\) columns, puts \(+1\) or \(-1\) in the three incoming-edge columns \(e\), the sign given by the direction in which that seam is crossed. Every column is used exactly once, so \(CC^{\mathsf T}=3I\). Multiplication of \(C\) by the matrix of cycle-indicator columns gives \(D\).

Set
\[
 K_\theta=(-1)^g\det\begin{pmatrix}0&C\\ C^{\mathsf T}&L\end{pmatrix}.
\]
Flipping a seam changes the signs of the corresponding row and column together. Reversing a blue circuit negates and cyclically shifts its columns in \(C\); this orthogonal column operation preserves its Laplacian. The weight is independent of all orientations.

Split the ordinary-edge coordinate space orthogonally as \((\ker C)^\perp\oplus\ker C\). Expanding the bordered determinant on its first \(g\) rows and columns gives \(\det(CC^{\mathsf T})\) times the determinant of the compression of \(L\) to \(\ker C\). Hence \(K_\theta\ge0\), with equality precisely when \(\ker C\cap\ker L\ne0\). The cycle indicators are a basis of \(\ker L\). This proves the rank test. The top rows of the bordered matrix have norm \(\sqrt3\) and the other rows norm at most three, including a double link. Hadamard gives \(K_\theta\le(\sqrt3\, 3^3)^g<50^g\).

For \(c=g\), instead split the ordinary-edge space into the normalized cycle indicators and their orthogonal complement. The restriction of \(C\) to the former is \(D\,\operatorname{diag}(\ell_\gamma^{-1/2})\). Expanding on these zero-mode rows and columns leaves the product of the nonzero Laplacian eigenvalues. On a cycle of length \(\ell\) this product is \(\ell^2\) by the matrix-tree theorem, including the stated short-cycle conventions. This gives the asserted exact square-minor weight.

The compact source retracts onto a complex with a single zero-cell, \(g\) one-cells and \(c\) two-cells with boundary matrix \(D\). Thus \(K_\theta>0\) exactly when \(H_2\) vanishes over \(\mathbb Q\). Its first Betti number is then \(g-c\). Poincaré–Lefschetz duality gives one boundary component, of genus \(g-c\). For a native closed manifold with \(v\) vertices the unfilled source has \(v\) boundary spheres, and \(c=g+v-1\). Consequently the only closed manifolds contributing are its one-vertex rational homology spheres. In that case \(|\det D|\) is the order of integral first homology. The [one-vertex reduction](bounded-degree-one-vertex-recoding.md) and the [vertex-preserving Hamiltonian refinement](dual-hamiltonian-subdivision.md#preserving-the-single-vertex) apply this leading-coefficient result universally with linear size change and exponential inverse multiplicity. Ordinary barycentric subdivision introduces new vertices.

## A local signed kernel and a bounded-frontier evaluation

Use independent exterior variables \(\bar x_e,x_e\) at each ordinary support edge, over the rationals. All these variables anticommute. Use the ordering \(\bar x_e x_e\) at each edge; ordering the complete edge blocks is immaterial because they have even degree. The coefficient of their full product in \(\exp(\sum_{i,j}\bar x_i M_{ij} x_j)\) is \(\det M\), by the signed permutation expansion.

Fix orientations of ordinary edges and give each an ordinary letter in \([q]\times H\). A candidate seam must join incoming ends to outgoing ends and must take its three ordinary letters to their partners by a single right translation on the \(H\)-coordinates, preserving their passive letters. For each allowed reversing bijection on two spots, form the following exterior polynomial on the two sets of three halfedge slots, initially with distinct variables at every slot:
\[
 \left(\sum_{e\to f}\epsilon_e\bar x_e\right)
 \left(\sum_{e\to f}\epsilon_e x_e\right)
 \exp\!\left(\sum_{e\to f}(\bar x_e-\bar x_f)(x_e-x_f)\right).
 \tag{1}
\]
The sums are over its three matched strands, with \(e\) on the incoming ordinary edge. The signs refer to an arbitrary orientation of the seam. Expression (1) is independent of that seam orientation. It is exactly the factor from this seam after including its Laplacian terms and integrating out its own bordered variable pair: extracting \(\bar u u\) from the off-diagonal terms \(\exp(\bar u S+\bar S u)\) gives \(-\bar S S\), and the external \((-1)^g\) cancels the one minus per seam. The exponent is nilpotent, so the local coefficient table has fixed size independently of \(g\).

For a specific \(\theta\), multiply these even factors, identify both halfedge variables of each ordinary edge and take the coefficient of the full exterior product. One obtains \(K_\theta\) for each consistent orientation and ordinary colouring. Consistent orientations contribute \(2^c\). Choosing a letter on each circuit and a based \(H\)-representation, with its translations on the seams, gives \((q|H|)^c h_H\) consistent ordinary colourings by propagation. Summing therefore gives \(Z(q,H)\). [Propagation with noncommuting products](finite-group-strip-transfer.md)

Here is the inverse summation, which avoids listing pairings. At each spot use a fixed local ordering of its three incident halfedges. A *local state* specifies the orientation flags and ordinary letters at those ends, and the exterior monomial chosen at each of its three halfedges, one of \(1,\bar x,x,\bar x x\). Its parity is its total monomial degree modulo two. For an ordered pair of these states \(a,b\), let \(k_{ab}\) be the coefficient of their ordered monomial in (1), summed over its allowed reversing bijections. The basis order for this coefficient places the first spot block before the second. The even degree and the symmetry of (1) under interchange of the spots give
\[
 k_{ab}=0\quad(|a|\ne|b|),\qquad
 k_{ba}=(-1)^{|a||b|}k_{ab}.
\]
Local slot orderings make this a universal finite table. Its number \(T\) of possible states is at most \((8q|H|)^3\).

For a fixed ordered list of spot states, start with all chosen monomial factors in spot order. Sorting them from an order of matched pairs into spot order produces exactly the signs of interleaving odd spot pairs. Thus the named-mate sum on its odd positions is the Pfaffian of their skew matrix \(k_{a_i a_j}\), in the original odd-spot order. Two identical odd states give identical rows, hence zero. Store the subset of distinct odd states and the sign of sorting them into a fixed type order. An arriving odd state contributes the sign of its inversions with the previous subset. The even spot positions give an ordinary perfect-matching sum. For their type histogram \(n\), its value \(E(n)\) satisfies \(E(0)=1\) and
\[
 E(n)=\sum_b(n_b-\delta_{ab})k_{ab}E(n-\mathbf e_a-\mathbf e_b)
\]
on choosing any present type \(a\) for the first named spot, with inadmissible summands omitted. These two evaluations retain the signs of the ordinary determinant but place no Pfaffian sign on a pair of even spots.

Process the physical spots in strip order. Ordinary orientations and letters agree between the two ends of every ordinary edge. Check this at closure, including a self-loop. Multiply the chosen monomials in their physical order on the exterior variables of the currently open edges. Maintain a fixed canonical variable order there and apply its permutation signs. At the last occurrence of an edge require exactly \(\bar x_e x_e\), extract its coefficient and remove the pair. Its two variables together have even degree, so earlier extraction has no effect on future products. At most four edges cross a vertex cut and a newly processed vertex has three slots, so this exterior frontier is of bounded size. Add identical states with their signs. Finally multiply by the Pfaffian on the sorted odd subset and by \(E(n)\). This computes exactly the desired aggregate. The support-word version sums the three possible rung transitions locally with the same named frontier positions as the [ordinary strip transfer](subgroup-strip-moment-bound.md#summing-all-universal-supports-in-the-same-transfer).

A state consists of the ordinary and exterior frontier and a histogram of at most \(2g\) spots among \(T\) types, with odd multiplicities at most one. A bound for the bit cost is
\[
                       \operatorname{poly}(g,q|H|)
                       \binom{2g+T}{T}.
\]
All local tables are fixed apart from the ordinary alphabet and the group table. Pfaffians are computed by rational elimination and the even matching values by the displayed histogram recurrence. Intermediate bit lengths are polynomial in \(g\log((g+1)(q|H|+1))\): taking absolute values in all local expansions leaves at most a constant to the \(g\)-th power times the ordinary colourings and named matchings. Thus fixed \(H,q\) gives polynomial bit time. Taking \(q|H|=O(g^{1/3})\) gives \(2^{O(g)}\) bit time. The whole leading coefficient can instead be obtained by ordinary interpolation at \(g+1\) positive integers. That unrestricted interpolation can be slower than enumerating the pairings. The fixed-parameter transfer and its positivity are the useful distinction from directly applying a degree-\(g\) ordinary homomorphism projector.

There is a useful equivalent form of the remaining error. If \(A_b(H)\) sums \(K_\theta h_H(\theta)\) over the positive-weight class of first Betti number \(b\), then exactly
\[
 \frac{Z(q,H)}{(2q|H|)^g}=A_0(H)+\sum_{b=1}^{g-1}
                                     (2q|H|)^{-b} A_b(H).
\]
Every error term here comes from a connected boundary of positive genus \(b\). Closed covers of connected sums of \(S^2\times S^1\), which force the [unfiltered moment lower bound](subgroup-strip-moment-bound.md#positive-first-betti-number-forces-a-factorial-lower-bound-on-this-majorant), make no contribution. The weight is sensitive to rational rank. It does not impose absence of odd torsion or triviality of the completed group.

The determinant calculation uses the usual finite Grassmann expansion. Exterior Hopf algebra and Heegaard-diagram formulas for torsion have a separate history. The calculation here uses a sparse symmetric bordered matrix and explicitly sums its graded two-spot factors over unknown mates of a physical strip. [López Neumann, Kuperberg invariants and Reidemeister torsion](https://arxiv.org/abs/1904.05786)

## A factorial lower bound from connected handlebody boundaries

The lower coefficients cannot simply be bounded together at a small positive \(q\). Fix an ideal triangulation with \(t\) tetrahedra of the interior of a genus-two handlebody, with one ideal vertex and no material vertices. Such a triangulation exists even with compressible boundary: Jaco–Rubinstein–Spreer–Tillmann, Proposition 3, allows every compact 3-manifold with nonempty boundary and gives precisely one ideal vertex per boundary component. [Proposition 3 and its special-spine proof](https://www.maths.usyd.edu.au/u/pubs/publist/preprints/2019/jaco-21.pdf#page=5)

Take connected \(n\)-sheeted covers of that handlebody. Its group is \(F_2\); taking the first free generator to an \(n\)-cycle and the second to any permutation gives at least \((n-1)!\) unbased cover types, since a labelled class has at most \(n!\) elements. Each lifted triangulation admits at most \(24t\) projections to the given base table, by propagation from one fixed tetrahedral flag. The covering space is a regular neighbourhood of its lifted graph spine, hence a genus-\((n+1)\) handlebody. Its boundary is connected, as also follows from surjectivity of the boundary group to \(F_2\). The lifted ideal table therefore has a single ideal vertex.

Apply the [vertex-preserving Hamiltonianization](dual-hamiltonian-subdivision.md#simultaneous-control-of-the-edge-degrees) to these oriented face tables, retaining their truncated sources. The ball replacements and bistellar patches fix their abstract exterior boundaries, so they also preserve all ideal vertex links. They cost \(O(n)\) tetrahedra and have at most \(\exp(O(n))\) inverse multiplicity. By pigeonholing the \(O(n)\) possible output sizes, for each \(n\) there is a common strip size \(m=\Theta(n)\) with at least \(\exp(n\log n-O(n))\) word-marked records from these covers. An individual record recovers its triangulation. With \(g=m+1\), their \(b_1=n+1\), \(H_2=0\) give \(c=g-(n+1)\) and \(K_\theta\ge1\). Moreover \(h_H=|H|^{n+1}\) for every finite \(H\). On the ensemble summed over supports,
\[
 \frac{Z(q,H)}{(2q|H|)^g}
       \ \ge\  \frac{\exp(n\log n-O(n))}{(2q)^{n+1}}.
\]
The constant is independent of \(q,H\). Thus for any fixed \(\epsilon>0\) and \(q\le g^{1-\epsilon}\), the whole normalized positive sum is superexponential along these sizes, even if \(H\) varies. This includes the singly exponential evaluation range above. These are positive-genus boundary inputs of degree smaller than \(g\) in \(Z\); they contribute nothing to the leading coefficient. The conclusion is about this unextracted moment, not every polynomial or signed combination of probes.

## Homology of the actual subgroups

For a discrete group \(\Pi\) with finite generating set put
\[
 b_d(\Pi)=\sum_{[\Pi:J]=d}\big(|\operatorname{Hom}(J,C_2)|-1\big).
\]
Let \(\mathcal P_d\) denote the set partitions of \([d]\), write
\(\mu_\pi=(-1)^{|\pi|-1}(|\pi|-1)!\),
\(Y_\pi=\prod_{A\in\pi}S_A\), and \(T_\pi=\prod_{A\in\pi}(C_2\wr S_A)\), using the permutational wreath products \(C_2^{A}\rtimes S_A\) for the natural actions on \(A\). Then
\[
 b_d(\Pi)=\frac1{(d-1)!}
     \sum_{\pi\in\mathcal P_d}\mu_\pi\left(
        2^{1-d}|\operatorname{Hom}(\Pi,T_\pi)|
                       -|\operatorname{Hom}(\Pi,Y_\pi)|\right).
\]
Indeed a fixed transitive permutation action with root stabilizer \(J\) has exactly \(2^{d-1}|\operatorname{Hom}(J,C_2)|\) lifts to \(C_2\wr S_d\): choose transports from the root to the other sheets, then specify the loop homomorphism at the root. The partition-lattice sum imposes transitivity on the *projection* of the wreath homomorphism. Each actual \(J\) accounts for \((d-1)!\) transitive labelled projections. Subtracting the ordinary actual-subgroup count removes the trivial \(C_2\)-homomorphism at every \(J\).

Every target order divides \(2^d d!\). Taking a common multiple \(L\) and using \(q=L/|H|\) for each target evaluates exactly \(\sum_\theta(2L)^c K_\theta b_d(\Pi_\theta)\). The coefficient with \(c=g\) gives this same cover-homology statistic on one-vertex rational homology spheres with the determinant weight. Products and ordinary moments similarly use product targets and a common multiple of their orders. Fixed probes at fixed common \(L\) have the polynomial evaluation cost above; the same leading-coefficient extraction and connected-boundary error qualification apply.

On integral homology spheres, vanishing of \(b_d\) for every \(d\) characterizes \(S^3\). For a nontrivial residually finite perfect manifold group choose a nontrivial finite perfect image. It has even order by the odd-order theorem. The preimage of a subgroup of order two has a nontrivial map to \(C_2\). This argument gives no fixed bounded index cutoff. [Full source-supported criterion](khovanov-spins-and-sphere-subgroups.md)

## Cancellation at the leading coefficient

In the exterior expansion (1), select at each physical spot exactly the pairs \(\bar x_e x_e\) at its incoming halfedges and no variables at its outgoing halfedges. The sum of records with this selection is the polynomial
\[
             Z_{\mathrm{in}}(q,H)=3^g\sum_\theta(2q|H|)^{c(\theta)}h_H(\theta).
\]
Indeed, set the outgoing slot variables to zero inside the seam factor, before identifying the two ends of any physical edge. Its exponential becomes \(\prod_{i=1}^3(1+\bar x_i x_i)\). A term \(\bar x_i x_j\) from the two linear factors can complete the three incoming pairs only when \(i=j\), in which case its coefficient is \(\epsilon_i^2=1\). This gives the coefficient three even at a self-return, since the incoming and outgoing halfedge slots are still distinct at this stage. Every ordinary edge then contributes its full variable pair at just one end. These even blocks commute, giving a positive coefficient under every permitted mate and frontier reordering. Summing consistent orientations and colours proves the formula. At a fixed positive integral \(q\), the stated selection is recognizable from each individual spot type, so it is a union of complete histogram classes with nonnegative subtotals. Absolute values taken after the sum within each histogram still include it in full.

For \(N=3d+1\), \(g=N+1\), use the [fixed rooted path of tetrahedra with \((d-1)!\) manifold completions](intersection-rank-in-marked-corner-pairings.md#how-many-face-mates-remain-after-marking-the-pivots). Its two opening paths meet at their endpoints, so it is among the strip supports. Each of these one-vertex tables has \(c=g\) and group \(F_{d-1}\). Consequently
\[
 \frac{[q^g]Z_{\mathrm{in}}(q,H)}{(2|H|)^g}
       \ \ge\ 3^g(d-1)!\,|H|^{d-1}.
\]
The same lower bound applies to the numerical all-incoming subtotal divided by \((2q|H|)^g\) for **every** positive integer \(q\), including \(q\) proportional to \(g\). This coefficient calculation groups by the physical slot selection across all colours. It uses no polynomial interpolation for an individual colour histogram. All these tables have \(K_\theta=0\) in the actual transfer. Thus even at the requested coefficient an estimate summing absolute contributions before combining this sector with the other exterior selections has factorial size.

For fixed \(H\), the true coefficient divided by \((2|H|)^g\) is at most \(C_H^N N^{6N/19}\): its surviving tables are rational homology spheres, \(K_\theta\le50^g\), \(h_H\le |H|^g\), and choosing a framed dual opening in a given table costs at most exponentially many possibilities. [Original-size homology-sphere bound](three-entry-tree-pivots.md#application-at-the-original-tetrahedron-count) On these supports the positive subtotal therefore exceeds any nonzero true coefficient by a factor at least \(e^{-O_H(N)}N^{N/57}\). A zero coefficient requires cancellation of the entire subtotal. The argument leaves open estimates retaining cancellation between exterior selections, including at \(q\) proportional to \(g\).

A positive combination of normalized leading homomorphism moments with coefficients summing to one gives every rational homology sphere at least its determinant weight, since every manifold group has the trivial map to each target. An upper bound from such a combination would therefore count the whole rational homology sphere class.

There is also a positive Cauchy–Binet expansion for each completed pairing. Let \(B\) have one incidence row for each transition \(e\to P(e)\), so \(B^{\mathsf T}B=L\). The Schur complement and Cauchy–Binet give
\[
 K_\theta=[t^g]\det(L+tC^{\mathsf T}C)
   =\sum_{|F|=2g}\det\!\begin{pmatrix}C\\ B_F\end{pmatrix}^{\!2}.
\]
A surviving \(F\) must be a forest on the \(3g\) ordinary edges, regarded as vertices of the transition graph. When \(c=g\), every such forest of size \(2g\) cuts exactly one transition per blue circuit, including the loop of a length-one circuit. In each resulting path, replace one column by the sum of all path columns. The incidence rows then have zero in that column and a unimodular minor on the other columns. Expanding along those rows leaves the column sum of \(C\) on each circuit, giving the same \((\det D)^2\) for every cut choice. The extra marks thus consist precisely of independent cut positions, with \(\prod_\gamma\ell_\gamma\le 3^g\) choices since the \(g\) lengths sum to \(3g\). Forgetting the cuts recovers the original decorated pairing. Counting those marks leaves the signed determinant on the unknown pairings to estimate.

## Keeping one determinant inside each physical pivot sum

On a fixed framed support choose one of the three darts at each of its \(2g\) spots. This gives \(3^{2g}\) possible sets \(P\) before any mates are known. A proposed spot pairing \(m\) has a unique reversing phase at each seam that joins the two chosen darts. Omit these marked strands temporarily. The two remaining strands at each seam and the ordinary support edges form paths between marked darts and possibly closed circuits. Accept \(m\) for this \(P\) exactly when every component is a path and its two marked ends are mates under \(m\). Reinstalling the marked strands then gives precisely \(g\) circuits, with one marked occurrence on each circuit and one at each seam. Conversely, each such occurrence transversal in a completed pairing gives exactly one accepted pair \((P,m)\). Forgetting \(P\) retains the original face mates and phases. [First-return test](intersection-rank-in-marked-corner-pairings.md#choosing-one-physical-pivot-per-face-and-meridian)

Order the seams by their earlier spots and orient each from its earlier spot to its later one. Index each circuit by its marked seam and orient it to cross that seam positively. In these orders the signed return matrix is \(D_P(m)=I+B_P(m)\), where each row of \(B_P(m)\) receives exactly two raw signed occurrences, which can coincide in a column. Define \(w(m)=(\prod_\gamma\ell_\gamma)h_H(m)\) using the completed pairing, and put
\[
 S_P=\sum_{m\ \mathrm{accepted\ for}\ P} w(m)\det D_P(m).
\]
To compare signs, temporarily fix an arbitrary ordering and orientation of the circuits of one completion. Each term in the raw occurrence expansion of \(\det D\) selects an occurrence transversal with sign equal to its permutation sign times its crossing signs. Reordering the columns by the selected seams and making the selected crossings positive multiplies \(\det D\) by exactly that sign. Summing \(\det D_P(m)\) over its transversals therefore gives \((\det D)^2\), including when \(D\) is singular.

For the normalized leading coefficient \(A_0(H)=[q^g]Z(q,H)/(2|H|)^g\) this proves
\[
 A_0(H)=\sum_P S_P,\qquad
 A_0(H)\ \le\ \sum_P|S_P|\ \le\ 3^g A_0(H).
\]
Indeed there are at most \(3^g\) transversals per completion, by selecting one of the three occurrences per seam. Every term belonging to a singular completion is already zero. For a nonsingular completion integrality gives \(|\det D|\le(\det D)^2\). Applying the triangle inequality with the nonnegative weight \(w(m)\) gives the upper bound. Thus taking absolute values after grouping by the physical marks costs at most an exponential factor. The entries of \(B_P(m)\) depend on entire first-return paths. A quantitative estimate on the remaining sums over \(m\), or a single determinant or Pfaffian that evaluates those sums, remains open. The argument also holds for any nonnegative completion weight, with \(A_0(H)\) replaced by \(\sum_{\theta:c=g} w(\theta)(\det D_\theta)^2\). In particular one may retain the exact sphere indicator \(\mathbf 1_{\Pi_\theta=1}\) in the weight; evaluating that restriction inside the signed sums is still necessary.


One can also orient and colour the ordinary edges before choosing any mate. Use \(g\) named colours and form at each spot its vector of incoming minus outgoing counts in those colours. On a record with \(c=g\), one colour per circuit and nonsingular \(D\), the vectors at the two spots of each seam are opposite. Up to a sign per pair, the \(g\) representatives are precisely the rows of the colour-indexed \(D\). Keep only colourings whose vectors are opposite pairs of a basis. Each spot then has a unique possible mate. Check that each reversing phase joins equally coloured, oppositely directed slots, and retain only phases for which the transitions of **each colour form a single circuit**. Summing \((\det D)^2(\prod_\gamma\ell_\gamma)h_H\) over the accepted oriented edge colourings and phases and dividing by \(2^g g!\) gives \(A_0(H)\). Each nonsingular completion has two orientations per circuit and \(g!\) bijections from circuits to colours.

The cost of dropping the single-circuit condition can be computed with the squared determinant alone. Fix one completion with \(c\ge g\) true circuits, baseline orientations and matrix \(D\) of size \(g\times c\). For any colouring \(a:[c]\to[g]\) let \((J_a)_{ij}=\mathbf1_{a(i)=j}\). If \(s\in\{\pm1\}^c\) reverses selected circuit orientations, the signed colour sums at the seams give \(D\operatorname{diag}(s)J_a\). Then
\[
 \sum_{s,a}\det\big(D\operatorname{diag}(s)J_a\big)^2
       =2^c g!g^{c-g}\det(DD^{\mathsf T}).
\]
Expand both determinants by Cauchy–Binet. Summation over the signs kills all terms indexed by different \(g\)-subsets. For a surviving subset its colour minor has square one exactly when its circuits have distinct colours. The other circuits can have any colours. Every nonzero term on the left uses all colours, has independent seam vectors and hence passes the unique-opposite-mate test.

On one sphere triangulation with \(v\) vertices, \(c-g=v-1\) and \(\det(DD^{\mathsf T})\ge1\). The relaxed squared-determinant contribution of this one completion after division by \(2^g g!\) is at least \((2g)^{v-1}\). The number of its oriented colourings with nonzero merged determinant after that division is at least \(9^{-g}(2g)^{v-1}\), since each seam row has norm at most three. This occurs on strips with linear \(v\). Start with the boundary of the four-simplex and perform \(k\) stellar subdivisions of tetrahedron interiors. Each replaced vertex of the tetrahedron dual becomes a \(K_4\) with four distinct old ports, so a Hamiltonian cycle extends through all four new vertices. Opening along a Hamiltonian path gives a strip with \(N=5+3k\) and \(v=5+k\). Repeated colours thus give superexponential multiplicity even after evaluating the signed determinant. Removing every nonspherical completion would not fix this overcount, since the lower bound already comes from one sphere. The exact leading-coefficient sum keeps the single-circuit condition.

## Endpoint matching and the limits of path determinants

The endpoint equality test by itself has an exponentially bounded norm. Let \(\mathcal M_g\) be the matchings of \(2g\) marked darts and let \(\ell(a,b)\) count components of \(a\cup b\), including doubled edges. For an integer \(q\ge g\), set
\[
 G_q(a,b)=q^{\ell(a,b)-g}.
\]
This is the normalized classical orthogonal Weingarten Gram matrix. It satisfies
\[
 e^{-g}I\preceq G_q\preceq3^g I.
\]
Here is an elementary proof with the normalization explicit. In counting-measure \(\ell^2([q]^{2g})\), put \(v_a(c)=q^{-g/2}\mathbf1_{\{c\text{ constant on }a\}}\). Their Gram matrix is \(G_q\). Restrict the colourings to those having exactly \(g\) fibres, each of size two. Different matchings then have disjoint supports, and the restricted Gram matrix is \(pI\), where \(p=(q)_g/q^g\ge g!/g^g\ge e^{-g}\). The common row sum of the full Gram matrix is \(\prod_{j=0}^{g-1}(1+2j/q)\le3^g\). Indeed, removing the last reference pair either removes a doubled edge, with loop weight \(q\), or joins its two partners into one of the previous \(g-1\) edges, with two insertion choices and no change in loop count. The row-sum bound proves the upper inequality. [Collins–Matsumoto, §2](https://arxiv.org/pdf/0903.5143#page=2)

More explicitly, \(w_a(c)=q^{g/2}(q)_g^{-1}\mathbf1_{\{\ker c=a\}}\) obeys \(\langle w_a,v_b\rangle=\delta_{ab}\). Its synthesis operator has norm \(p^{-1/2}\le e^{g/2}\), since its columns have disjoint supports. Thus enforcing equality of two independently supplied endpoint matchings need not introduce a factorial norm loss. It does not count their possible values.

In the physical problem the same \(m\) supplies the two unmarked strands and the required endpoint matching. Eliminating the unmarked transitions computes \(\lambda_m\) separately for each \(m\); it does not produce independent endpoint amplitudes. After giving weight zero to completions with closed bypass circuits, and for any remaining weights \(a_m\) assigned before the endpoint test, the natural matrix is \(A_{mn}=a_m\mathbf1_{\{n=\lambda_m\}}\). Its trace selects the fixed points. If a nonfixed row has nonzero weight, its diagonal is zero but an off-diagonal entry is nonzero, which is impossible for a positive semidefinite matrix. The Gram inequality therefore supplies no positive-semidefinite trace comparison for this operator. No bound on the physical signed sums \(S_P\) follows.

The direct path-switching cancellation also fails structurally. Fix one marked dart per spot and orient every physical edge; require both proposed matchings to join incoming to outgoing at all three slots. For two compatible face matchings \(m,m'\), their union decomposes into alternating components of lengths \(2k_i\). Relative to the chosen marked dart, both reversing phases send slot \(t\) to \(-t\) modulo three. Each alternating component therefore lifts to three alternating dart cycles. The quotient of the successor permutations on incoming darts has sign \(\prod_i(-1)^{3(k_i-1)}\), equal to the sign of the permutation changing the marked incoming-to-outgoing mates. Since a successor permutation on \(3g\) darts with \(c\) circuits has sign \((-1)^{3g-c}\), all accepted completions with these orientations and \(c=g\) have the same mate-permutation parity. A single transposition of mates cannot stay in the accepted class. Switching only one strand violates the physical face identification. This rules out that directed single-swap involution; it makes no assertion about general simultaneous changes or changed orientations.

Nor can the two unmarked strands be replaced by one independent local Gaussian selector in the natural occupancy basis. Installing both transitions or neither requires a four-terminal signature with \(F(\varnothing)=1\), \(F(1234)\ne0\), and all two-terminal coefficients zero. The Pfaffian identity
\[
 F(\varnothing)F(1234)=F(12)F(34)-F(13)F(24)+F(14)F(23)
\]
forbids this, including after eliminating internal Gaussian variables. This excludes that local replacement, not all possible global determinant formulas or changes of basis. The standard path identities and these local constructions have not evaluated the sum over common face mates. [Cai–Gorenstein, Theorem 1](https://arxiv.org/pdf/1303.6729#page=5)

