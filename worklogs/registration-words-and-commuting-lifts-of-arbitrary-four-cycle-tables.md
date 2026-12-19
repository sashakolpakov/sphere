# Registration words and commuting lifts of arbitrary four-cycle tables

Use the [four-cycle action](two-four-cycle-rotations-in-the-cubic-mother.md) of the cubic mother $\Lambda=S_3*_{C_2}S_3$. Repeat a table on $m$ indices over $k$ sheets, joining the copies along one arrow by a full $k$-cycle. On every index arrow $i\to\tau i$ choose a permutation of the sheets. For a fixed base and join, the number of passing registrations by pairwise commuting permutations is at most
$$
                            16^k(4m)^{2k}.                         \tag{1}
$$
If all arrows carry the same permutation, the bound is $16^k$. Counting the base as well, the inventory up to simultaneous relabelling is at most $M_m\exp(O(mk))$, where $M_m$ counts the passing bases. This holds uniformly as $m$ grows, with no balance or other assumption on $V$.

## A presentation on the index arrows

Use $C_i=a_{\tau^{-1}i},D_i=b_{\tau^{-1}i}$, so $U$ is independent of $\tau$. Write $i^+=\tau i$, $i^-=\tau^{-1}i$, and use
$$
\begin{aligned}
 U&=\prod_i(A_i\,B_i\,C_i\,D_i),&
 K&=\prod_i(A_i\,D_{i^+}\,C_i\,B_{i^+}),\\
 J&=\prod_i(A_i\,C_{i^+})(B_i\,D_{i^+}),&
 X&=VU,\quad Y=XJ,\quad Z=XK .
\end{aligned}
$$
The [dual presentation](the-dual-words-and-the-fixed-involution-of-the-four-cycle-action.md) gives necessary connected plane pairs $(X,U^{-1}),(X,K)$ and the equalities $c(Y)=c(X),c(Z)=c(V)$. Products of permutations apply the right factor first. Group words are read from left to right in traversal order.

Assign an element $w_i$ of **any group** to each index arrow. Give the marks two lists of labels.
$$
\begin{array}{c|cccc}
 j&A_i&B_i&C_i&D_i\\\hline
 f_j&w_i&w_i&w_{i^-}^{-1}&w_{i^-}^{-1}\\
 e_j&w_i&w_{i^-}^{-1}&w_i&w_{i^-}^{-1}
\end{array}                                                        \tag{2}
$$
If the base passes, the only assignment with trivial forward $f$ products on every $Y$ cycle and trivial forward $e$ products on every $Z$ cycle is $w_i=1$ for every $i$. Equivalently, those two lists of words normally generate the free group on the index arrows.

Indeed there are potentials $p_j$ constant on $X$ cycles with
$$
                          p_j^{-1}p_{Kj}=e_j.
$$
Use the connected plane pair $(X,K)$. Its edges are the marks between the cycles of $X$ and $K$. Put a potential $p$ at each $X$ vertex and a potential $q$ at each $K$ vertex. Choose constants $b_j$ with $b_j^{-1}b_{Kj}=e_j$, possible since the $e$ products around $K$ are one by (2). The equations $p_j=q_j b_j$ integrate along a spanning tree. The face products are precisely the $Z$ products, since crossing from $j$ to $Kj$ reads $b_j^{-1}b_{Kj}$. The complementary edges form a tree on the faces, so leaf deletion enforces the remaining equations. This is the [rotation-system lemma](two-plane-charts-for-unrestricted-dihedral-returns.md#recovery-of-potentials-on-a-rotation-system).

In particular $p_{A_i}=p_{C_i}=t_i$ and $p_{B_{i^+}}=p_{D_{i^+}}=t_i w_i$. At each mark $j$ the factor in the dual word (2) of the linked presentation, with $s=p$, is exactly
$$
                          p_j f_j p_{Jj}^{-1}.                      \tag{3}
$$
For instance at $A_i$ it is $t_i w_i t_{i^+}^{-1}$, and at $D_i$ it is $t_{i^-}(t_{i^{--}}w_{i^{--}})^{-1}$. At $B_i,C_i$ it is $p_{B_i}t_i^{-1},t_i p_{B_i}^{-1}$ respectively. Since $p_{Jj}=p_{Yj}$, products of (3) telescope up to conjugacy to the $f$ products. Normalize $p$ by a common left translation. The dual presentation of a passing base is trivial, so all $p$ agree. This proves the assertion.

In particular the integer matrix of exponent sums of these $c(Y)+c(Z)=3m+2$ words has rows spanning **all of** $\mathbb Z^m$. For any prescribed abelian target the cycle products recover the $w_i$ by a fixed integer left inverse.

## The lift and descent to the base

Fix a mark $j_*$ and a full cycle $H$ on the $k$ sheets. Lift $X$ without changing sheets except that the arrow from $j_*$ applies $H$. Lift $\tau$ by sending $(i,s)$ to $(i^+,\sigma_i s)$. Build $U,J,K$ from these indices and the lifted $\tau$ using the formulas above. Use hats for the resulting permutations. A single full return gives
$$
 c(\widehat X)=k c(X)-(k-1),\qquad c(\widehat V)=k c(V)-(k-1).
$$
Assume the lift passes. All required connected pairs project to connected pairs. The first cycle equality descends by substitution. The base pairs $(V,UJ)$ and $(X,K)$ thus give $c(Y)\le c(X)$ and $c(Z)\le c(V)$. Since $c(\widehat Y)=c(\widehat X)$ and $c(\widehat Y)\le k c(Y)$, the first inequality is equality. The same argument gives equality for $Z$.

The original word group of the lift maps onto the original word group of the base. Send each letter on a lifted $Z$ cycle to the letter of its projection, choosing compatible roots. The original labels project letter for letter. Each lifted $V$ cycle reads a positive power of a base relator up to cyclic shift. Every base generator occurs as a projected letter. Thus a passing lift requires a passing base, and the assertion about (2) applies.

## Counting the registrations

Suppose now that the $\sigma_i$ commute. In the $Y$ list let $P_R$ be the product of $f_j$ on the cycle $R$ with $w_i=\sigma_i$. Similarly use $e_j$ on $Z$. In each list exactly one cycle $R_*$ traverses the modified $X$ arrow. Its sheet return is conjugate to $H P_{R_*}$. Every other sheet return is $P_R$. Commutativity removes the distinction between word order and permutation composition here. Write $P_*=P_{R_*}$ separately for each list. In each list $\prod_R P_R=1$ by (2). With $|g|=k-c(g)$, the two lifted equalities each give
$$
               |H P_*|+\sum_{R\ne R_*}|P_R|=k-1=|H|.
$$
Since $|H|\le |H P_*|+|P_*|\le |H P_*|+\sum_{R\ne R_*}|P_R|$, both inequalities are equalities. Each $P_*^{-1}$ is on a transposition geodesic from the identity to $H$, giving at most $4^k$ choices by the noncrossing partition count.

On each orbit of the abelian group generated by the $\sigma_i$, every nonidentity restriction of a group element acts without fixed points. On an orbit of size $q$ it has length at least $q/2$. Equality $|P_*|=\sum_{R\ne R_*}|P_R|$ holds separately on each orbit by additivity and the triangle inequality. Since the left side is at most $q-1$, at most one other cycle has nontrivial product there. That product is $P_*^{-1}$ on the orbit.

The two distinguished permutations already determine the orbits. Indeed all products preserve each orbit of the subgroup they generate, by the preceding restriction formula, and the integer left inverse expresses every $\sigma_i$ in the cycle products. For each orbit and each list name the exceptional other cycle if the distinguished restriction is nonidentity. This costs at most $(4m)^{2k}$. All cycle products and hence all registrations are now determined. If all $\sigma_i=\sigma$, the products are known powers of $\sigma$. The distinguished powers generate $\langle\sigma\rangle$, since on every orbit each other power restricts either to the identity or to the inverse distinguished power of its list. More explicitly, on a $\sigma$ cycle of length $d$ the two distinguished exponents and $d$ have gcd one by the integer left inverse. Thus their gcd with the order of $\sigma$ is also one. The order is the least common multiple of the orders of the two powers, so Bézout recovers $\sigma$. This proves (1).

For each base take $H$ in standard numerical order by renaming all sheets together, then choose the modified arrow in $4m$ ways. These costs and (1) are $\exp(O(mk))$. The argument does not bound arbitrary noncommuting registrations, or lifts with several independent modifications of $X$.

[Checks on the original and lifted permutations](verify_four_cycle_registration_words.py)
