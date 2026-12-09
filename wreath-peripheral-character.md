# Character expansion and cycle support for the peripheral wreath-product test

Put \(n=12N\), let \(Q\) be a finite group of order \(q\), and set \(W=Q\wr S_n\). Write \(\bar g\) for the projection to \(S_n\) and \(c(\bar g)\) for its number of cycles. Let \(f(g)\) be the indicator that the ordered \(Q\)-product around each cycle is the identity. Give class functions on \(W\) the inner product for uniform probability measure. For an indeterminate \(u\) write \(f_u(g)=f(g)u^{c(\bar g)}\).

## The character coefficients

An irreducible character of \(W\) is indexed by a multipartition \(\boldsymbol\lambda=(\lambda_\rho)_{\rho\in\operatorname{Irr}Q}\) of total size \(n\). Put \(d_\rho=\dim\rho\). Its coefficient in \(f_u\) is the polynomial
\[
 F_{\boldsymbol\lambda}(u)
   =\prod_{\rho\in\operatorname{Irr}Q}
          s_{\lambda_\rho}(1^{u d_\rho/q})
   =\prod_{\rho}\prod_{(i,j)\in\lambda_\rho}
          \frac{u d_\rho/q+j-i}{h_{\lambda_\rho}(i,j)}.
\]
Here \(h_{\lambda}(i,j)\) is the hook length. To prove the formula, condition first on \(\bar g=\pi\). Exactly a fraction \(q^{-c(\pi)}\) of its decorations have trivial return products, and they are all conjugate to the undecorated \((1,\pi)\). Thus the coefficient equals the \(S_n\)-average of \((u/q)^{c(\pi)}\overline{\chi_{\boldsymbol\lambda}(1,\pi)}\). Restriction of this character to \(S_n\) is induced from the product of symmetric groups on the blocks of sizes \(|\lambda_\rho|\). On a block it is the product of the usual Specht character and \(d_\rho^{c(\pi_\rho)}\), by the trace of a permutation of tensor factors. Frobenius reciprocity reduces the average to one independent symmetric-group average per block, since cycle numbers add on block sums. The Schur specialization with all power sums equal to \(u d_\rho/q\) evaluates that average, and the hook-content formula gives the product. [Macdonald, *Symmetric Functions and Hall Polynomials*, Ch. I §7 and Appendix B](https://math.berkeley.edu/~corteel/MATH249/macdonald.pdf#page=187)

In particular the piece supported on a single projected cycle, \([u]f_u\), has coefficient \((-1)^j d_\rho/(qn)\) on a hook \((n-j,1^j)\) supported on the single colour \(\rho\), and zero otherwise. This follows either by differentiating the product or by the character on an \(n\)-cycle. Directly,
\[
 \|f\|_2^2=\frac{(1/q)^{\overline n}}{n!}
          =\frac{1}{qn}\prod_{i=1}^{n-1}\left(1+\frac{1}{qi}\right),
 \qquad \|[u]f_u\|_2^2=\frac{1}{qn}.
\]
The components distinguished by the projected cycle number have disjoint supports. Thus when \(q/\log n\to\infty\), this explicit combination of one-colour hook characters captures a fraction tending to one of the uniform squared norm, yet evaluates to zero on the peripheral permutation of every tetrahedral gluing. Such a permutation has separate cycles for both ends of each edge.

## The finite-amalgam trace and its normalization

Choose undecorated \(a,b,t_0\) with \(\langle a,b\rangle=A_4\), \(\langle a,t_0\rangle=S_3\) acting freely on the \(n\) projected flags. Write \(K=C_W(a)\), and for a unitary irreducible representation \(V_\lambda\) put
\[
 E_K(M)=|K|^{-1}\sum_{h\in K}V_\lambda(h)M V_\lambda(h)^{-1}.
\]
The mass of all labelled wreath representations of the tetrahedral amalgam free on the two projected factors, weighted by \(f_u(\widehat\sigma(p))\) for \(p=b^{-1}t\) and divided by \(|W|\), equals
\[
 D_N(Q,u)=
 \frac{(3q)^{4N}(4N)!}{(12q)^N N!\,(6q)^{2N}(2N)!}
 \sum_{\boldsymbol\lambda} F_{\boldsymbol\lambda}(u)\,
 \operatorname{Tr}\!\left[
 V_{\boldsymbol\lambda}(b^{-1})\,
 E_K(V_{\boldsymbol\lambda}(t_0))
 \right].
\]
Indeed all embeddings of a factor \(F\) free on the base flags form one \(W\)-orbit. On each regular \(F\)-orbit an arbitrary fibre trivialization at one flag propagates to a gauge in which all transports are trivial; its remaining automorphisms are a fibre translation and a regular-orbit automorphism. Thus the centralizer is of order \((q|F|)^{n/|F|}(n/|F|)!\). Having fixed the first embedding, the allowable choices of \(t\) form the conjugation orbit of \(t_0\) under \(K\) with stabilizer \(C_W(S_3)\). Dividing the resulting number of choices by \(|W|\) gives \(|K|/(|C_W(A_4)|\,|C_W(S_3)|)\). Averaging the class expansion over the orbit gives the trace. The averaging operator involves the joint positions of the two original factors.

The formal logarithm extracts transitive projected actions, including the cycle marker:
\[
 qn[x^N]\log\left(1+\sum_{k\ge1}D_k(Q,u)x^k\right)
       =\sum_{[\Gamma:H]=12N\atop H\ {\rm free}}
             |\operatorname{Hom}(\pi_1X_H,Q)|\,u^{2E(H)}.
\]
Here \(E(H)\) counts primal edges and \(X_H\) is the vertex-truncated manifold. Both the lift condition and the cycle marker multiply on disjoint unions, and each connected projected action has \(q^{n-1}|\operatorname{Hom}(\pi_1X_H,Q)|\) constrained lifts. The sum is over actual subgroups. The extraction should precede truncating the connected cycle histogram. [Groupoid lift normalization](sphere-subgroup-upper-bound.md)

## Uniform Fourier norm and the homology condition

Let \(\mathcal D_N\subseteq W\) consist of elements whose projected permutations have even multiplicity of each cycle length and at least \(m=2N+2\) cycles. Uniformly in the size and isomorphism type of \(Q\),
\[
          \log\|f\,\mathbf1_{\mathcal D_N}\|_2^2=-m\log(qN)+O(N).
\]
The event is necessary for the peripheral permutation of every connected gluing with mod-2 first homology zero. The dual graph has rank \(N+1\), and its \(E(H)\) dual 2-cell boundaries must span that cycle space. The peripheral permutation has \(2E(H)\) cycles in equal-width pairs.

The squared norm is the sum of terms of cycle-marker degree at least \(m\) in
\[
     [z^{12N}]\prod_{j\ge1}\cosh\!\left(\frac{u z^j}{qj}\right)
\]
evaluated at \(u=1\). The symmetric-group class of type \((1^{a_1}2^{a_2}\cdots)\) has probability \(\prod(j^{a_j}a_j!)^{-1}\), and the return-product probability is \(q^{-\sum a_j}\). For the upper bound discard the even-multiplicity restriction and majorize the tail by the complete polynomial at \(u=qN\), divided by \((qN)^m\). This gives
\[
      \|f\mathbf1_{\mathcal D_N}\|_2^2
         \le (qN)^{-m}\frac{N^{\overline{12N}}}{(12N)!}
         =(qN)^{-m}{13N-1\choose12N}.
\]
For the lower bound retain the single type \(6^{2N-2}3^4\). It has exactly \(m\) cycles, meets the parity condition and contributes
\[
       \frac{q^{-m}}{6^{2N-2}(2N-2)!\,3^4 4!}.
\]
Stirling's formula gives the claimed rate. This type witnesses the ambient norm estimate; it need not be realized by a homology sphere.

Consequently \(f\mathbf1_{\mathcal D_N^c}\) approximates \(f\) with uniform squared error \(e^{O(N)}(qN)^{-2N-2}\), while vanishing identically at every peripheral element arising from a mod-2 homology sphere. Parseval identifies this error with the squared Euclidean error of the Fourier coefficients. Thus an approximation to this precision in the uniform measure can discard all desired actions.

## A sphere with highly atypical peripheral cycle type

Take \(q=1\), and let \(h_N\) be the density of \(\sigma(p)\) relative to uniform measure on \(S_{12N}\) under the uniform law on labelled transitive actions free on both finite factors. This density satisfies
\[
                  \|h_N\|_2 \ge N^N\exp[-O(N)] .
\]
To see this using just one sphere, join a generalized circle made of one edge whose two ends are identified to a circle made of \(N\) edges, with \(N>4\). Each pair of an edge of the first circle and an edge of the second gives one tetrahedron. Joining the parameterized endpoint identifications gives affine face pairings, so this is a generalized triangulation of \(S^1*S^1=S^3\). For the homeomorphism one can realize the join as the unit sphere in \(\mathbb C^2\) via \((x,y,t)\mapsto(\sqrt{1-t}\,x,\sqrt t\,y)\).

The \(N\) primal edges of the second circle have degree one, and the single loop of the first circle has degree \(N\). There are \(N\) cross edges, each joining the vertex of the first circle to one vertex of the second. Each has degree four, from the two local directions at both vertices. Thus the projected permutation has cycle type \(1^{2N}4^{2N}N^2\), counting both ends of each edge. Under uniform permutations its conjugacy class has probability
\[
                  \frac{1}{(2N)!\,4^{2N}(2N)!\,N^2\,2!}
                  =\exp[-4N\log N+O(N)].
\]
Under the true law its probability is at least the reciprocal of the number of actual free subgroups of index \(12N\), since this sphere supplies one and every actual subgroup gives precisely \((12N-1)!\) transitive labelled actions. Müller's asymptotic gives this reciprocal as \(\exp[-N\log N+O(N)]\). Cauchy–Schwarz on the class proves the stated norm lower bound. Conditioning the uniform reference measure on even multiplicities of every cycle length changes the norm bound by at most a polynomial factor: the conditioning event contains the type \((6N)^2\) of probability \(1/[2(6N)^2]\), and the true word always belongs to it. [Free subgroup asymptotic](free-subgroups.md)

Thus the ambient norm of the peripheral class function and the concentration of the actual peripheral word on sphere-relevant classes have different scales. The character trace retains their correlation. No exponential upper bound follows from these uniform-measure estimates.

## Counting violated meridian relations

For $g\in W$, let $b(g)$ be the number of projected cycles with nonidentity return product, and set $f_{u,z}(g)=u^{c(\bar g)}z^{b(g)}$. Its exact irreducible-character coefficient is
$$
 F_{\boldsymbol\lambda}(u,z)
   =\prod_{\rho\in\operatorname{Irr}Q}s_{\lambda_\rho}(1^{u x_\rho(z)}),
 \qquad
 x_\rho(z)=z\,\mathbf1_{\rho=\mathbf1}+(1-z)\frac{d_\rho}{q}.
$$
Indeed the single-cycle average is
$q^{-1}\sum_{h\in Q}(\mathbf1_{h=1}+z\mathbf1_{h\ne1})\overline{\chi_\rho(h)}=x_\rho(z)$.
The same wreath-product Frobenius formula used above applies independently to every cycle. Replacing $F_{\boldsymbol\lambda}(u)$ by this coefficient in the finite-amalgam trace gives the marked sum exactly, retaining the common-$C_3$ centralizer average. At $z=0$ it recovers the identity-return restriction; at $z=1$ it retains only the projected cycle marker. [General wreath-representation framework](https://www.sciencedirect.com/science/article/pii/S0001870898918850)

For a fixed transitive free action with stabilizer $H$, let $L_H(z)$ be the sum of $z^{b(\widehat\sigma(p))}$ over all its wreath lifts. The groupoid transport correspondence gives
$$
 q^{1-12N}L_H(z)
   =\sum_{\phi:H\to Q}z^{2\nu_H(\phi)},\qquad
 \nu_H(\phi)=\#\{e:\phi(w_e)\ne1\}.
$$
The factor two follows because the two endpoint words of each primal edge are conjugate or inverse up to conjugacy in $H$. Thus all odd powers vanish. The constant term is $|\operatorname{Hom}(\Pi_H,Q)|$. Summing that term over all free subgroups is at least the unrestricted subgroup count, since each $H$ supplies its trivial homomorphism. It is not by itself an exponential upper estimate for spheres; a homology restriction or a test for the absence of nontrivial representations is still needed.

The twelve-edge composite-trefoil spheres in [the forcing-number obstruction](determinant-forcing.md) illustrate the distinction. For $Q=S_3$ their normalized constant term is one, while their coefficient of $z^{24}$ is at least $3^{m+1}+2$. Every nontrivial representation of that knot group sends all its edge meridians to nonidentity elements, and satisfies every off-knot meridian relation. The formula records this placement-sensitive statistic exactly; no estimate of its frequency across the whole subgroup ensemble is claimed.
