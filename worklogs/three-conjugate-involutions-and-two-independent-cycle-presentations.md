# A coset action with three conjugate involutions

Let \(n\) be an involution on \(d\) sites and let \(A,C\) be arbitrary permutations that act transitively together with \(n\). Put
\[
       n_0=n,\qquad n_1=A n A^{-1},\qquad n_2=C n C^{-1}.
\]
There is a linear-size imprimitive realization whose point-stabilizer quotient \(G\) is obtained by filling all first returns of
\[
             A,\ C,\ n,\ n_0n_1,\ n_0n_2,\ n_1n_2.
\]
A trivial quotient gives a sphere. The [fixed comb transfer](exact-four-word-stabilizer-test-for-two-independent-monogon-jumps.md) bounds the number of conjugacy classes of inputs giving one unmarked output by a polynomial in the degree. The mother is \(F(A,C)*C_2(n)\).

Use the comb pairing \((01)(23)\) and outer phase 11. In its voltage group write \(A=p^{-1}n, B=q^{-1}n, C=nBn\). This is an invertible change of generators. The peripheral classes at this phase, written up to inversion and cyclic shift, are \(n,A,B,[A,n],[B,n],[B,n][A,n]\). Conjugation changes the last three into the three displayed pairs: for the product, cyclically move the last \(n\) to the beginning. The [phase certificate](verify_three_conjugate_involution_returns.py) checks this identity on the original six seed words and checks the universal presentation of the seed stabilizer before the substitution. Consequently the reduction applies to all finite transitive substitutions.

## An exact rank test on a family of actions

Make a graph on the sites with one edge for each transposition of each \(n_j\), keeping distinct colours and parallel edges. Attach one relation along every alternating cycle of two colours, counting a digon when the two transpositions agree. Denote the number of components by \(z\). Suppose each component has trivial group after those relations. This hypothesis concerns a specified graph and can, for example, be certified by contracting a spanning tree and eliminating its remaining generators. For a permutation \(P\), write \(D(P,n)\) for the presentation with one letter per \(n\)-orbit and one positive relation per cycle of \(P\), in the order of that cycle, reading the letter at each site. Then
\[
                       G * F_{z-1}\ \cong\ D(A,n)*D(C,n).
\]

To prove it, add \(n_1,n_2\) as generators with their defining conjugacy relations. First returns of each individual involution may be filled since it is conjugate to \(n\). Its fixed loops vanish and the two directions of a transposition become inverse edges. For each pair of colours an alternating path retraces on the return, while an alternating cycle gives its boundary relation. This accounts for the entire graph just defined. Inside a component with trivial group there is a unique path class between any two sites. We may therefore collapse its paths in the fundamental groupoid.

The remaining arrows of type \(A\) go from the component of \(i\) to that of \(iA\), using right actions. The defining square \(n_1 A=A n\) identifies the two arrows whose targets are interchanged by \(n\). The corresponding statement for \(C\) uses \(n_2 C=Cn\). Thus each arrow type has one arrow per target \(n\)-orbit. Its return on a cycle is the positive product in cyclic order of the corresponding target letters. The groupoid is connected. Identifying all its objects with one object adds a free factor of rank \(z-1\): join the objects by \(z-1\) new tree edges before contracting those edges. The resulting two sets of letters and relations are disjoint, giving the formula.

There is a scalar sphere criterion whenever every orbit of \(\langle A,n\rangle\) and of \(\langle C,n\rangle\) contains a fixed point of \(n\). In this case \(G\) is free of rank
\[
                2 c(n)-c(A)-c(C)-z+1 ,
\]
where \(c\) counts all permutation cycles. To see the freeness, view a cycle relation in \(D(P,n)\) as a vertex. Each transposition joins the two vertices in which its letter occurs, allowing loops. Each fixed site supplies a generator with one occurrence. Root each component at a vertex with such a generator and eliminate its relation using that generator. Proceed away from the root in a spanning tree of relation vertices, eliminating each new relation with the letter on its parent edge. Its other occurrence was in the already removed parent relation. This deletes exactly \(c(P)\) relations and generators. Hence both factors on the right are free. Their free factor \(G\) is free, and abelianizing gives the stated rank. In particular the cycle-count equality to test is
\[
                     c(A)+c(C)+z=2c(n)+1 .
\]

The fixed-point hypothesis also gives an exact test before assuming the local groups trivial. Let \(H_j\) be the group of the \(j\)-th three-colour component, and set \(k=2c(n)-c(A)-c(C)\). Then
\[
                    G*F_{z-1}\cong (*_{j=1}^z H_j)*F_k .
\]
Choose basepaths in the components. The two conjugacy squares for the two sites of a transported transposition identify one stable arrow with the other, with local group elements on its ends. The second square is the reverse identification, since the two orientations of each local transposition are inverse. At fixed sites both involution arrows are already trivial. After making these identifications the return rows have the same occurrences of stable letters as above, with local coefficients between them. The same elimination on the tree of relation vertices works with these coefficients and leaves every local group untouched.

Killing the local groups gives the preceding free formula for a quotient, so \(k\ge z-1\). If \(G=1\), the displayed free product embeds each \(H_j\) in a free group. Abelianizing then forces \(k=z-1\) and each free subgroup \(H_j\) to have rank zero. Thus in this fixed-point sector the local tests and cycle equality are jointly necessary and sufficient.

The checker compares the split formula in abelianization with the full return presentation on 4,786 labelled transitive inputs whose local components simplify to the trivial group. On all 2,605 of those satisfying the fixed-point condition it also checks the predicted full free presentation. The rank is zero in 204 of these. Another 365 inputs test the local-coefficient formula with nontrivial local presentations. The inputs include every qualifying triple through four sites and samples through eight sites. A lower bound from this criterion requires counting passing triples up to simultaneous conjugation as the degree increases.
