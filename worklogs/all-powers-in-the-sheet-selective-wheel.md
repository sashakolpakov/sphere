# All powers in the sheet-selective permutation wheel

Let \(r\) be the numerical \(n\)-cycle of the wheel, and let \(p\) be its displayed permutation. For any \(k\ge1\) take the punctured-torus basis \(u=p^k,v=r^{-1}p\). The construction of the [square-root separator](sheet-selective-fillings-of-every-planar-square-root.md) gives this basis by repeating the twist \(A\mapsto BA\) exactly \(k-1\) times after the first twist of \(B\). All the following conditions concern the degree-one lifts of its separating boundary and independent choices of slopes on the resulting torus ends.

The separator lifts in degree one exactly when \(p^k=r^d\). Put \(m=\gcd(n,d)\), \(\ell=n/m\) and write \(b\) for the induced permutation on the \(m\) cyclically ordered \(r^d\)-blocks. A cycle of \(b\) of length \(j\) has \(j\mid k\). Its integer \(a=k/j\) is called its order here; retain just the orders greater than one in a list \(E\). Every order is coprime to \(\ell\). Indeed the displacement on going once around that block cycle must be an inverse of \(a\) modulo \(\ell\).

A sphere filling exists exactly under the following conditions.

* The permutation \(b\) is noncrossing, with its cycle orientation agreeing with the numerical circle.
* For \(\ell>1\), either \(E\) is empty, or \(E=(a)\) and \(d/m\equiv a\pmod\ell\), also allowing \(d/m\equiv-2\pmod\ell\) when \(a=2\).
* For \(\ell=1\), the list has at most one entry, or it has the two entries \(2,3\).

Every admissible set of phase offsets on such a permutation passes. For fixed \(k\) the resulting sphere has \(O_k(n)\) tetrahedra retaining the wheel. Even taking the union over **unbounded** \(k\), the number of distinct named permutations \(p\) passing any of these tests is exponential in \(n\).

## The incidence tree

Changing the signs of the free basis as in the square-root case, the separating equations say that every window of \(k\) successive letters along \(p\) has the same product \(z\). Shifting the window through one letter gives \(L_{p^ki}=z^{-1}L_i z\). In rational abelianization a letter is constant on each \(r^d\)-block, and its block-cycle sum multiplied by \(a\) equals \(z\). These are all the linear equations, with one independent equation per block cycle. Thus the residual first Betti number is \(m-c(b)+1\). The number of tori is \(c(b\bar r^{-1})\), where \(\bar r\) is the full block cycle. The permutation triangle inequality gives
\[
                     c(b\bar r^{-1})\le m-c(b)+1 .
\]
Equality is precisely the noncrossing condition: the permutations \(b\) and \(b\bar r^{-1}\) give the black and white rotations (inverting one conventionally) on a connected bipartite map with one face, so equality means that its incidence graph is a tree. Traversing that tree records each black vertex's incident block labels in their numerical cyclic order, with different black vertices occupying noncrossing parts; conversely the planar partitions give these trees. Each torus filling contributes one relation, forcing equality.

Use one letter \(x_i\) per block at a chosen site. Its other letters are conjugated by successive powers of \(z\), and \([x_i,z^\ell]=1\). At a black cycle \(C\) of length \(j\), choose a starting site and an integer \(b_C\) such that \(p^j\) takes the site to its \(u^{b_C}\)-translate. Let \(P_C\) be the native product for these \(j\) steps, with one conjugate of \(x_i\) for each incident block. The entire window row is
\[
                 (P_C z^{-b_C})^{a}=z^{1-a b_C},
                 \qquad a=k/j .
\]
All its remaining rows follow by shifting the window and using the transport formula. This reaches every site over \(C\) because \(a b_C\equiv1\pmod\ell\). At a white cycle \(D\) of length \(t\), write \(h_D\) for the displacement of \(v^t\). Use the torus basis \(u^\ell,\ v^t u^{-h_D}\). The horizontal word \(H_D\) is likewise a product of one conjugate per incident block followed by \(z^{-h_D}\). The total displacement identity is
\[
             \sum_D h_D\equiv \sum_C b_C-q\pmod\ell,
             \qquad q=(d/m)^{-1}\pmod\ell
\]
when \(\ell>1\). Each stage of \(p\) contributes the same offset on the two sides and \(r^{-1}\) has one negative wrap through the \(m\) blocks. The symbol \(b_C\) is a displacement and is independent of the permutation notation \(b\).

If every \(a=1\), root the tree at any white vertex. Impose the primitive horizontal word on all other white vertices. Each black equation is just \(P_C=z\). Each nonroot equation at a leaf expresses its parent letter as a power of \(z\); eliminate them in order. Every old commutation becomes an identity. The group is infinite cyclic with one torus remaining, giving a linear sphere extension by the [one-torus completion](../sphere-normal-generation-constructions.md#sphere-surgery-preserving-a-disjoint-marked-graph).

## Nonunit coefficients

Consider any proposed filling, and write \(t_D\) for the coefficient of its primitive horizontal vector on the white torus \(D\). Take the quotient by \(z^\ell=1\). For each black vertex introduce \(B_C=P_C z^{-b_C}\), of order dividing \(a_C\). For each white vertex introduce \(H_D\), of order dividing \(|t_D|\), where zero imposes no relation. Use all vertex definitions except one to remove the block generators along the tree, leaving one product equation. Each \(B_C\) and each \(H_D\) appears exactly once in this equation, interspersed with powers of \(z\). Indeed deleting a leaf substitutes an expression with one occurrence of each already collected peripheral letter into the only other occurrence of its parent block letter. The order of substitution preserves all occurrences. The net exponent of \(z\) is, up to a common sign, \(\sum_C b_C-\sum_D h_D\): in the abelianized sum of white rows minus black rows every block variable cancels. By individually conjugating the peripheral generators by powers of \(z\), collect the powers of \(z\) at the end; inverting peripheral generators as necessary preserves their orders. Thus the quotient has one sphere-orbifold product equation, with the effective orders consisting of \(\ell\) when \(\ell>1\), all \(a_C>1\), and all \(|t_D|\ne1\). Here \(z^q\) generates \(\langle z\rangle\) if \(\ell>1\).

If at least three orders remain, there is a nontrivial triangle-group quotient. Kill all other letters and assign any finite order at least two at a zero coefficient. For an elementary representation of the resulting group with orders \(A,B,C\ge2\), let \(X=\mathrm{diag}(\zeta,\zeta^{-1})\) with \(\zeta=e^{\pi i/A}\). Choose \(Y\in\mathrm{SL}_2(\mathbb C)\) with trace \(2\cos(\pi/B)\) and \(XY\) of trace \(2\cos(\pi/C)\): the diagonal entries are uniquely determined by those two linear equations; set the upper-right entry to one and the lower-left entry to make the determinant one. The projective matrices have the prescribed orders. Consequently when \(\ell>1\) there can be at most one exceptional black cycle and in that case every \(|t_D|=1\). When \(\ell=1\) with two exceptional black cycles every \(|t_D|=1\) as well.

For \(|t_D|=1\) all slopes are horizontal for some choice of displacement representatives. With one exceptional cycle, root the tree at it and use every white row and every other black row. Every block variable is then a power of \(z\). The exceptional product is \(P_C=z^W\) where \(W=\sum_D h_D-(c(b)-1)\); sum the exponents, since all ordinary black products are \(z\). The remaining group has order \(|aW-1|\), with zero denoting the infinite cyclic group. For \(\ell>1\), one has \(W\equiv a^{-1}-q\pmod\ell\). Therefore \(W=0\) is available exactly when \(d/m\equiv a\pmod\ell\), and the only other option is \(a=2,W=1\), requiring \(d/m\equiv-2\pmod\ell\). A change of one displacement by the needed multiple of \(\ell\) has \(O(n)\) steps. For \(\ell=1\) one may take \(W=0\).

Finally suppose \(\ell=1\) with two exceptional orders \(a,b\). The element \(z\) is central. Use the same leaf elimination with the two black products \(A,B\) reserved as variables. It gives \(AB=z^W\) up to reversing their order, with \(W\) an arbitrary integer. The signs of the two black variables agree: their vertex definitions all enter with the same sign in the sum of white rows minus black rows. The group reduces from \(A^a=B^b=z\) to a cyclic group of order \(|abW-a-b|\). For integers \(a,b\ge2\), this equals one exactly when \(W=1\) and \(\{a,b\}=\{2,3\}\). Indeed \(a+b\le ab\) and \(ab-(a+b)=1\) forces \((a-1)(b-1)=2\). All constructive rows use a total of \(O(n)\) torus-lattice steps, with a constant base cost depending on \(k\).

For the uniform inventory bound, the blocks for a fixed divisor \(m\) are the residue classes modulo \(m\). Their cyclic order comes from \(r\). The allowed noncrossing permutations number \(\mathrm{Cat}_m\). Any commuting map between two blocks is determined by the image of one site because \(r^d\) generates the same subgroup as \(r^m\). Thus even discarding every phase equation and allowing arbitrary powers and shifts gives at most \(\sum_{m\mid n}\mathrm{Cat}_m(n/m)^m\) candidates.

The checker traces the native window words and ordinary horizontal slopes for all admissible power tables through six sheets and exponent eight. Regina simplified the 114 constructive presentations among 1,664 admissible power equations, reaching the trivial group or the stated one-torus infinite cyclic group in every case. [Direct window-word checker](verify_sheet_selective_powers.py)
