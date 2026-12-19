# Orbit congruences and singleton runs in the cubic comparison

Use the [relative cycles of the cubic mother](relative-cycles-and-common-voltage-lifts-in-the-cubic-mother.md). For numerical roots $Q,K$ of $D^2=YDZ$ put
$$
        \pi=Q^{-1}K,\qquad \beta=Q^{-1}\pi Q,\qquad
        \gamma=Z^{-1}\pi Z,\qquad \beta\pi=\gamma .
$$
Any two of these permutations generate the same joint orbit partition $\mathcal O$. They have the same total number $c$ of cycles. Write $c_\rho(O)$ for the number of cycles of $\rho$ within $O$, including singletons, and put
$$
           e=c-|\mathcal O|=\sum_{O\in\mathcal O}(c_\rho(O)-1).
$$
The individual summands may depend on $\rho$. For unimodular native matrices, $e$ is the rank of the possible relative returns. The tests below need only the numerical equation.

We give exponential-rank tests imposing separate cycle congruences on **each** joint orbit, along with a cancellation test on runs of singleton cycles. We also bound the number of roots in terms of a uniform pairwise bound on $e$.

## Why a diagonal test suffices

If $e=0$ the three cycle partitions all equal $\mathcal O$. Conjugacy then says $Q,Z$ permute these blocks. Under transitivity of $\langle Y,Z\rangle$ the blocks have equal size, since $Y=Q^2 Z^{-1}Q^{-1}$. A single common arrow gives a singleton block, hence $Q=K$. The converse is immediate. When the coefficients generate the symmetric group, the only other possible case for $e=0$ is one full $\pi$ cycle, since a nontrivial proper block system is impossible. In the [two-shore comparison](long-alternating-cycles-for-extensions-of-the-cubic-mother.md) a nonidentity change has nontrivial cycles in pairs, ruling this out.

A matrix on a family of roots with nonzero diagonal and rank at most $R$ has a row with at least $|\mathcal F|/R$ nonzero entries. Indeed the supports of a row basis cover all columns. We use entrywise products on the **same** field to impose several tests, multiplying the rank bounds by tensoring the factorizations. This gives a single reference with many surviving alternatives. No pairwise condition on those alternatives follows. If the matrix vanishes on all distinct pairs in the family, the family has size at most $R$.

## Boundary cost from the return rank

Let $D=\operatorname{supp}\pi$ and $a=|D\setminus Z^{-1}D|$. Since $Z^{-1}D$ is the support of $\gamma$, $a$ also counts the $\pi$-fixed sites moved by $\gamma$, equivalently by $\beta$ since $\beta\pi=\gamma$.

Suppose every nontrivial cycle of $\pi$ has length at least $d\ge2$. In a nonsingleton joint orbit $O$ with some $\pi$ motion, each fixed site contributes one to $a$, and at least one moving cycle remains. Thus $c_\pi(O)-1$ pays for all those sites. In an orbit with $\pi$ trivial, $\beta=\gamma$ is a single cycle of length $s=|O|\ge d$. This orbit contributes $s$ to $a$ and $s-1$ to $e$. Hence
$$
                       e\ \ge\ (1-1/d)a.                         \tag{1}
$$
In particular the factor is $2/3$ for odd cycles. Only the lower bound on the sizes of the nonsingleton, entirely $\pi$-fixed orbits is needed. The congruence test below gives $d=p$ on these orbits for a chosen prime $p$.

If $a=0$ then $\pi$ and $\gamma$ have the same support. The equation $\beta=\gamma\pi^{-1}$ and equal support sizes show that $\beta$ also has this support. Consequently $D$ is invariant under $Q,Z$. With transitive coefficients and one common arrow this gives $Q=K$.

For a family with transitive coefficients, fix the image of one name across the family at a loss of at most $n$. Write $x_i=\mathbf1_{Qi=Ki}$. The matrix with entries
$$
       \prod_{j=1}^{L}(a-j),\qquad
       a=\tfrac12\sum_i(x_i-x_{Zi})^2
$$
over the rationals has nonzero diagonal and vanishes for $1\le a\le L$. Its rank is at most $\sum_{s\le\min(2L,n)}\binom ns n^s$. Expand into squarefree monomials in the $x_i$, using $x_i^2=x_i$. Each monomial is equality of two ordered image lists on $s$ sites, a sum of at most $n^s$ rank-one matrices. In particular a bound $e\le E$ on every pair gives
$$
                |\mathcal F|\le n\exp(O(E\log(2n)))
$$
by taking $L=\lfloor 2E\rfloor$ in view of (1). This is exponential for $E=O(n/\log(2n))$.

## A colour factorization

All colourings are functions on the names. For $\rho\in\{\pi,\beta,\gamma\}$ write $F_\rho=1,Q,Z$ respectively, so $\rho=F_\rho^{-1}Q^{-1}KF_\rho$. For a colouring $s$ with $d$ colours the condition $s\rho=s$ is equality of
$$
              (sF_\rho^{-1}Q^{-1})K=sF_\rho^{-1}.
$$
A row supplies the two colour arrays in parentheses and on the right, and a column checks the displayed equality. Thus a sum over $s$ with arbitrary row weights, requiring $s\rho=s$ and $(\phi s)\tau=\phi s$ for a map $\phi$ to $d_0$ colours and a different $\tau$, has rank at most $(d d_0)^{2n}$. More explicitly, index the rank-one terms by four arrays $a,h,b,k$ of the respective alphabet sizes $d,d,d_0,d_0$. The row coefficient sums the weights of all colourings supplying $(a,h)$ for the first equality and $(b,k)$ for the second. The column coefficient is $\mathbf1_{aK=h,\ bK=k}$.

For $\rho=\pi,\tau=\gamma$ one can omit $k$, since $k=(\phi h) Z^{-1}$ is known from $h$. This gives the bound $(d^2 d_0)^n$ and realizes joint invariance of the projected colours under $\pi,\beta$ because $\beta\pi=\gamma$.

## Separate congruences in every orbit

Fix a prime $p$ and work over $\mathbb F_p$. Choose $\rho$ among the three permutations. The test is
$$
                        c_\rho(O)\equiv1\pmod {p-1}
                            \quad\text{for every }O.               \tag{2}
$$
For each $r\in\{1,\ldots,p-1\}$ use $m_r$ copies of a label $r$, where $m_r$ is the representative between $1$ and $p-1$ of $r^{-1}\bmod p$. Every copied label has $r$ shades. Require the full colour (copied label and shade) constant along $\rho$ cycles and the copied label constant along $\tau$ cycles for any other $\tau$. Then the label is common to the whole joint orbit while the shades are independent on its $\rho$ cycles. The matrix counting these assignments modulo $p$ factors as
$$
                \prod_{O\in\mathcal O}\sum_{r=1}^{p-1}
                    r^{c_\rho(O)-1}.
$$
Each factor is $-1$ if (2) holds and zero otherwise, by the geometric sum on $\mathbb F_p^\times$. The diagonal is nonzero. The colour bound uses $d_0=\sum_r m_r$ and $d=\sum_r r m_r$, independent of $n$. The three tests can be multiplied for the same prime.

For any marked subset $S$ write $h_\rho(O,S)$ for the number of $\rho$ cycles contained wholly in $O\cap S$. Using one copy of each $r$, allow all its shades on $S$ and just shade one outside $S$. Give every site in $S$ weight $r^{-1}$. This replaces the exponent by
$$
                          h_\rho(O,S)-|O\cap S|.
$$
It vanishes on diagonal comparisons, so the corresponding test again has nonzero diagonal. One can likewise impose $|O|\equiv1\bmod(p-1)$ with $m_r$ copies, one shade, and site weight $r$ throughout. For $p=3$ the latter condition follows already from (2) when all $\rho$ cycles are odd.

## Cancelling singleton runs

Here is a different test over any field of characteristic different from two. With colour values $0,+,-$ in that order take
$$
 W=\begin{pmatrix}
 1&-1/2&-1/2\\
 1&0&-1\\
 1&-1&0
 \end{pmatrix},\qquad
 W^j=\begin{pmatrix}
 0&0&0\\
 0&1/2&-1/2\\
 0&-1/2&1/2
 \end{pmatrix}\quad(j\ge2).
$$
The formula follows by multiplying twice and then once more. Use
$$
               M_{Q,K}=\sum_{s\pi=s}\prod_i W_{s_i,s_{\beta i}}.  \tag{3}
$$
The diagonal is one because $\operatorname{tr}W=1$. Reindexing the product by $\pi$ gives the identical expression with $\gamma$ in place of $\beta$. This use of the square equation gives a rank bound of $27^n$. Index the terms by three three-colour arrays $a,h,b$. The row factor is $\mathbf1_{a=hQ^{-1},\ b=h Z^{-1}Q^{-1}}$, and the column factor is
$$
                       \mathbf1_{aK=h}\prod_i W_{h_i,\,b_{KZi}} .
$$
Indeed $h=s$, the equality $aK=h$ imposes $s\pi=s$, and $bKZ=s\gamma$.

To read (3), form a directed graph on the $\pi$ cycles with one arc per $\beta$ step. A singleton vertex has one incoming and one outgoing arc. A $\beta$ cycle entirely on singleton vertices contributes $\operatorname{tr}W^j=1$, including length one. Remove these cycles. Replace any path through one or more consecutive singleton vertices by a single marked arc between its nonsingleton ends, allowing equal ends. Summing the internal colours gives the displayed power of $W$. The arcs that were already between nonsingletons will be called direct arcs.

A nonzero sum requires a set $U$ of nonsingleton vertices with all the following properties.

1. Every marked arc has both ends in $U$.
2. The direct arcs induced by $U$, ignoring orientations, give a bipartite graph. In particular no vertex of $U$ has a direct loop.
3. Every connected component of this induced graph, including an isolated vertex, contains an even number of marked arc ends counted with multiplicity.

Indeed take $U$ to be the vertices of nonzero colour. The power of $W$ forces the first property and the two equal-sign diagonal entries of $W$ vanish, forcing the second. For a fixed $U$, assign signs on this bipartite graph. Each direct arc has weight unchanged by reversing both nonzero signs or by reversing the only nonzero sign. Each marked arc has weight one half the product of its endpoint signs. Flipping all signs on any component violating the last property is therefore a sign-reversing involution. This proves the necessity. In particular, a single run with an endpoint on a vertex carrying a direct loop kills (3).

The test concerns every singleton run simultaneously. Pure singleton orbits contribute one, which explains the separate usefulness of the orbit test (2). These conditions still permit comparisons with many moved sites.

[Checks of the colour factorizations, boundary estimate, transfer matrices and cancellation](verify_cubic_orbit_comparisons.py)
