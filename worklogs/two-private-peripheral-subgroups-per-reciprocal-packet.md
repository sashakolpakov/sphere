# Two private peripheral subgroups per reciprocal packet

Let \(p\) be any fixed-point-free involution on \(n\) packet indices. There is a linear-size native table retaining the two numerical packet rosters and carrying the group

\[
  \mathop{*}_{\{r,s\},\ s=p(r)}
    \left(\langle a\rangle *
       (F(O_r,O_s)\times\langle T\rangle)\right).
\]

The letters \(a,T\) are private to each pair. For every packet \(k\), a fourth-link torus of 16 original bands carries the full subgroup \(\langle O_k,T\rangle\) up to conjugation. Consequently any bounded integer exponents \(m_k\) can be prescribed independently in the relations \(O_k=T^{m_k}\) at linear total cost. The remaining genus-\(n\) boundary and free pair letters matter for closing the construction.

## Native table and its two numbered lists

Use indices modulo \(2n\) on \(L,U,V,P\). For each \(i\), take the two squares

\[
 (L_{i+d},U_i,V_{j+d},Z_{i,d}),\qquad d=0,1.
\]

For even \(i\) use \(j=i, Z_{i,d}=P_{i+d}\). For \(i=2k+1\) use \(j=2p(k)+1, Z_{i,d}=O_k\). The following additions use \(e=2k\).

* Insert the digons \(U_e=U_{e+2}\) and \(P_{e+1}=P_{e+2}\) at every packet, including across the cyclic seam.
* Insert one square \((L_{e+1},U_e,V_{e+2},T_k)\) per packet.
* For each reciprocal pair \(r,s\), insert the two digons \(P_{2r+1}=P_{2s+1}\) and \(T_r=T_s\).

The first smoothing pairs slots \(01,23\) and the second pairs \(03,12\). In the first main chart the marked original \(L,U\) corners form the numerical cycle alternating \(L_i,U_i\). In the second, the original \(U,V\) corners form the numerical \(V\) cycle with packets in the pullback order under \(p\). A start and direction on each cycle recover the involution from the material \(U\) edges. The number of such ordered inputs is \((n-1)!!\). Marking these two types of corners has an exponential number of readings in a table of this size.

For the third rotation, tag each original incidence by the parity of \(i\) followed by \(d\). Use tags \(N,P\) on the two ends of the even \(U\) digons, \(C\) on internal \(P\) digons, \(X\) on the new squares, and \(D\) on the pair digons. The rotations of degree greater than two, written in cyclic order, are

| Label | Rotation |
|---|---|
| Even \(U\) | 00, 01, X, N, P |
| Odd \(L\) | 01, 10, X |
| Even \(V\) | 00, X, 11 |
| Odd \(P\) | 01, D, C |

In each main chart the even \(U\) comparison chords form a polygon on the outside of its numerical cycle. In the first chart the extra \(X\) chord duplicates the edge from \(U_e\) to \(L_{e+1}\). In the second it runs from \(U_e\) to the last \(V\) before \(U_{e+2}\), inside that interval of the comparison polygon. These drawings induce the listed rotations. Every auxiliary component in either chart contains just one reciprocal pair. Its rotation is the two-packet template, disjoint from the numerical polygon. The accompanying program checks these two finite rotations and the ordinary first/second square components by the cycle Euler formula.

## Integral native group

Orient each label from its second smoothing component to its first. The square row is \(l u^{-1} v z^{-1}\). Besides the two main poles, each pair has its own first and second auxiliary pole. The \(V\) edges run from the second main pole to the first auxiliary pole. The \(L\) edges run from the second auxiliary pole to the first main pole. The private \(P,O,T\) edges run between the two auxiliary poles. Gauge a main even \(U\) edge and, in each pair, \(V_{2r+1}\) and \(L_{2r+1}\) to the identity. They form a material spanning tree. Put \(v_r=1\) and \(v_s=a\). The even rows and the \(P\) digons give all \(P=1\) and \(L_j=V_j^{-1}\). The \(X\) rows and \(T\) digons give

\[
 V_{2k+1}=v_k,\qquad V_{2k+2}=v_k T.
\]

The first odd row gives \(U_{2k+1}=v_{p(k)} O_k^{-1} v_k^{-1}\). Substitution in the other odd row gives exactly \([O_k,T]=1\). Each substitution eliminates a defined generator. The only redundant even-\(U\) relation is the last comparison around its polygon. This gives the claimed free product independently of the numerical placement of the pairs.

## Bounded peripheral tori

Let \(A,B,C\) be the two smoothings and the listed material rotation. The corner chamber turns on the two directed endpoints of a band \(d\) are \(AC^{-1}(d)\) on the first shore and \(CB(d)\) on the second. Crossing the band interchanges its shores and reads its inverse on the first shore and its positive label on the second.

The torus for \(k\) has a five-corner main first-shore chamber at \(k\) and a two-corner one at \(p(k)\). Its main second-shore chambers have three corners at \(k\) and four at \(p(k)\). Finally it has one nine-corner chamber at each auxiliary pole of this pair. There are 16 bands and the unique odd \(O\) label in these chambers is \(O_k\). To verify the template for arbitrary indices, split the main rosters into the local intervals between consecutive even \(U\) germs. Their internal turns have the tags shown above. The 5, 2, 3 and 4 corner circuits each use a single such interval. Its adjacent even \(U\) endpoints supply distinct signed corners even when the next interval belongs to the same pair. The remaining two circuits use only the paired auxiliary components. Thus this list and all its band incidences are obtained by renaming the two-packet template, including for neighboring partners. Its six disks, sixteen bands and ten complementary faces give a torus. The cyclic even-\(U\) polygon also supplies a spherical link. The finite verifier traces every fourth link and its genus directly.

To compute the torus image, choose \(r=k\) in the tree gauge for this pair. Give the two numbered chambers at \(p(k)\) potential \(a\), and give the other four chambers potential 1. The signed letter on a directed band from \(c\) to \(c'\) has the form \(v_c O_k^i T^j v_{c'}^{-1}\) by the formulas above. Thus its based image is contained in a conjugate of the indicated rank-two abelian group. One finds the whole integral lattice by summing \((i,j)\) along a chamber spanning tree and looking at its remaining bands. The verifier performs this computation on the finite template and checks that the gcd of the two-by-two determinants is one. The torus subgroup therefore has the stated image, and its fundamental group maps isomorphically to that image. The primitive slopes \(O_kT^{-m_k}\) have bounded material representatives for bounded \(m_k\), since this is one 16-band template. Filling them preserves the original distinguished table inside the resulting triangulation.

For the remaining transfer issue one can already see a sign restriction on each filled factor. Its group is free on \(a,T\). Each old material edge carries a power of \(T\), a word \(aT^d\), or an inverse of one of these words. Ordinary paths in this generating set between a reduced word beginning in positive \(a\) and a word outside that cone pass through the identity. Both source and target main rosters at the second packet enter the positive cone, while their counterparts at the first packet have values \(T^d\) or \(T^d a^{-1}\). Thus independent bounded torus slopes preserve the obstruction to reading a pair by a common off-root component in this Cayley graph. Further relations or a different finite register would be needed to transfer the factorial count to spheres.

[Native verifier](verify_reciprocal_private_centre_table.py) · [Material spanning-tree and numerical-path convention](the-group-and-two-numbered-paths-of-the-split-odd-table.md)
