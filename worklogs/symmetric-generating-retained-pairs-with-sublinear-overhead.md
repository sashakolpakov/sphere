# Make the retained pair generate the natural symmetric group

Fix any named connected planar three-colour anchor \(I,A,B\) on \(j\) sites, and let the fourth matching \(P\) range over all of \(S_j\). There are \(N=j+O(\sqrt j)\), depending only on \(j\), a named planar pair \(A',B'\) generating **all of \(S_N\)**, and a set \(M\) of \(N-j\) sites with the following property. Extend \(P\) by the identity on \(M\), obtaining \(P'\). The native filled group of \(I,A',B',P'\) is isomorphic to that of \(I,A,B,P\), for every \(P\). The map
\[
          P\longmapsto (P'^{-1}A'P',\,P'^{-1}B'P')
\]
is injective. In the [natural symmetric conjugate sum](a-two-colour-return-on-the-blocks-of-the-universal-mother.md) every term for this pair has weight zero or one, including for partners moving the added sites. Restricting to conjugators fixing \(M\) pointwise recovers the original successful count exactly.

## An insertion valid for every partner

Subdivide one arrow \(i\mapsto L(i)\) of \(L=A\) or \(B\) by a new site \(t\), making \(i\mapsto t\mapsto L(i)\). Fix \(t\) in the other comparison and in \(P'\). The retained pair stays transitive since its old arrows are still traversable and the new site is reached. Its plane anchor is preserved: the unchanged matching gains one cycle, the changed matching keeps its cycle count, and their relative comparison has just one site inserted in an old cycle. The three-colour Euler characteristic is unchanged. In a native manifold table this is the usual proper three-dipole on colour \(L\).

In the positive cycle presentation the identity comparison imposes \(x_t=1\). The changed \(P'^{-1}L'\) inserts \(t\) in one old return and the unchanged comparison adds a singleton. Eliminating \(x_t\) restores all old words. Thus the full group is preserved even on a failing candidate. [Native sphere test](one-colour-sphere-switch-action.md)

## Force a three-cycle with connected conjugate supports

Choose an odd prime \(p\ge3\) comparable to \(\sqrt{j+1}\), fixed at this size. One may take the least prime at least \(\max(3,\lceil\sqrt{j+1}\rceil)\). Subdivide one \(A\)-arrow on each old \(A\)-cycle of length divisible by \(p\). This uses at most \(\lfloor j/p\rfloor\) sites, and now none of those lengths is divisible by \(p\). [Bertrand's bound](https://math.stanford.edu/~ksound/Math155W10/Bertrand.pdf)

Subdivide one \(B\)-arrow to create \(u\). On its initially fixed \(A\)-arrow insert \(p-1\) sites to build a cycle \(\gamma=(u,v_1,\ldots,v_{p-1})\) of \(A'\). The \(v_i\) are fixed by \(B'\), and \(B'u\) lies outside this cycle. If the current \(A\)-permutation is even, make another \(B\)-insertion followed by one \(A\)-insertion at that fresh site to adjoin a separate transposition. Pad to
\[
                    N=j+\lfloor j/p\rfloor+p+2
\]
using \(B\)-insertions. For the optional branch and padding use arrows out of an original site, so the \(v_i\) remain fixed. The final \(A'\) is odd.

All other \(A'\)-cycle lengths are coprime to \(p\). A power of \(A'\) is precisely \(\gamma\): choose an exponent divisible by the lcm of those lengths and congruent to one modulo \(p\). Its \(B'\)-conjugate is \((B'u,v_1,\ldots,v_{p-1})\). Multiplication by the inverse of this conjugate gives the 3-cycle \((u,v_1,B'u)\).

Take the hypergraph of supports of its conjugates in \(\langle A',B'\rangle\). Its component containing \(u,v_1,B'u\) is preserved by \(A'\) since \(A'u=v_1\), and by \(B'\) since \(B'v_1=v_1\). Transitivity makes this component the whole set. Three-cycles on a connected collection of triples generate the alternating group on their union. For the one-vertex overlap step, conjugate \((a\,b\,c)\), with \(a\) old, by the old alternating group to replace \(a\) by another old point. The product with the inverse of the second cycle supplies a triple on two old sites and one new site. Adjoin the new sites successively, using conjugation and inverses to obtain all required three-cycles. This also works when the initial alternating group has degree three. The odd permutation \(A'\) gives \(S_N\), whose centralizer is trivial.

## Counting implications

For each old named anchor the new one is fixed before examining \(P\). The only permutation giving specified simultaneous conjugates of the retained pair is \(P'\) itself. For every candidate, transitivity and the finite symmetric-image test are automatic, while the six-return sphere test retains its original truth value.

Contracted spheres have connected plane anchors with exponential inventory. Consequently exponential boundedness of the unrestricted sphere count is equivalent to a uniform exponential bound on the *number* of successful simultaneous conjugates for plane pairs already generating the whole natural symmetric group. One direction follows by extending each old candidate as above and using the [contracted-anchor reduction](one-colour-sphere-switch-action.md). Conversely, at degree \(N\) an unmarked sphere accounts for at most 48 partners at one such fixed pair. Its propagated four-colouring and shore recover the named table up to its simultaneous centralizer, which here is trivial.

Forgetting where the \(N-j\) additional sites lie costs at most \(\binom{N}{N-j}=\exp(O(\sqrt j\log(j+1)))\) readings for a colour- and shore-fixed table. Shortcut the two comparisons through those sites and restrict the partner. Thus the size change and this marking entropy are both sublinear at the logarithmic scale \(j\). Markings are unnecessary for the fixed-pair injection itself. The promoted pair may depend on the original anchor.

[Permutation and direct sphere checks](verify_symmetric_generating_retained_pair.py) · [Exact full-root counts at one prescribed symmetric pair](full-roots-in-the-natural-symmetric-conjugate-sum.md)

The three-cycle word is \([A'^{\,l},B']\), with four syllables and an unrestricted exponent \(l\). On the distinguished slice its conjugate has the two known sites \(u,v_1\) and third site \(P'^{-1}(B'u)\). One can choose the original \(B\)-arrow to specify that old site and perform later padding away from \(u\). Thus sharing two sites of this explicit 3-cycle between the retained and conjugated pair is compatible with every original sphere input.

The verifier checked shortened words, distinct conjugates and native Regina recognition for all 8,215 partners over all connected named plane anchors through \(j=4\). It compared each promoted group order with \(N!\) using Schreier–Sims. Among the 8,064 degree-four inputs, 4,842 gave spheres on both sides. It also checked examples with multiple old cycles divisible by the marker prime through \(j=96\).
