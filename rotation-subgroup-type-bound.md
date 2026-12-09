# An upper bound for planar peripheral actions with arbitrary finite-factor stabilizers

In the original group \(\Gamma=A_4*_{C_3} S_3\), the number of actual index-\(n\) subgroups whose peripheral action has only planar dessin components is at most
\[
             n^{n/24}\exp\!\big(O(n\log\log(n+3))\big).
\]
In every quotient \(G_L=[3,3,L]^+\) with \(7\le L<\infty\), this bounds all finite-index subgroups \(H\) whose compact core has underlying boundary a union of spheres, including every \(H=T(H)\) and every \(H\) with zero rational first Betti number. The constant is absolute and independent of \(L\). At each fixed finite \(L\) the bound also applies to their abstract isomorphism types, which differ from their actual subgroup counts by at most the factor \(2n\). The unrestricted virtually free parent has subgroup-growth coefficient \(1/12\). The estimate permits fixed points of the finite parabolic groups in the coset action. The sharper existing bound for the sector free on both finite factors still applies to ordinary sphere triangulations. [Rigidity and symmetry weights](coxeter-subgroup-isomorphism-types.md) · [Boundary duality](sphere-coxeter-quotient.md) · [Finite-amalgam coefficient](subgroup-growth-review.md)

## A planar bound in terms of the number of tetrahedron orbits

Write \(A=\langle a,b\rangle=A_4,\ B=\langle a,t\rangle=S_3,\ E=\langle a\rangle=C_3\), with \(b\) of order three, \(t\) of order two, and \(p=b^{-1}t\). In a finite transitive \(\Gamma\)-set let \(m\) be the number of \(A\)-orbits. Split the \(\langle b,t\rangle\)-set into its transitive components. Regard each as an oriented dessin by taking the \(b\)-cycles as vertices with cyclic order given by \(b^{-1}\), pairing darts by \(t\), and ending a fixed dart of \(t\) in a leaf. If all these maps are planar, the actual subgroup count at given \(n,m\) is at most
\[
                     n^{m/3}\exp\!\big(O(n\log\log(n+3))\big).
\]
For a \(G_L\)-action the dessins lie on the underlying covers of the boundary turnover: the three orbifold generators have orders \(3,2,L\), with product one after choosing inverses. Their cyclic orders give the map on the underlying closed surface, including sheets fixed by an elliptic generator. Spherical underlying boundary therefore gives the planar hypothesis.

Each transitive \(A\)-orbit is modelled by the oriented flags of one tetrahedron modulo a subgroup \(D\le A_4\) of its rotation group. Before quotienting, the twelve flags are pairs (corner, face containing it). The \(a\)-cycles correspond to faces and the \(b\)-cycles to corners. After quotienting, \(E\)-orbits are face orbits and \(b\)-cycles are corner orbits. Fix a representative tetrahedron with four numbered corners for each local orbit. A face in the representative has three flags. For an \(E\)-orbit of length one these flags all give the same dart, and for length three they give three different darts. Faces in the same local \(D\)-orbit have the same multiset of three corner orbits, with multiplicities.

Since \(t a t=a^{-1}\), choosing the extension to \(B\) amounts to matching local \(E\)-orbits in pairs of the same size, or retaining a single orbit on which \(t\) acts. For a pair the matching map reverses the cyclic actions and determines \(t\) on both orbits. For an orbit retained singly, \(t\) reverses the cyclic action internally. There are at most three maps once each partner or single orbit is specified.

Partition the \(b\)-cycles into clusters of size at most \(D_0\), cutting \(O(n/\sqrt{D_0})\) adjacencies from \(t\). This is the bounded-degree planar separator argument on the vertices of all the dessins, of degree at most three. Fixed darts introduce no adjacency between different vertices. Call a matched pair of face orbits exceptional when a \(t\)-identification across the pair crosses a cut. Each exceptional pair uses its own cut adjacency. A good pair's two representative faces have identical multisets of three corner clusters. For a length-three face this follows from its three matched darts. For length one all three entries on each side are the cluster of its single dart. Singly retained orbits will be specified separately. [Planar separator proof](planar-link-growth.md#partitioning-the-vertex-links)

Give each cluster up to four slots with independent uniform colours among \(q=\lceil n^{1/3}\rceil\) values. For every numbered representative tetrahedron record the partition of its four corners by cluster, together with four colours. A cluster occurring \(j\) times contributes its first \(j\) slots. For each representative face with multiplicity \(i\) of a cluster, its fingerprint uses that cluster's first \(i\) slot colours. This uses three distinct slots per face and is computable from the local record. Every good pair has equal fingerprints. Each cluster appears on at most \(4D_0\) corners across all representatives, since a corner orbit contains at most four corners. It appears in \(O(D_0)\) fingerprints. Disjoint-cluster pairs of distinct face orbits have fingerprint collision probability at most \(6/q^3\). The expected number of compatible pairs is \(O(n(D_0+1))\), so some colouring meets this bound.

In addition to the records on \(m\) labelled blocks, specify their bounded-size rotation-subgroup models and the singleton and exceptional flags. Select at most \(O(n)\) good pairs from the \(O(n(D_0+1))\) compatible pairs at cost \(\exp(O(n\log(D_0+1)))\) by the binomial bound. The exceptional pairs cost \(n^{O(n/\sqrt{D_0})}\). The maps for all \(B\)-orbits cost \(\exp(O(n))\). These data reconstruct the \(A\)- and \(B\)-actions on the same set, including their common \(E\)-action. No list of global cluster identities is needed.

A transitive action has automorphism group of size at most \(n\). Each unbased class therefore gives at least \(m!/n\) different block-labelled actions before colouring, even if local model identifications have additional choices. Distinct reconstructed labelled actions have disjoint codes. Passage to actual subgroups costs at most a further factor \(n\). Since \(n/12\le m\le n\), Stirling gives \(q^{4m}/m!\le n^{m/3}\exp(O(n))\). Choose \(D_0=\max(2,\lceil\log^2(n+2)\rceil)\). This proves the bound.

## Combining the two estimates

Let \(f\) be the fraction of sheets fixed by \(E\), and let \(\alpha,\sigma,\eta\) be the numbers of \(A,B,E\)-orbits divided by \(n\). Then
\[
  \eta=(1+2f)/3,\qquad
  \alpha\ge 1/12+2f/3,\qquad
  \sigma\ge 1/6+f/3 .
\]
These follow by checking the five possible transitive \(A\)-actions and the four possible transitive \(B\)-actions, then adding their contributions with weights proportional to their degrees. On \(A/D\) the pairs (fixed fraction, reciprocal degree) for \(D=1,C_2,C_3,V_4,A\) are \((0,1/12),(0,1/6),(1/4,1/4),(0,1/3),(1,1)\). On \(B/D\) for \(D=1,C_2,C_3,B\) they are \((0,1/6),(0,1/3),(1,1/2),(1,1)\).

With local orbit multiplicities prescribed and compatible on \(E\), the mass of all diagrams is \(|C_E|/(|C_A||C_B|)\), where \(C_D\) denotes automorphisms of the appropriate local \(D\)-set. Choose one equivariant identification of the \(E\)-sets and divide by the two relabelling groups. Restricting to connected diagrams reduces the mass, and multiplying the connected mass by \(n\) counts actual subgroups. For a fixed finite group on \(s\) orbits, \(\log|C_D|=s\log n+O(n)\) uniformly: each orbit type contributes a multiplicity factorial and a bounded-order factor per copy. There are polynomially many local profiles. This gives the independent bound \(\exp(O(n)) n^{(\eta-\alpha-\sigma)n}\) for any one profile. [Finite-factor action types](https://arxiv.org/abs/1105.1297) · [Specialization to these groups](subgroup-growth-review.md)

The preceding planar count on individual tetrahedron orbits already gives \(1/20\). If \(f\le1/10\), then
\[
 \min(\alpha/3,\eta-\sigma-\alpha)
     \le (\eta-\sigma)/4 \le 1/24+f/12\le1/20 .
\]
If \(f\ge1/10\), then \(\eta-\alpha-\sigma\le1/12-f/3\le1/20\).

## Pairing the length-one face orbits first

Write \(un\) for the number of one-sheet \(B\)-orbits. Among the \(fn\) length-one \(E\)-orbits, \(un\) are individually retained by \(t\); the rest occur in pairs. Within each \(A\)-block there is at most one length-one \(E\)-orbit. Only \(A/C_3\) and \(A/A\) have one. Hence the two-block identifications at paired length-one face orbits form a matching on the \(A\)-blocks. Group each matched pair into a single unit. All internal identifications of its length-one ports are unique on the darts. A one-block or two-block unit has a bounded-size model, including which length-one faces are paired or retained internally. The number of units is \(m'=(\alpha-(f-u)/2)n\), between \(n/24\) and \(n\).

Use the same partition and colours on the corner orbits. Only length-three \(E\)-orbits remain as external face positions. A two-block unit of type \(A/C_3,A/C_3\) has exactly two such positions. In either representative tetrahedron the three rotated base corners occupy one corner orbit and the apex occupies another. Its ordinary face position has two base corners and one apex. The internal singleton identification links the base-corner dart in one tetrahedron to the base-corner dart in the other. Unless this adjacency crosses a cut, the two ordinary face positions thus have cluster multisets \(\{J,J,K_1\}\) and \(\{J,J,K_2\}\). The three-slot sets of the two positions have union of size at most four: both contain \((J,1),(J,2)\), and each has one further slot. This includes coincidences among \(J,K_1,K_2\). A unit containing \(A/A\) and another matched block has at most one external position. For the \(O(n/\sqrt{D_0})\) internally exceptional units, at most six colours are needed. Unpaired blocks still require at most four. In every unit the partition and ordering telling which of its at most eight local corner occurrences share a cluster cost a bounded number of choices per unit. Shared-cluster and independent-collision bounds remain valid since the original corner orbits and the external fingerprints have not changed.

The identical coding proof now needs at most \(4m'+O(n/\sqrt{D_0})\) colours. A transitive action has at most \(n\) automorphisms, and the pairing of length-one ports is intrinsic, so allowing \(m'!\) unit labellings gives at least \(m'!/n\) distinct labelled diagrams per unbased action. Its net exponent in base \(n\) is at most
\[
             \tfrac13\bigl(\alpha-(f-u)/2\bigr)n
\]
up to the same exponential error in \(n\log\log(n+3)\). Finally \(\sigma\ge1/6+f/3+u/2\), since the one-sheet \(B\)-type exceeds the previous linear lower bound by \(1/2\) per sheet. Taking the lesser of the new exponent density and \(\eta-\sigma-\alpha\) gives
\[
 \min\big\{(\alpha-(f-u)/2)/3,\eta-\sigma-\alpha\big\}
 \le \frac{\eta-\sigma-(f-u)/2}{4}
 \le \frac{1-f}{24}.
\]
Sum over the polynomially many finite-factor profiles to prove the stated \(1/24\) bound. The strongest possible multiplicities for this numerical optimization require \(f=0,\ \sigma=1/6,\ \alpha=1/8\). No lower bound realizing equality is asserted. The proof estimates a planar-boundary superset of the torsion-generated subgroups; a further estimate must retain the global sphere condition to prove exponential growth.

## Orientation-preserving automorphisms

Suppose the orientation-preserving deck group \(N_{G_L}(H)/H\) has order \(d\). Put \(K=N_{G_L}(H)\) and \(m=[G_L:K]=n/d\). Each underlying boundary component of \(D/K\) is the quotient of a sphere of \(D/H\) by its stabilizer in that finite deck group. The stabilizer preserves the induced surface orientation, and the quotient is again a sphere, by Riemann–Hurwitz. Thus the planar bound applies to \(K\), including when the underlying manifold of \(D/K\) has nontrivial fundamental group.

For each such \(K\) the candidates \(H\) are normal kernels of order-\(d\) quotient maps. Schreier's bound gives \(O(m)\) generators of \(K\), so a fixed quotient has at most \(d^{O(m)}\) maps. A finite group of order \(d\) has at most \(\log_2 d\) generators; the finite-group count of Lubotzky–Segal therefore bounds the number of isomorphism types by \(\exp(O((\log(d+1))^3))\). Consequently the number at specified \(n,d\) is at most
\[
 m^{m/24}\exp O\!\left(m\log\log(m+3)+m\log(d+1)+(\log(d+1))^3\right).
\]
This bound is uniform over divisors \(d\mid n\). Summing over \(d\ge c\log(n+1)\) gives \(\exp(O_c(n))\) for every fixed \(c>0\). With \(n=12N\), the number of orientable manifold triangulations with orientation-preserving automorphism group of order at least a fixed \(d_0\ge2\) is at most \(N^{N/(2d_0)}\exp(O(N\log\log(N+3)))\). Here no edge-degree bound is needed. Apply the planar action estimate directly in \(\Gamma\), where the flag correspondence identifies the orientation-preserving automorphism group with the deck group. Vertex stabilizers in that group act by orientation-preserving symmetries of the spherical links, so the quotient dessins remain planar. An orientation-reversing automorphism on its own gives no improvement from this estimate. [Lubotzky–Segal, Theorem 2.6](https://math.huji.ac.il/~alexlub/BOOKS/subgroup%20growth/subgroup%20growth.pdf#page=52) · [Flag correspondence](audit-group.md) · [Automorphisms at finite \(L\)](coxeter-subgroup-isomorphism-types.md)

The logarithmic threshold also follows from the unrestricted finite-amalgam coefficient \(1/12\) and the same normal-kernel estimate, without any boundary condition. The planar improvement changes the leading coefficient at fixed \(d_0\). In particular a nonidentity orientation-preserving automorphism gives a count of at most \(N^{N/4+o(N)}\), whereas all connected orientable manifold triangulations have count \(N^{N/3+o(N)}\). Their ratio is at most \(N^{-N/12+o(N)}\). [Unrestricted subgroup coefficient](subgroup-growth-review.md) · [Orientable lower bound](branched-lower-bound.md)
