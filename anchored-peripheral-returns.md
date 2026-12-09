# A smaller positive peripheral target using triangle incidences

Let \(n=12N\), \(r=N+1\), \(m=\lceil r/3\rceil\), and \(k=r-m=\lfloor2r/3\rfloor\). For every prime \(\ell\) the target \(A=\mathbb F_\ell^k\) suffices for a positive wreath-product sum over all actual free index-\(n\) subgroups of \(\Gamma=A_4*_{C_3}S_3\) which, to factors \(2^r\), equals the number of nonsingular maximal meridian minors over \(\mathbb F_\ell\). The extra information is the incidence of primal edges with triangular faces of the projected action. A class function of the single peripheral word does not specify these incidences. [Full-dimensional formula](positive-homology-count.md) · [Obstruction to using only compressed rank information](compressed-peripheral-returns.md)

The sharper bound over every prime uses only \(k=\lfloor r/2\rfloor\) named directions. Over \(\mathbb F_2\) the singleton certificates defined below suffice at that dimension. Over other fields one may also use a two-row invertible pivot. All expectation and multiplicity formulas below apply with the sharper parameters and the corresponding admissibility test. [Half-dimensional target and sparse matrix proof](anchored-half-rank.md)

## Certificates from triangular faces

For each based flag action use a fixed dual spanning tree. For definiteness number its flags by breadth-first traversal from the base flag in a fixed order of the generators and their inverses; number tetrahedra and face pairs by their least flags and use the resulting edge order to choose the lexicographically first dual spanning tree. This is invariant under based isomorphisms. Write \(D\) for the matrix of abelianized primal edge meridians in the basis of the dual cycle space given by the complementary face pairs, reduced modulo \(\ell\). Orient each row and each meridian arbitrarily. Every row has at most three nonzero entries. Several sides of one triangular face may give the same primal edge; sum all signed contributions in the field before taking the nonzero entries. Numbering and orientation do not affect the conclusions. [Meridian incidence matrix](homology-projector-estimates.md)

Call a set \(J\) of \(m\) distinct primal edges admissible if its columns can be removed as follows. Find a row with exactly one nonzero entry among the remaining columns of \(J\) and remove the corresponding column. Continue until \(J\) is empty. This certifies independence: a relation has zero coefficient at the first removed column, then at every subsequent one. Removing any available column first preserves the availability of every other available column until it too is removed. A queue of rows with one surviving incident column tests this condition using \(O(N)\) operations on the incidence table. The test involves only the columns in \(J\).

Every nonsingular \(r\)-column set \(S\) contains an admissible \(J\). Start with all of \(S\) unprocessed. Choose a row meeting an unprocessed column nontrivially, retain one such column and mark all unprocessed columns in that row as processed. Each step processes between one and three columns. The procedure covers \(S\) because \(S\) has no zero columns, and hence takes at least \(m\) steps. Retain the first \(m\) chosen columns for \(J\). Each witness row meets its own retained column nontrivially and no later retained column, giving the required removal order. This certificate can also exist in singular minors; the other \(k\) return vectors supply the remaining independence test.

## The wreath-product statistic

Write \(q=\ell^k\) and fix the coordinate basis \(v_1,\ldots,v_k\) of \(A\). For a lift \(\widehat\sigma\) of the based flag action \(\sigma\), let \(g=\widehat\sigma(b^{-1}t)\). A primal edge is called zero if either endpoint cycle has return zero, equivalently if both do. Let \(Z_m\) count admissible \(m\)-subsets of its zero edges. For each basis vector let \(c_{v_i}(g)\) count cycles with that return. Define the nonnegative integer
\[
                         Y=Z_m\prod_{i=1}^k c_{v_i}(g).
\]
Let \(B_\ell(H)\) count the nonsingular maximal column sets of \(D\), where \(H\) is the based stabilizer, and let \(a(S)\) count the admissible \(m\)-subsets of \(S\). Exactly
\[
 \frac{1}{2^k k!\,q^{\,n-1}}
       \sum_{\widehat\sigma\mapsto\sigma}Y
       =\sum_{\substack{|S|=r\\ \det D_S\ne0}} a(S),\qquad
 B_\ell(H)\le\sum_S a(S)\le{r\choose m}B_\ell(H).
\]
The sums on the right range over nonsingular sets. There are \(q^{n-1}\) changes of path trivializations for each homomorphism \(H\to A\), all preserving \(Y\). For a contributing homomorphism, the \(m\) chosen zero columns are independent and lie in its kernel in \(H_{\rm ab}\otimes\mathbb F_\ell\). The \(k\) further endpoint cycles returning the \(k\) different named vectors come from distinct edges outside the zero set. These \(r\) columns form a basis: any relation first has zero coefficients at the nonzero images and then at the independent zero columns. Conversely, for a basis \(S\) and admissible \(J\subseteq S\), assign zero to \(J\). Each bijection from \(S\setminus J\) to the named basis and each choice of ends extends to exactly one homomorphism \(H\to A\). This gives \(2^k k!\) records even in characteristic two, where the two ends have equal returns. [Wreath lift disintegration](sphere-subgroup-upper-bound.md)

For the uniform connected projected action followed by a uniform wreath lift, \(f_N=|\mathcal H_N|\) and every based action has \(q^{n-1+r}\) lifts. Thus
\[
 \frac{q^r f_N}{2^k k!}\,\mathbb E Y
 \quad\text{lies between}\quad
 \sum_H B_\ell(H)\quad\text{and}\quad {r\choose m}\sum_H B_\ell(H).
\]
It is positive only on projected actions representing homology spheres over \(\mathbb F_\ell\). The factorial normalization involves \(k!\), since only the nonzero returns are ordered. In particular \(f_N/k!=N^{m}\exp(O(N))\). To obtain an exponential counting estimate from this statistic one would need \(\mathbb EY\le q^{-r}N^{-m}\exp(O(N))\). The certificate removes one third of the named return directions by using incidence information and preserves the full homology restriction. The exponential estimate remains open.
