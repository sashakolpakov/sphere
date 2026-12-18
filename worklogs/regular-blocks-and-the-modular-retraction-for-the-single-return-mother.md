# Regular blocks and the modular retraction for the single-return mother

Consider Λ = A₄ ∗_{C₂} V₄ with generators x,h in A₄ and y,h in V₄. Use the presentation

    x³=h²=y²=(x⁻¹h)³=(hy)²=1,             v=yx⁻¹.

Call a finite-index subgroup H successful if its first returns of v, transported from all sheets, normally generate H. The application to sphere counting uses actions free on the vertex factors. Both conclusions below apply without that restriction. [Single-word reduction from the flag mother](one-peripheral-word-between-two-planar-modular-actions.md)

## The maximal regular quotient

Let p be the gcd of the cycle lengths of v on Λ/H. The largest regular quotient of this coset action is Λ/⟨⟨H⟩⟩. It equals Λ/⟨⟨vᵖ⟩⟩, since inside Λ all the peripheral elements are conjugates of the powers for the individual cycles, and inside the cyclic group those powers generate ⟨vᵖ⟩.

The possibilities for p are one, two or three. The three regular quotients have orders 1, 24 and 96 respectively. At p=1 imposing y=x forces both to be trivial, and then h is trivial. For p≥2 take four involutions with one central generator joined to three tips of pairwise product orders 3,3,p. Distinct tips commute. The even subgroup is exactly Λ/⟨⟨vᵖ⟩⟩. With t₀ the first tip, use x=t₀t_center, h=t₀t_tip2, y=t₀t_tip3. Rewriting pairwise products on the two cosets gives the displayed presentation with the additional relation vᵖ. Equivalently, adjoining t₀ acting by inversion on each of these three named generators recovers the four-involution presentation.

At p=2 the full Coxeter group is of type A₃ × A₁ and its even subgroup is S₄. At p=3 it is of type D₄, whose even subgroup has index two in the group of even sign changes and arbitrary permutations on four coordinates, hence order 96. [Davis, types A and D](https://people.math.osu.edu/davis.12/second_edition.pdf#page=106)

For the cutoff set c₁=c₂=1/2 and c₃=cos(π/p). Form a symmetric matrix with diagonal one, entries −cᵢ at the three central-tip pairs and zero at the other pairs. On its four basis vectors use involutions sᵢ(eⱼ)=eⱼ−2Bᵢⱼeᵢ. Each pair satisfies the required power by its two-by-two matrix on the pair's coordinate span and the common fixed complement. Put u=e_center, v₀=∑cᵢe_tipᵢ and D=∑cᵢ². The product s_center s_tip1 s_tip2 s_tip3 has columns (4D−1,2) and (−2D,−1) on (u,v₀). Its determinant is one. At p=4 it is a nonidentity unipotent. At p>4 its trace exceeds two. In both cases this even word has infinite order, impossible in a finite regular quotient.

If every v-cycle has the very same length p, the entire action is regular. Indeed vᵖ acts trivially everywhere and its normal closure is then contained in H, giving H=⟨⟨vᵖ⟩⟩. The p=2 and p=3 regular actions realize the return condition directly. The vertex factors inject, as seen from the standard parabolics on the first three nodes and on the three tips.

## Which modular coset actions can underlie a lift

The retraction Λ→J=C₃∗C₂ fixes x,y and kills h. The kernel acts on the tree of the amalgam defining Λ. Its quotient tree is the free-product tree of J, since the edge group maps trivially. The local groups of the kernel are the Klein four kernel of A₄→C₃, the order-two kernel of V₄→C₂, and C₂ on the edges. At bivalent vertices both incident edge maps are isomorphisms. After suppressing these vertices the kernel is a tree of Klein four groups over the trivalent tree. At each vertex the three incident edge stabilizers are the three different order-two subgroups, permuted cyclically by x. In a coset action free on the vertex factors, each vertex group partitions the sheets into quadruples, and adjacent quadruple partitions share the matching specified by their common involution.

Let P be the image of H in J. On its b cosets take the rotations x⁻¹ and y, including singleton cycles. For each v-cycle at this level let gⱼ be the gcd of the relative lengths of the v-cycles above it, namely upstairs lengths divided by that block-cycle length. Mark each fixed point of x with order 3 and each fixed point of y with order 2. In a successful action the rotations give a genus-zero bipartite map. Among the fixed-point marks and the values gⱼ greater than one, at most two entries can occur. If two occur, their orders are coprime.

For the proof form the bipartite graph on x- and y-orbits, with one edge per sheet. Its boundary cycles correspond to v. The free-product Schreier presentation gives a free group on graph circuits and a cyclic factor of the indicated order at each marked vertex. A boundary word records one turn at every marked corner it passes. This also gives a direct construction of the peripheral presentation: replace every cyclic vertex by a disk with one boundary attachment per incident edge, adding a puncture at a fixed vertex. Join the attachments by strips in their cyclic orders. The loop around a puncture is the fixed-generator step and has the indicated order. The other boundary loops are the v-cycles. Eliminating a primal and a dual spanning tree gives handle commutators and one product relation involving the puncture and boundary loops. Imposing powers gⱼ of the boundary loops produces the presentation with cone generators of the listed orders. Success forces this quotient to be trivial since H maps onto P. The handle generators survive in abelianization if the genus is positive. With three or more remaining cone generators, retain three and kill the others. The resulting triangle group is nontrivial: it is the even subgroup of the pair-product presentation on three involutions, and the same matrices as above, with off-diagonal entries −cos(π/mᵢⱼ), realize each required pair order. With two cone generators the quotient is cyclic of order their gcd.

The underlying modular block diagrams have exponential inventory, since a rooted planar map can be encoded by its spanning plane tree and a noncrossing pairing of the remaining edge ends in the contour of that tree. The quadruple partitions over those diagrams still enter the full stabilizer test.

## Lower-bound transfer with a finite quadrilateral group

For a transitive d-sheet action free on the vertex factors with both modular diagrams planar, let N_H be the normal closure in its stabilizer H of the transported first returns of v. The group H/N_H is precisely the quadrilateral presentation on the common face cycles. Let E(d,m) count conjugacy classes of these actions for which this group has finite order m. Then

    E(d,m) ≤ (dm)^(floor(log₂ m)) J_(dm)
           ≤ 1152 dm (dm)^(floor(log₂ m)) S_(24dm).

Here J is the positive single-return inventory with both modular diagrams planar. This version of the [finite-filling argument](counting-finite-fillings-via-sphere-covers-of-the-barbell.md) takes place wholly in Λ.

Indeed [Λ:N_H]=dm. The v-cycles lift without changing periods: every old return, at every access path, lies in N_H, and no shorter return could fix its projected sheet. Their transports in the new action normally generate N_H since the m choices of a coset above the old basepoint supply all H-conjugates up to N_H-conjugacy. Each individual modular diagram also lifts as disjoint copies of its old components. Its local stabilizer is normally generated by its face returns because the action is free on the factors and the component is planar. Thus the new action is counted by J_(dm).

For a fixed subgroup N_H, the possible supergroups H give subgroups of order m in its normalizer modulo N_H. The latter has order at most dm, and every group of order m is generated by at most floor(log₂ m) elements. Fixing a representative of the conjugacy class of N_H therefore gives the stated upper bound on the inverse multiplicity. The second inequality is the native transfer.

In particular, exp(Ω(d log d)) inequivalent paired diagrams with quadrilateral group of order at most o(log d) would already give the superexponential sphere lower bound. Pigeonhole m in its allowed range and divide the logarithmic inequality by 24dm. This criterion requires control of the order of the whole group; its abelianization alone gives no upper bound on m.
