# Prefix products for the odd square-root state equations

Let \(n=2l+1\), index an address by \(s\) modulo \(n\) in full \(X\)-order,
and put \(D=X^{l+1}\). The native state equations on the
[height chart](a-hidden-full-root-with-one-height-per-clock-cycle.md) are
\[
                   z_{s+l+1}=h_{s+l+1}^{-1}z_s^{-1}.
\]
Keep the heights \(h_1,\ldots,h_{n-1}\) and write \(g=z_0\).
Define \(P_s=h_1\cdots h_s\) with \(P_0=1\), \(A=P_l\),
\(B=h_{l+1}\cdots h_{n-1}\), and \(T=gA^{-1}\). Then
\[
        h_0=B^{-1}g^{-1}Ag^{-1},\qquad P_n=T^{-2},\qquad
        z_s=P_s^{-1}T P_{s+l}.
\]
The heights in the prefix products repeat with period \(n\), so
\(P_{s+n}=T^{-2}P_s\). Two state steps give
\(z_{s+1}=h_{s+1}^{-1}z_s h_{s+l+1}\). Iterating to \(l\) yields
\(z_l=A^{-1}gB\), and the step from \(l\) to zero solves for \(h_0\).
Substitution in one state step verifies the formula at every address.

## One developed strip for triples

Take \(b\) divisible by six, \(n=3b+1\), and order the nonreference
heights as successive triples
\[
          (u_j,u_{\pi(j)},u_{\pi^2(j)}),\qquad 0\le j<b,
\]
where every cycle of \(\pi\) has length three. Impose each product
in this order and pin \(g=1\). Since \(l=3b/2\) lies at a triple
boundary, \(A=B=T=h_0=1\). Within the triple beginning at \(j\) the
successive nonempty prefixes are \(u_j,u_{\pi^2(j)}^{-1},1\).
The height group is free on two generators per triple of indices,
by eliminating one height using its product relation. The other
two cyclic rotations impose the same group equation.

In the reduced presentation complex take the lifted height triangle for
each of the \(b\) positions, based at the identity. Away from the root
the three rotations for one orbit have disjoint vertices since the
three heights and their inverses are six different group elements
in its rank-two free factor. Triangles from different orbits meet
only at the root. Add the pinned reference loop \(z_0\) and its disk.
Take the edge \(z_s\) from \(P_s\) to \(P_{s+l}\). Its inverse first
follows the existing height edge from \(P_{s+l}\) to \(P_{s+l+1}\)
and then the new \(z_{s+l+1}\) edge back to \(P_s\). On the first
\(n-1\) steps around the \(D\)-cycle each relation adds one edge and one
triangle by elementary expansion. At the final step bring in the new
reference height loop \(h_0\) with its defining triangle. Only this
step uses \(h_0\). Thus the selected development is simply connected
with \(O(b)\) cells, including one lift of every state relation.

This cell count is for the reduced presentation. Its transfer to
unmarked spheres needs a recoverable permutation record in a simultaneous
native realization. In particular each cyclic triangle at the identity
connects the positive pole of its first letter to the negative pole
of its last. A second reading of the poles is needed if those addresses
agree in the rooted chart.

The [verifier](verify_developed_prefix_products.py) tests the periodic
formula in noncommuting permutation groups and checks the state edges in
the free height factors for triple stocks through 60 addresses.
