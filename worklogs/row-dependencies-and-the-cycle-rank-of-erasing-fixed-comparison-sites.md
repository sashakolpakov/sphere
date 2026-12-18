# Row dependencies and the cycle rank left by erasing fixed comparison sites

Use the four families \(W(P),W(RP),W(F),W(RF)\), where \(F=SP\). The following row identity needs no restriction on these permutations. Let \(X\) have the cycles of \(S,R\) as its two vertex sets and one edge for each site. Its number of components is \(\kappa\), and its cycle rank is \(\beta=h+\kappa-c(S)-c(R)\) on \(h\) sites. Work over any field. A cycle-row span consists of the sums of functions constant on the indicated cycles. Put
\[
 E=\langle W(P),W(RP)\rangle_{\rm row}
       \ \cap\ \langle W(F),W(RF)\rangle_{\rm row}.
\]

**Identity.** For \(L\in E\), write \(L_i=A_i+B_i=C_i+D_i\), where \(A,B,C,D\) are constant on cycles of \(P,RP,F,RF\) respectively. Set \(\Lambda_j=L_{P^{-1}j}\) and \(Z_j=B_j-D_j\). Then
\[
                 \Lambda_j-\Lambda_{S^{-1}j}=Z_{Rj}-Z_j .
\]
Indeed \(\Lambda_j=A_j+B_{Rj}\) and \(\Lambda_{S^{-1}j}=C_j+D_{Rj}\). Subtract and use \(A_j+B_j=C_j+D_j\). The displayed edge function sums to zero at every \(S\)-vertex by its left side, and at every \(R\)-vertex by its right side. It lies in the \(\beta\)-dimensional circulation space of \(X\), orienting its edges from one shore to the other. In particular, for a forest every \(\Lambda\) is constant on \(S\)-cycles.

### Distinct fixed-site insertions

To a core \(P,F,R\) add \(m\) new sites \(e_i\) fixed by \(R'\). Insert \(e_i\) after \(s_i\) in \(P\) and after \(u_i\) in \(F\). Assume all \(2m\) sites \(s_i,u_i\) are distinct. Take \(S'=F'(P')^{-1}\). Let \(b,b'\) denote the dimensions of the abelianization over the field before and after insertion.

There is an exact linear formula
\[
   b'= b+m-
      \operatorname{rank}\big(E\longrightarrow {\mathbb k}^m,\
              L\longmapsto (L_{u_i}-L_{s_i})_i\big).
\]
Indeed put \(z_i=x_{e_i}\) and \(y_{s_i}=x_{s_i}+z_i\) additively. The \(P',R'P'\) rows become exactly their old rows on the \(y\)'s. The \(F',R'F'\) rows have, in addition, \(+z_i\) after \(u_i\) and \(-z_i\) at \(s_i\). No row is gained or lost. A coefficient vector giving an old linear dependency restricts on the second pair of families to some \(L\in E\), and every \(L\in E\) occurs this way. The extra column function on these dependencies is precisely the displayed difference.

Let \(\Gamma\) have the old \(S\)-cycles as vertices, with an edge from the class of \(a_i=Ps_i\) to the class of \(d_i=Pu_i\). Write \(\gamma\) for the rank of its incidence matrix, counting loops with zero column. The preceding identity bounds the evaluation rank by \(\beta+\gamma\). Indeed the differences of \(\Lambda\) along \(S\) have image dimension at most \(\beta\); on the kernel of those differences the evaluations factor through the ordinary incidence matrix of \(\Gamma\). Thus
\[
                         b'\ \ge\ b+m-\beta-\gamma .
\]

### The necessary equality for a successful final coset table

Assume the final \(S',R'\) chart has tree incidence and \(b'=0\). Without the new names its black rotation is \(S\tau\), where \(\tau=\prod_i(a_i\,d_i)\). In fact \(a_i\to S d_i,\ d_i\to e_i\to S a_i\), with all other old arrows unchanged. Let \(q\) be the count of orbit joins when applying the disjoint transpositions of \(\tau\) to \(S\). Their number of splits is \(m-q\).

The final tree requires
\[
                  m=2q+\beta-\kappa+1 .
\]
This follows by substituting \(c(S')=c(S)+m-2q\) and \(c(R')=c(R)+m\) in the Euler equality for \(h+m\) sites. Connectivity also requires \(q\ge\kappa-1\): a split cannot connect old neutral components, and each join can connect at most two. Further, \(\gamma\le q\), since every time an edge of \(\Gamma\) first connects two previously separate classes of old \(S\)-cycles it joins two different current cycles. The linear bound gives \(m\le\beta+\gamma\le\beta+q\). Consequently
\[
             q=\gamma=\kappa-1,\qquad m=\beta+\kappa-1,\qquad b=0 .
\]
All these conditions are necessary for a trivial nonabelian group. The quotient by the new letters is the actual old four-family group, so nonabelian triviality of the final group additionally forces triviality of the core.

In particular a connected core can support only splits: the \((Ps_i,Pu_i)\) chords must be noncrossing within individual old \(S\)-cycles. Their oriented partial matching has at most exponentially many descriptions on \(h\) sites, and it determines all registrations by \(P^{-1}\). A previously complementary, connected core has \(\beta=0\), hence supports no such nonempty insertion with complementary successful endpoint.

For a forest core, each of the \(\kappa-1\) pairs must join distinct neutral components. If the full old group is trivial, \(P\) preserves each old neutral component. To see this, give its components independent potentials \(p_C\). The assignment \(x_i=p_{[i]}^{-1}p_{[Pi]}\) telescopes in all four old systems, so crossing components by \(P\) would give a nontrivial image. This describes why in this forest case standalone components can be attached along a tree; identification of repeated isomorphic components must still be accounted for in an unmarked count.

To apply the condition by deletion, take \(R'\)-fixed sites in a final successful chart and remove their occurrences from the \(P',F'\) cycles. Require their two predecessors to be distinct old sites and all those predecessor pairs to be disjoint. The [permutation check](verify_neutral_component_formula_at_fixed_sites.py) tests all tree charts on a fixed clock through degree six with zero binary abelianization. It encounters 28,602 single deletions leaving a connected unicyclic core and 4,763 leaving a two-component forest. For two simultaneous deletions it checks all three possible \((\kappa,\beta)\), namely \((1,2),(2,1),(3,0)\).
