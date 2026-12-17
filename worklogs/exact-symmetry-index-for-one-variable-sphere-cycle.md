# Where the multiplicity of one variable cycle comes from

Freeze two permutations \(A,C\), all cycles of \(B\) off a specified nonempty set \(D\) of size \(h\), and require \(B|_D=\rho\) to be one full cycle. Assume one choice gives a connected sphere. Let \(B_0\) be the frozen permutation extended by the identity on \(D\). Form
\[
 \alpha=\big((A^{-1}B_0)|_D^{\rm first\ return}\big)^{-1},\qquad
 \gamma=\big((C^{-1}B_0)|_D^{\rm first\ return}\big)^{-1}.
\]
Let \(Z=C_{S_D}(\alpha,\gamma)\) and \(H=\operatorname{Aut}(A,B_0,C;D)\) on all sheets. Its action on \(D\) embeds \(H\) in \(Z\). If every successful completion generates the natural symmetric group at degree at least three, the number \(F\) of inequivalent successful orders in this frozen datum is exactly
\[
       F=\frac{m}{h}\,[Z:H],                                         \tag{1}
\]
where \(m\) counts simultaneous conjugates of \((\alpha,\gamma)\) that are both noncrossing in a fixed circular order on \(h\) sheets. In particular \(1\le m\le\operatorname{Cat}_h^2\). Inequivalent orders here are counted with the variable part distinguished; in the [prime marker reduction](one-variable-cycle-in-the-prime-symmetric-sphere-sum.md) it is the unique long part and the marker guarantees full symmetric image. In general forgetting the distinguished part costs at most the total degree. For other transitive images the right side bounds the number of all successful marked-part classes from below, and multiplying it by the degree bounds it from above.

### The two boundary permutations

In the \(AB_0\) pair map the \(D\)-parts of \(B_0\) are individual leaves, obtained by detaching the single \(B\)-vertex of a planar witness. This gives planar components. Put \(k\) equal to the number of these components meeting \(D\), and \(l=c(\alpha)\), the number of their mixed faces meeting \(D\). Each occupied component has at least one occupied face. Multiplication of \(A^{-1}B_0\) on the right by \(\rho\) preserves the mixed cycles disjoint from \(D\), and changes the first return on \(D\) to \(\alpha^{-1}\rho\). The number of \(B\)-vertices falls by \(h-1\) and the component count falls by \(k-1\). Euler's formula for planarity is therefore
\[
                 c(\alpha^{-1}\rho)=h+l+1-2k .
\]
Transposition distance to the full cycle gives \(c(\alpha^{-1}\rho)\le h+1-l\). As \(l\ge k\), a witness forces \(l=k\). There is one occupied face in every occupied component. A new order passes the planar test exactly when \(\alpha\) lies between the identity and \(\rho\) in transposition distance, or equivalently is noncrossing in its circular order with the indicated orientations. The same gives the condition on \(\gamma\). The \(AC\) map is unchanged, and the [three-partition group](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md) is the same as for the witness. Every order passing both tests is a sphere. [Geodesics and noncrossing permutations](https://doi.org/10.1016/S0012-365X(96)00139-2)

Send \(\rho\) by a relabelling of \(D\) to the fixed numerical cycle. Each good \(\rho\) has \(h\) such relabellings. Each admissible image pair of boundary permutations has \(|Z|\) relabellings giving that image. Thus there are \(m|Z|/h\) good named orders. Any exterior automorphism commutes with both boundary permutations on \(D\). One fixing \(D\) pointwise centralizes every completed triple and fixes a sheet, hence is the identity by transitivity. On full-symmetric completions \(H\) acts freely. More generally each stabilizer has order at most the degree. This proves (1).

### A sphere forces connected boundary in each exterior component

Let \(K_0\) be the triangle complex of the exterior. Inside it let \(L\) consist of the \(h\) distinct \(B_0\)-edges belonging to the singleton parts in \(D\), with their endpoints. The two vertex classes of this graph are the occupied \(AB_0,CB_0\) components. By the one-face calculation their incident sheets are precisely the cycles of \(\alpha,\gamma\). Hence the components of \(L\) are the orbits of \(\langle\alpha,\gamma\rangle\).

The completed partition complex is the pushout replacing \(L\) by one directed interval, identifying all initial ends and all terminal ends. These are exactly the new part and pair-component identifications. The inclusion \(L\to K_0\) is cellular and a cofibration. Replacing the interval by a point gives a homotopy-equivalent pushout, the quotient by \(L\), equivalently the cone attachment. Each component of \(K_0\) meets \(L\) by transitivity after completion. Joining these components to the cone gives a graph of spaces with one incidence edge per component of \(L\). Its fundamental group surjects onto the free group of rank \(\kappa(L)-\kappa(K_0)\) by killing the vertex groups in van Kampen's presentation. A sphere forces equality. **The boundary pair is transitive on the occupied sites of each exterior component.**

With equality the graph of spaces is a tree. The completed group is the free product, over exterior components, of their groups modulo the normal closure of their one boundary graph group. Each such quotient is trivial for a sphere witness. On the \(D\)-sites of any one exterior component take the first return of a witness order \(\rho\). Both boundary permutations remain noncrossing there, and the local cone attachment has exactly the corresponding quotient group. Completing this component therefore gives a sphere in its own degree.

### The only factorial factor

Write \(E\) for an isomorphism type of exterior component with its named rows and distinguished subset, and \(\tau=\partial E\) for its connected two-permutation boundary type. Write \(m_E,m_\tau\) for their multiplicities and \(h_\tau\) for the boundary size. The centralizers decompose over the transitive components, giving
\[
 [Z:H]=
 \underbrace{\prod_\tau\frac{m_\tau!}{\prod_{E:\partial E=\tau}m_E!}}_{\displaystyle M}
 \prod_E\left(\frac{|\operatorname{Aut}(\partial E)|}
                    {|\operatorname{Aut}(E)|}\right)^{m_E}.
\]
Restriction to the boundary is injective per exterior component: a commuting permutation fixing one of its sheets is the identity there. The connected boundary automorphism group has order at most \(h_\tau\). The second product is therefore between 1 and \(2^h\), and
\[
                     M/h\ \le\ F\ \le\ 32^h M .
\]
For a connected exterior the sharper \(F\le\operatorname{Cat}_h^2\) follows from (1). Up to exponential factors every superexponential single-cycle fibre would have to permute inequivalent exterior components carrying the same boundary action. Arbitrary nestings and interleavings on a shared connected exterior contribute at most exponentially, with no length restriction on conjugate words.

For the [flag library](one-variable-cycle-in-the-prime-symmetric-sphere-sum.md), both boundary permutations coincide. On each donor's designated two sheets they are the transposition. The \(B\)-part has degree two in each old pair map \(AB,CB\) and lies on a cycle in both. In \(AB\) the local chart is regular tetrahedral and edge transitive with minimum degree two, and in \(CB\) each component is a cycle. Splitting that vertex into two leaves leaves its neighbours connected. Each occupied component has one boundary face on those two leaves. The full exterior donor stays connected, since the old \(B\)-steps on this pair can also be joined through the surviving \(AB_0\) component. Each padding site and the marker contributes a singleton boundary. Put \(q=1+\#\{\text{padding sites}\}\) and \(h=2d+q\). Let \(a_j\in\{1,2\}\) count automorphisms of the \(j\)-th exterior donor preserving its distinguished pair. Distinct old triangulations give distinct exterior types, since restoring the two-sheet transposition recovers the original donor. The marker differs from all padding. Thus the whole prime symmetric fibre, allowing **all** cyclic orders on the variable part, has size
\[
   F=\frac{q}{h}\binom{h}{2d}\operatorname{Cat}_d\,d!
              \prod_{j=1}^d\frac{2}{a_j}.
\]
Indeed \(m=\binom{h}{2d}\operatorname{Cat}_d\) counts noncrossing partial matchings, \(|Z|=2^d d!q!\), and \(|H|=(q-1)!\prod_j a_j\). This refines the \(d!\) lower bound after all relabellings. The factorial still comes from a library charged at its full size.

### The unconditional upper bound loses a logarithm

Uniformly in every witnessed frozen datum on \(p\) sheets,
\[
                     \log F=O\!\big(p\log\log(4+p)\big).
\]
More precisely let \(A(x)=\max_{1\le j\le x}\log(1+S_j)/j\). Then
\[
                     \log F\le 2p A(2\lceil\log(2+p)\rceil)+O(p).
\]
This also bounds all transitive sphere completions with an arbitrary image: their possible extra orbit-stabilizer factor is at most \(p\).

To bound \(M\), list the chosen sequence of exterior types within each boundary type in a fixed order of the boundary types. The frozen datum supplies the entire multiset. For a component of size \(s>\lceil\log(2+p)\rceil\), specify its type by its index in the inventory of at most \(p\) types, costing \(O(s)\). For smaller \(s\), the exterior type is recoverable from an actual sphere table on \(s\) sheets with one marked \(B\)-part: open that part to singletons and retain its sheet set. The local completion above supplies such a witness. Therefore at a fixed size there are at most \(48s S_{2s}\) exterior types. Use the index among these types, with a self-delimiting size field costing \(O(\log(2+s))\). Summing over components costs at most \(2p A(2\lceil\log(2+p)\rceil)+O(p)\). The factors outside \(M\) in (1) cost \(O(p)\). The elementary face-pairing bound \(\log(1+S_j)=O(j\log(2+j))\) gives the unconditional estimate.

This is a per-datum bound even in the universal single-cycle sector. The factorial library reduction chooses \(p\) of order \(N S_N\); substituting the estimate at that degree does not give an \(O(N)\) bound on \(\log S_N\). Both the rate loss and the size charged by the inverse reduction matter here.

The [verifier](verify_symmetry_index_of_one_variable_cycle.py) checks the two boundary tests against native sphere recognition and the centralizer count against all named orders in every witnessed frozen datum through degree four. At degree four alone this comprises 14,098 such data and 18,096 choices of order. The 29-sheet prime library gives 3,360 successful named orders and exactly 140 inequivalent spheres as coloured permutation tables, with both donor automorphism groups of order two.
