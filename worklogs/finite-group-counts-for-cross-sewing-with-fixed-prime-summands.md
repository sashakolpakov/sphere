# A finite-group count for sphere sewings with prescribed prime summands

Let two triangulated pieces share a registered, connected, closed orientable boundary surface of genus $g$. Suppose a library of pairs $(L_i,R_i)$ has sphere diagonals $L_i\cup R_i\cong S^3$. Fix a finite list of closed orientable prime 3-manifolds distinct from $S^3$. Assume that every cross $L_i\cup R_j$ different from $S^3$ contains at least one member of the list as a connected summand, in either orientation. Its other prime summands are unrestricted. There is a computable constant $q$, depending only on the list, for which
$$
 \sum_{L_i\cup R_j\cong S^3} w_iw_j\ \geq\ q^{-2g}\left(\sum_i w_i\right)^2
 \qquad(w_i\geq0).
$$
The pieces may be arbitrary connected compact orientable 3-manifolds with the given boundary. In particular, the estimate applies to registered Heegaard splittings. A version below permits disconnected pieces and disconnected seams. The construction of $q$ allows nontrivial prime factors with perfect fundamental groups, of finite or infinite order.

## One target and one characteristic for a finite list of groups

Let $G_1,\ldots,G_k$ be nontrivial finitely presented groups, each admitting a nontrivial finite quotient. There exist a finite group $Q$ and a prime $p$ such that
$$
                 |\operatorname{Hom}(G_i,Q)|\equiv0\pmod p
                    \quad (1\leq i\leq k).
$$
We construct them from the presentations. An empty list needs only the trivial target and any prime.

For each $G_i$ choose a nontrivial finite quotient $T_i$. One can find it by enumerating finite multiplication tables and assignments of images to the generators, checking the relators and taking the image. Write $d=|T_i|$ and take $T_i$'s regular permutation action on the free abelian group $V=\mathbb Z^{d}$. For a positive integer $u$, use the finite target
$$
                         Q_i(u)=(V/uV)\rtimes T_i .
$$
Fix one of the finitely many maps $h:G_i\to T_i$. To lift it to $Q_i(u)$, choose a vector $v_j\in V/uV$ for each of the $l$ generators. Each relator imposes a homogeneous linear equation on those vectors. Indeed a word is evaluated by $v(xy)=v(x)+h(x)v(y)$ and $v(x^{-1})=-h(x)^{-1}v(x)$. Applying these formulas to all relators gives an integer matrix $M_h$ on $dl$ scalar coordinates, independent of $u$. The lifts are exactly its kernel modulo $u$. Let $e_h=dl-\operatorname{rank}_{\mathbb Q}M_h$. Outside the primes dividing the nonzero Smith factors of $M_h$, these factors are units modulo $u$. Thus for every $u$ prime to their product there are exactly $u^{e_h}$ lifts. Taking all $h$ gives a computable integer $D_i\geq1$ and polynomial
$$
             f_i(X)=\sum_{h:G_i\to T_i}X^{e_h},
        \qquad |\operatorname{Hom}(G_i,Q_i(u))|= f_i(u)
                         \quad\text{if }(u,D_i)=1 .
$$
The polynomial is nonconstant. For a nontrivial $h$, some element acts nontrivially on the regular module. A choice of $v\in V\otimes\mathbb Q$ then gives a nonzero solution of the relator equations by $x\mapsto v-h(x)v$. Hence $e_h>0$ for this $h$, and the polynomial's coefficients are nonnegative.

There are infinitely many primes at which all the $f_i$ have a root simultaneously. To see this, choose one algebraic root $\alpha_i$ of each and an integral primitive element $\theta$ for the number field they generate. Each $\alpha_i=q_i(\theta)$ for a rational polynomial $q_i$. Write $P\in\mathbb Z[X]$ for the monic minimal polynomial of $\theta$. Then $P$ divides $f_i(q_i(X))$ over the rationals for every $i$. After excluding the finitely many denominators in these polynomial identities, any prime dividing a nonzero value $P(a)$ gives simultaneous roots $q_i(a)$ in its prime field. Infinitely many such primes exist. Otherwise let $S$ be their product and choose an integer $b$ with $c=P(b)\ne0$. The nonconstant integer polynomial $P(b+cSX)/c$ is $1$ modulo every prime dividing $S$, yet takes values of absolute value greater than one, a contradiction.

Enumerate the primes, excluding divisors of the $D_i$, and test all residues for roots of each $f_i$. The preceding argument proves termination. For a common prime $p$ choose $u_i\geq2$ reducing to a root of $f_i$ modulo $p$ and to $1$ modulo $D_i$, by the Chinese remainder theorem. Now set $Q=\prod_i Q_i(u_i)$ and $q=|Q|$. Homomorphism counts into a direct product multiply. For $G_i$ the factor belonging to $i$ vanishes modulo $p$, proving the claim. The resulting constant depends on the chosen list.

## A prime coprime to the target order

Suppose each $G_i$ has rational first Betti number zero. Then the prime $p$ in the construction can be chosen outside any prescribed finite set, with $p\nmid q$. For the trivial projection $h$ its rational cocycles are $\operatorname{Hom}(G_i,\mathbb Q^d)$ and have dimension zero. Every nontrivial projection has a nonzero principal cocycle. Consequently $f_i(0)=1$. Choose the common prime excluding the divisors of all $|T_i|D_i$. Every root modulo this prime is nonzero. Hence $p$ divides neither $u_i$ nor $|Q_i(u_i)|=u_i^{|T_i|}|T_i|$, and it is coprime to their product $q$.

A finite-cover test extends the conclusion to some groups with positive first Betti number. It suffices, separately for each $G_i$, to have a normal subgroup $K$ of finite index $d>1$ with
$$
                 b_1(K)-1\ne d\bigl(b_1(G_i)-1\bigr)
                     \qquad\text{over }\mathbb Q .
$$
Use $T_i=G_i/K$. For the trivial projection the exponent is $d\,b_1(G_i)$. For the quotient projection it is $b_1(K)+d-1$. Indeed assigning the $d$ coordinates of a generator vector to its $d$ lifts in the presentation complex identifies the relator equations with the cellular cocycle equations in that cover. Its first cohomology has dimension $b_1(K)$ and its coboundaries have dimension $d-1$ by connectedness. The two distinct exponents ensure that removing the lowest power of $X$ from $f_i(X)$ leaves a nonconstant integral polynomial with nonzero constant term. Find simultaneous roots for these reduced polynomials, excluding the primes dividing their constant terms and the same finite set as above. All roots are again nonzero and give zeros of the original $f_i$. The proof of the rational Betti-zero case supplies such a cover from any nontrivial finite quotient. By contrast a free group of positive rank has $|\operatorname{Hom}(F_r,Q)|=q^r$, a unit at every prime coprime to $q$.

For the coprime construction, taking the direct power $Q^{p-1}$ if necessary gives $|Q|\equiv1\pmod p$ for the resulting target, and keeps every specified homomorphism count zero modulo $p$. In the rest of the note $q$ always denotes the order of the target actually used.

## Counting the registered sphere sewings

Take for the $G_i$ the fundamental groups of the listed primes other than $S^3$. They have finite presentations and nontrivial finite quotients. The latter assertion follows from Poincaré and residual finiteness of compact 3-manifold groups. Orientation reversal preserves the group. The fundamental group of a connected sum is the free product of the groups of its summands. Maps from a free product to $Q$ can be chosen independently on its factors. Any single listed summand therefore makes the count vanish modulo $p$, whatever the other summands are. For the connected manifolds in the theorem the integer $|\operatorname{Hom}(\pi_1(M),Q)|$ reduces to one for $S^3$ and to zero otherwise in $\mathbb F_p$. [Residual finiteness of 3-manifold groups](https://arxiv.org/abs/1004.3619)

For a connected common seam $F$ mark one basepoint. Each homomorphism of $\pi_1(L_i\cup R_j)$ to $Q$ is a pair of homomorphisms on the two pieces agreeing on the seam, by van Kampen. For each $h:\pi_1(F)\to Q$, let $l_i(h),r_j(h)$ be the respective numbers of extensions. The integer matrix of counts has entries
$$
                 H_{ij}=\sum_{h:\pi_1(F)\to Q} l_i(h)r_j(h).
$$
Its reduction modulo $p$ has rank at most $|\operatorname{Hom}(\pi_1(F),Q)|\leq q^{2g}$. The support equals the sphere cross-pairs and every diagonal entry is one. For any matrix of rank $r$ over a field with nonzero diagonal, the ordered support has weight at least $(\sum_i w_i)^2/r$. Indeed give the indices independent exponential clocks of rates $w_i>0$. Select the indices earliest among the support of their row. Their principal submatrix is triangular in clock order and therefore has size at most $r$. If $d_i$ is the weight of row $i$'s support, taking expectations gives $\sum_i w_i/d_i\le r$. Cauchy–Schwarz yields the asserted bound. Zero-weight indices can be dropped. [Weighted support and elementary sewing tests](cross-sewing-registered-pieces-with-full-cycle-tests.md)

## Several seam surfaces and disconnected pieces

Let the registered seam be $s\geq1$ closed connected orientable surfaces $F_u$ of total genus $G=\sum_u g(F_u)$. Assume every component of a piece meets a seam. Each sewing has a bipartite incidence graph on the components of the pieces, with one edge per seam. Connectedness of the result is equivalent to connectedness of this graph. Collapse each piece away from the seams to its component vertex and send the product collars across their graph edges. On a connected result this map surjects on fundamental groups, since paths inside connected pieces join any two designated incidence points. In particular the graph of every sphere diagonal is a tree. Thus diagonal indices with $a$ left components all have $s+1-a$ right components.

Within each class of fixed $a$, suppose that every *connected* cross other than $S^3$ has at least one prime summand on the fixed list. Then
$$
 \sum_{i,j\text{ in class }a:\ L_i\cup R_j\cong S^3} w_iw_j
 \ \geq\ \frac{(\sum_{i\text{ in class }a} w_i)^2}
                  {\binom{s-1}{a-1}\prod_u |\operatorname{Hom}(\pi_1(F_u),Q)|}.
$$
Consequently the aggregate sphere weight is at least $(\sum_i w_i)^2/(2^{s-1}q^{2G})$ by Cauchy–Schwarz. When all the left pieces are connected the binomial loss is one.

Choose one point on each $F_u$. Within each component of each piece, choose paths between its marked points according to any abstract tree on those points. On the fundamental groupoid of that piece with these objects, count assignments to $Q$ for which the chosen paths all have transport one. The assignments restrict to homomorphisms $h_u:\pi_1(F_u)\to Q$. The resulting extension counts depend only on one side and the tuple $(h_1,\ldots,h_s)$. On a connected cross within the class the incidence graph has $s+1$ vertices and $s$ edges, hence is a tree. The chosen paths in all pieces connect the $s$ marked points. They form a tree because there are $(s-a)+(a-1)=s-1$ of them. Here the tree concerns the abstract endpoints of the paths, so incidental intersections of their images impose no extra normalization. Van Kampen with these basepoints identifies compatible assignments with groupoid assignments on the union. Assignments on a connected groupoid with the tree transports prescribed as one are in bijection with homomorphisms at one basepoint. To extend such a homomorphism take the loop formed from any prescribed path by adding the tree paths at its two ends. This proves the factorization of the genuine closed count on every connected cross without division by any group order.

To suppress the disconnected crosses, orient the abstract path trees just chosen, form their incidence columns on the $s$ points, and remove one fixed row. The determinant of the combined left and right columns is zero on a disconnected cross and $\pm1$ on a tree. Its rank as a function of the two indices is at most $\binom{s-1}{a-1}$ by expansion in the $s-a$ left columns. Multiply it entrywise by the matrix of compatible assignments. Both are over the same field $\mathbb F_p$. Their product has rank at most the product of their ranks by multiplying the separated terms. It has nonzero diagonal and support exactly on the sphere sewings in the class. This proves the bounds, including $s=1$ by the empty determinant convention.

### Homology can exclude additional connected crosses

In the sphere-diagonal theorem it suffices to impose the listed-summand condition only on connected nonsphere crosses with $H_1(M;\mathbb F_p)=0$, where $p$ is the characteristic chosen for the finite target. Multiply the denominator in the within-class bound by $\binom{2G}{G}$. In particular every connected cross with positive rational first Betti number is excluded automatically. This argument works for either choice of target order.

Write $F=\bigsqcup_u F_u$ and take homology with coefficients in $\mathbb F_p$. For each diagonal the Mayer–Vietoris map $H_1(F)\to H_1(L_i)\oplus H_1(R_i)$ is an isomorphism, since its adjacent sphere groups $H_2(S^3)$ and $H_1(S^3)$ vanish. For any orientable piece $W$ with boundary $F$, the kernel of $H_1(F)\to H_1(W)$ has dimension $G$. Indeed the annihilator of the image of $H^1(W)\to H^1(F)$ in boundary homology is this kernel. Boundary Poincaré duality identifies the same image with the kernel via the boundary map on $H_2(W,F)$ and Poincaré–Lefschetz duality. Its dimension is therefore half of $2G$. These arguments apply componentwise. The diagonal isomorphism gives surjectivity onto each individual side, so both target dimensions are $G$.

Concatenate bases of two crossed kernels in $H_1(F)$ and take their determinant. It has rank at most $\binom{2G}{G}$ as a matrix of pairs, by expansion in the first $G$ columns. On an incidence-tree cross the map $H_0(F)\to H_0(L_i)\oplus H_0(R_j)$ is injective. Mayer–Vietoris thus identifies zero crossed first homology with surjectivity of the square $H_1$ map, equivalently with a nonzero determinant. Multiplying the earlier incidence and homomorphism matrices by this determinant over the same field gives the bound. The boundary homology maps use the existing registrations.

### Counting after free handles are disregarded

The coprime target also counts success in a different geometric situation where the accepted closed components are $\#^b(S^1\times S^2)$, allowing $b=0$ and arbitrary multiplicity of components. Suppose all diagonals have this property. Suppose that whenever a cross has a component outside this class, its fundamental group on at least one such component contains a listed group as a free factor, for a list satisfying the coprime-target test. A listed prime summand suffices. Then the accepted cross weight is at least
$$
         \frac{(\sum_i w_i)^2}{\prod_u|\operatorname{Hom}(\pi_1(F_u),Q)|}
                     \ \geq\ \frac{(\sum_i w_i)^2}{q^{2G}} .
$$
Here all crosses may be disconnected, their incidence graphs may have cycles, and the number of seam components incurs no additional factor.

To see this, count all groupoid extensions at the seam basepoints, allowing all transports. Within a connected sewn component with $s'$ marked objects the extension count equals $q^{s'-1}$ times its one-basepoint homomorphism count. Choose paths to the other $s'-1$ points; their transports are free and together with the one-basepoint representation determine the functor. Groupoid van Kampen still factors the full count through the product of the boundary representation sets. Since $p\nmid q$, the transport factor is a unit. Each accepted component has free fundamental group, also giving a unit. Any crossing with a listed free factor has zero count on that component. Thus the support and the diagonal give the asserted inequality for the original coprime target; the optional direct power makes the entries exactly zero or one. In order to count sphere triangulations from these accepted outputs with $b>0$, a construction must still give geometric cuts and caps, their size, and an inverse bound.

## What the estimate pays for

For unit weights a diagonal library of $D$ indices gives at least $D^2/(2^{s-1}q^{2G})$ successful ordered pairs. If every sewn object uses at most $N$ tetrahedra and each unmarked sphere triangulation admits at most $J$ readings as an ordered input pair, the cumulative number of sphere triangulations through size $N$ is at least
$$
                    \frac{D^2}{J\,2^{s-1}q^{2G}} .
$$
For a group registration orbit on which the cross depends only on $u^{-1}v$, each difference has $D$ ordered representatives. There are then at least $D/(2^{s-1}q^{2G})$ successful registrations before forgetting any remaining marks. Both statements require the boundary identifications to be realized in the stated triangulation budget. Abstract names on interchangeable ports may enlarge $J$ factorially.

The same inequality allows a slowly increasing list. For example, let $q_b$ be the maximum of the constants obtained for the lists of prime types with triangulations of at most $j$ tetrahedra, $1\le j\le b$. For any $h(N)\to\infty$, one can take a cutoff $b(N)\to\infty$ sufficiently slowly that $\log q_{b(N)}=o(h(N))$. With $G=O(N)$ and $s=O(N)$ this costs $o(Nh(N))$ in the logarithm. Each connected nonsphere needs only a single prime summand of complexity at most $b(N)$. The bound establishes the sewing count under its topological hypothesis. An unmarked superexponential lower bound still requires a geometrically realized library with enough distinguishable records after the seam is forgotten.
