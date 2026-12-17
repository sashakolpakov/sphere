# Nonabelian Wick cumulants on six-site face charts

A finite group can be built into a positive Gaussian covariance on the six-site face charts. Each connected term then counts homomorphisms from its actual first-return group. The two ordinary strand counts, even refined to both complete cycle profiles, place a factorial family of nonspheres in the same stratum as a sphere.

## The group on a pairing

Take \(n\) copies of the six-site chart \(u=(012)(354)\), \(v=(03)(14)(25)\), and choose any perfect matching \(s\) on the \(6n\) sites. The centralizer of the fixed pair has order \(6^n n!\) because each copy is the regular action of \(S_3\). For a connected table the stabilizer of \(s\) under this centralizer has order at most \(6n\), since the image of one site determines an automorphism. Dividing a named sum by \(6^n n!\) therefore gives the inverse-automorphism-weighted sum. Its conversion into the ordinary class count costs a factor of at most \(6n\) for any nonnegative invariant weight. These are the unmarked face charts behind the [one-matching sphere reduction](one-fixed-conjugate-and-one-matching-in-the-full-wreath-sphere-count.md).

Collapse each six-site chart to one graph vertex. Each pair \(i,si\) gives a graph edge with two opposite directions. Write \(h_i\) for the letter on the direction leaving \(i\), so \(h_{si}=h_i^{-1}\). The graph is connected exactly when the full table is transitive. Put
\[
 F=c(us),\qquad L=c(vs)/2.
\]
There is a polygon reading the directed edge letters along each cycle of \(us\), and one along each undirected circuit alternating \(s,v\). Let \(K_s\) be this graph with those \(F+L\) polygon disks attached, and write \(\Pi_s=\pi_1(K_s)\).

Indeed the pure first returns and the \(u^{-1}v\) first returns give the regular action of the finite factor in
\[
 \langle s,u,v\mid s^2=u^3=v^2=(u^{-1}v)^2=1\rangle=C_2*S_3.
\]
In the associated action groupoid each six-site chart has trivial isotropy for its finite factor, so its internal paths can be contracted exactly. The \(s\) factor also acts freely. There remain \(3n\) ordinary edges, giving free rank \(2n+1\) in a connected graph. Starting just before an \(s\) step in a remaining return, the next departure is \(us(i)\) or \(vs(i)\). In the second case the two oriented cycles of one alternating circuit read inverse polygon words. This proves the stated native presentation, including cases with multiple edges or loops.

## A positive covariance with three simultaneous index transports

Take positive integers \(d,D\), a finite group \(G\) of order \(q\), and independent centred GUE matrices indexed by \([D]\times G\), of size \(dq\), with matrix indices in \([d]\times G\). Normalize the covariance of an unprojected matrix by \(\mathbb E(Y_{ij}Y_{kl})=\delta_{il}\delta_{jk}\). Project the field orthogonally onto the real subspace of Hermitian fields invariant under simultaneous right translations of all three group indices. Call the projected field \(X\). The projection is the average of the corresponding permutation operators. Since the original field is an isotropic Gaussian for the Hermitian trace inner product, the projected covariance is that same projection. Concretely, for colours \(a,b\) and matrix indices \(i,j,k,l\) (each with its ordinary and group coordinate),
\[
 \mathbb E\big[(X_a)_{ij}(X_b)_{kl}\big]
 =q^{-1}\sum_{h\in G}
       [b=a h]\,[l=i h]\,[k=j h].
\]
Right multiplication here leaves the ordinary coordinate fixed. Define the nonnegative random variable
\[
 V=\sum_{a,b,c\in[D]\times G}
              \left|\operatorname{Tr}(X_a X_b X_c)\right|^2 .
\]
Its ordinary \(n\)-th cumulant satisfies the exact identity
\[
 \boxed{\displaystyle
 \kappa_n(V)=\sum_{s\ {\rm connected}}
       d^{F}D^{L}q^{F+L-2n-1}
                  |\operatorname{Hom}(\Pi_s,G)|.}
 \tag{1}
\]

To check the strands, use successive labels \(0,1,2\) in the first trace. In the conjugate trace the Hermitian matrices occur in reverse order, giving rotation \(3,5,4\) and identifying its three colours with those of the first trace via \(v\). A Wick pair joins the two ribbon sides across the matrix entries in opposite index order and joins its two colour indices. It chooses one group transport \(h_i\) for all three joins and costs \(q^{-1}\). The matrix strands thus trace the \(us\) cycles and the colour strands trace the undirected \(s,v\) circuits. A consistent ordinary matrix or colour index contributes \(d\) or \(D\). Each strand permits \(q\) initial group indices exactly when its ordered holonomy is the identity. The other group indices along it are then forced.

Among the transports, \(q^{n-1}|\operatorname{Hom}(\Pi_s,G)|\) satisfy all holonomies. This follows by keeping an arbitrary gauge at each nonroot chart vertex and setting the gauge-fixed spanning tree to the identity. Together with the \(3n\) propagator denominators this gives (1). The moment expansion includes every pairing. A pairing is connected in the cumulant exactly when the graph on the \(n\) original interactions is connected, since the sum over the independent labels of disjoint sets of interactions factors. Ordinary moment–cumulant inversion leaves each connected pairing once.

## Finite evaluation and the homology coefficient

For fixed \(d,D,G\), (1) has an exact polynomial-time evaluation in \(n\) with a degree depending on the parameters. One may sample the invariant field algebraically by taking \(D\) independent \(dq\)-square GUE matrices, scaling each by \(q^{-1/2}\), and taking its regular permutation conjugates over each colour orbit. There are \(D(dq)^2\) real Gaussian coordinates. Expand \(q^3 V\) as a degree-six polynomial. Its \(j\)-th moment can be computed for \(j\le n\) using the ordinary even Gaussian moments, rational variances and the monomials of degree at most \(6n\) in those fixed coordinates. Scaling back and applying cumulant inversion uses polynomially many rational operations on numbers with polynomial bit length at fixed parameters. Interpolating on \(1\le d\le6n+1\), \(1\le D\le3n+1\) recovers every bidegree coefficient for a given finite group; these growing dimensions fall outside the fixed-parameter running time.

For \(G=(\mathbb F_p)^t\), with \(q=p^t\), the group factor is \(q^{b_1(K_s;\mathbb F_p)}\). Euler characteristic gives
\[
 F+L-2n-1+b_1(K_s;\mathbb F_p)=b_2(K_s;\mathbb F_p).
\]
At each bidegree (1) thus evaluates the polynomial \(\sum_s q^{b_2(K_s;\mathbb F_p)}\) on infinitely many positive integers. Its degree is at most \(F+L\), so finitely many evaluations suffice. In particular its coefficient at \(q^{F+L-2n-1}\) counts the exact mod-\(p\) homology-zero stratum, interpreted as zero for a negative exponent. For arbitrary \(G\), (1) gives the actual number of representations at the indicated positive weight. Triviality of a single finite-target representation set is only a necessary condition for a sphere. Neither (1) nor this coefficient extraction bounds the homology-zero or sphere count exponentially.

## A shared complete strand profile

The [mixed cyclic link](../mixed-cyclic-links.md) has a unique sphere completion on fixed darts and also has \(\exp((N/6)\log N+O(N))\) distinct manifold completions at \(N=3k\) tetrahedra. They all have one vertex with exactly the same oriented link. In their original flag encodings there are \(n=2N=6k\) six-site interactions. The \(us\) matrix faces are all triangles, four per original tetrahedron, since they follow the rank-one and rank-two flips inside a tetrahedron at a fixed corner. Each colour circuit follows rank-two and rank-three flips around one old edge, with length in Wick propagators equal to the edge degree. Each old edge has two ends of that degree on the common vertex link. Its cusp list has two of width \(8k\), \(2k\) of width eight and \(4k\) of width one, counted with multiplicity also at \(k=1\). Thus the following profiles agree throughout the family.
\[
 (\text{matrix lengths})=3^{12k},\qquad
 (\text{colour lengths})=(8k)^1\,8^k\,1^{2k}.
\]
Here exponents indicate multiplicity. Keeping both profiles and imposing all four spherical link tests still charges that factorial family in any positive majorant that depends only on these data and gives its sphere weight at least one. This applies after dividing by the chart relabellings as well, because the inverse-automorphism weight loses at most \(6n\).

Even a growing number of binary representation moments can fail inside this fixed profile. At index \(0\le j\le\lfloor k/2\rfloor\) the mixed link has \(k!/((k-2j)!j!)\) fixed-dart completions with \(|\operatorname{Hom}(\Pi_s,C_2)|=2^{k-j}\). Unmarking the fixed link costs at most \(36k\) for oriented triangulations and another factor of two if orientation is forgotten. Let \(f\) be a polynomial of degree \(t=o(k)\) nonnegative on these completions and with \(f(1)\ge1\). Use \(j=\lfloor k/2\rfloor-t,\ldots,\lfloor k/2\rfloor\). The corresponding nodes have consecutive ratio two in increasing order and exceed one. The absolute sum of the Lagrange basis polynomials at one is bounded by an absolute constant, as in the [geometric-node interpolation estimate](../sphere-subgroup-upper-bound.md#an-obstruction-for-unconditioned-moments). Hence at least one such node has \(f\) bounded below by an absolute constant. Uniformly over these indices Stirling's formula gives \(\log(k!/((k-2j)!j!))=(\tfrac12+o(1))k\log k\). Consequently even this profile-conditioned majorant has weight at least \(\exp((\tfrac16+o(1))N\log N)\). The condition on \(t\) concerns a polynomial in the representation count, not direct extraction of the homology-zero coefficient.

The [verifier](verify_six_site_wick_covariance.py) compares direct Gaussian moments with the connected formula at one and two interactions. Separately it checks ordered noncommutative group transports against direct covariance-index equations for every one-interaction matching and the group \(S_3\).
