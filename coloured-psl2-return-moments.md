# Nonabelian return moments for four-coloured triangulations

Use the based connected orientable manifold triangulations on $2n$ coloured tetrahedra, the genus parameter $g$, and the $23$ return presentation from [the port-pairing theorem](coloured-return-pairing-count.md). For any field $F$, restrict to $b_1(M;F)\le b$. Put $s_0=(g-b)_+^2/(2n)$. For every prime power $q$, $Q=\mathrm{PSL}_2(q)$, and real $z\ge0$ one has at specified $g$
$$
 \sum_M |\operatorname{Hom}(\pi_1M,Q)|^z
 \le C^{(1+z)n}(n+1)^{g-s_0}|Q|^{zg}q^{-zs_0}.
$$
The constant is absolute, including when $q$ grows. At $b=0$, summing over $g$ gives
$$
 \sum_M |\operatorname{Hom}(\pi_1M,Q)|^z
 \le C^{(1+z)n}(n+1)^{5n/18}|Q|^{zn/3}q^{-zn/18}.
$$
These are ordinary positive nonabelian moments of the return quotient. With integer $z$, they also count normalized constrained wreath lifts with target $Q^z$: for each based transitive $n$-sheeted $F_3$ action, unrestricted fibre transports contribute $|Q|^{z(n-1)}$, and the six cycle-product tests leave exactly the displayed power of the homomorphism count after division by this factor. Simultaneous labelling of the non-root sheets would multiply the count by $(n-1)!$. The bound on positive moments does not give an exponential count of sphere actions.

## One variable with fixed coefficients

Let $w(x)=C_0x^{\epsilon_1}C_1\cdots x^{\epsilon_d}C_d$ have coefficients in $Q$, $\epsilon_i=\pm1$ and nonzero **integer** exponent sum. For any prescribed right-hand side,
$$
   \Pr_{x\in Q}[w(x)=y]\le 4d/q .
$$
Absorb $y^{-1}$ into the last coefficient. Lift all coefficients to $\mathrm{SL}_2(\mathbb F_q)$; the projective condition is that the output matrix is scalar. Regard $X$ as a variable in $\mathrm{SL}_2$ over the algebraic closure. If opposite adjacent variable signs are separated by a scalar coefficient, move that scalar out and remove the adjacent pair. Repeat until this cannot occur. The remaining length $d'\le d$ is positive since the exponent sum is unchanged.

For distinct lines $L_+,L_-$ choose complementary rank-one projectors $P_+,P_-$ onto those lines. Substitute $X=zP_++z^{-1}P_-$, with indeterminate $z$. Since $X^{-1}=zP_-+z^{-1}P_+$ the leading Laurent coefficient at $z^{d'}$ is the product of the invertible outside coefficients, the indicated rank-one projectors and the intervening constant matrices. Choose the pair of lines generically so that $P_{\epsilon_i} C_i P_{\epsilon_{i+1}}$ is nonzero for every adjacent pair in the reduced word (renumber its coefficients). For equal signs this excludes $C_iL_{\epsilon_i}=L_{-\epsilon_i}$, a proper condition since the second line can vary freely. For opposite signs it excludes one line being invariant under $C_i$, a proper condition since the separating coefficient is nonscalar. Finitely many proper closed subsets do not cover the irreducible variety of ordered distinct lines over the algebraic closure. For these choices the full leading coefficient has rank one by consecutive nonzero contractions. It cannot be a scalar matrix, so the projective word is not identically the identity.

On the dense cell
$$
 X=\begin{pmatrix}a&b\\ c&(1+bc)/a\end{pmatrix},\quad a\ne0,
$$
the entries of each of $aX,aX^{-1}$ are polynomials of total degree at most two. By nonscalarity at least one off-diagonal entry or the difference of the diagonal entries, after clearing $a^{d'}$, is a nonzero polynomial of degree at most $2d'$. Its zero set has at most $2d'q^2$ points in $\mathbb F_q^3$ by the elementary polynomial zero bound. The complement $a=0$ has $q(q-1)$ matrices. Divide by $|\mathrm{SL}_2(q)|=q(q^2-1)$; every projective element has the same number of matrix lifts. This gives the stated constant, also in characteristic two. Bradford, Schneider and Thom treat linear lower bounds for the length of mixed identities and explicitly discuss the algebraic-group and polynomial-zero approach. Here the bound on the fraction of solutions, uniform in the specialized coefficients, is what is needed for counting successive returns. [Bradford–Schneider–Thom, introduction and §3](https://arxiv.org/pdf/2306.14532#page=3)

## Elimination in the free group

Collapse the chosen tree of $J$, giving its $g$ signed cotree generators. Use the $s\ge s_0$ raw-priority successes of the port-pairing theorem. Assign the $g-s$ remaining generators arbitrarily in $Q$. Process the successful ones from latest to earliest matched column. At each step its matched word has raw occurrences on precisely one unassigned generator, whose total exponent is its nonzero signed matrix entry over $F$, hence nonzero over the integers. The word equation has at most $4d_i|Q|/q$ solutions for this generator, whatever the previously assigned values. Here $d_i$ counts occurrences of the current generator in the matched word. This bound may exceed $|Q|$ for individual long words, which causes no problem. The matched words are distinct and $\sum d_i\le2n$, so $\prod 4d_i\le C^n$. Dropping the other equations gives the pointwise inequality
$$
 |\operatorname{Hom}(\pi_1M,Q)|\le C^n|Q|^g q^{-s_0}.
$$
Raise to $z\ge0$ and multiply by the count at fixed $g,b$ from the companion theorem. At $b=0$ the logarithm of the variable factor increases with $g\le n/3$, since $|Q|\ge q$ and $g/n\le1/3$. Inserting $g=n/3$ and absorbing the polynomial number of strata yields the second displayed bound.

There is also an evaluated reciprocal upper bound when $F=\mathbb F_q$. The unipotent subgroup $\{[\begin{smallmatrix}1&t\\0&1\end{smallmatrix}]:t\in\mathbb F_q\}$ embeds $(\mathbb F_q,+)$ in $Q$, giving at least $q^{b_1(M;\mathbb F_q)}$ homomorphisms. For $b\ge0$ one has
$$
 g-(g-b)_+^2/(2n)\le g-g^2/(2n)+(g/n)b
 \le 5n/18+b/3.
$$
Thus for $q\ge(n+1)^{1/3}$, summing the reciprocal weight over all manifold triangulations under consideration gives at most $C^n(n+1)^{5n/18}$. The extra restrictions on nonabelian representations were used for the positive moments. This last reciprocal bound uses the embedded additive subgroup and retains weight one on every sphere.
