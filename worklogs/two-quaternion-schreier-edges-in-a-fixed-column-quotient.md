# Two exceptional Schreier edges and a fixed column-group quotient

The [two-coordinate sphere embedding](two-literal-quaternion-returns-carry-the-full-sphere-count.md) also works with exactly two variable directed edges of the regular eight-point quaternion Schreier graph. Every other directed generator edge transports the identity. One choice puts both variable edges in the same generator. Another bounds the orders of the native column permutations as follows. For the pure-triple encoding of **every** original sphere on $N$ tetrahedra, with no restriction on its edge degrees, one obtains on $24\cdot36N$ columns

$$
P^3=Q^6=\sigma^{24}=(\sigma P)^{36}=(\sigma P^{-1})^{18}=1 .
$$

The native first returns are still taken at $P,Q,QP$. The first two displayed orders leave room for an arbitrary return order of $QP$. With a linear change of input size and exponential decoding ambiguity, one may require $(QP)^{540}=1$ as well. The construction recovers the original unrestricted asymptotic counting question even within this fixed finitely presented quotient of the two-generator column group.

## Sparse retractions

In the right Cayley graph use directed edge number $1+3g+i$ from $g$ to $g s_i$, with the [established ordering and tree](a-balanced-free-basis-of-quaternion-return-words.md). Give two cotree edges the independent free letters $a,b$ and all other edges the identity. This defines a retraction $\rho:T\to F(a,b)$ by reading tree-based loops. Two choices of active edges work. Below are all nonidentity triples $\rho(U_{3g}),\rho(U_{3g+1}),\rho(U_{3g+2})$, in that order.

| Edges | Quaternion vertex | Triple |
|---|---|---|
| $1,4$ | $j$ | $(1,a,1)$ |
| | $k$ | $(1,b,1)$ |
| | $-1$ | $(b^{-1}ab,1,a^{-1})$ |
| | $-i$ | $(b,1,b^{-1})$ |
| $1,17$ | $i$ | $(a^{-1}b^{-1}a,b,1)$ |
| | $j$ | $(1,a,1)$ |
| | $-1$ | $(a,1,a^{-1})$ |
| | $-j$ | $(1,1,b)$ |

Each extra face is the product of entries in order $0,2,1$. In either chart the only nonidentity peripheral conjugacy classes up to inversion are $a,b,[a,b]$. The only possibly positive local genus is that of a permutation and a conjugate of its inverse. By the [conjugate-cycle genus inequality](reading-conjugate-cycle-matchings-in-the-pure-mother.md), this vanishes whenever the filled pair has finite abelianization. Apply the inequality to the pair in either order, inverting its entries as needed. Swapping or inverting the two named generators preserves the three peripheral conjugacy classes up to the corresponding free-group automorphism.

For completeness, the words of the 32-word list whose free $\rho$-image is empty normally generate the whole kernel. This requires checking the original cotree words before substitution. In each chart retain precisely those words as relators. Among the fifteen other cotree edges choose a letter occurring just once in one relator, solve for it and freely substitute in every relator. Repeat. The [symbolic verifier](verify_two_edge_quaternion_quotients.py) checks that all fifteen letters disappear and each remaining relator reduces to the empty word while the two active letters have been preserved. Thus the quotient maps isomorphically to $F(a,b)$. For a finite transitive action of that free group, all conjugates of the deleted kernel relators are first returns of length one at their respective sheets. Therefore the based filled stabilizer is exactly that of the two-permutation action with its three peripheral classes. Pullback along the fixed surjection $\rho$ also preserves and detects simultaneous conjugacy. The sphere inequalities of the [two-coordinate reduction](two-literal-quaternion-returns-carry-the-full-sphere-count.md) hold for either sparse chart.

## Orders in the column group

For edges $1,4$, both variable transports lie over $s_0$, on the consecutive edges from $1$ to $i$ and from $i$ to $-1$. The other two generators act on the quaternion coordinate alone.

For the bounded orders choose edges $1,17$. They lie over distinct generators $s_0,s_1$. In the left-action model of the three-phase construction, $P$ increments phase, and $\sigma$ at phase $i$ acts by the inverse right Cayley step $s_i^{-1}$. Keep the inverse right-edge transport. A four-step $\sigma$ circuit crosses at most one active edge, at most once. For $\sigma P$ the coarse return length is six, and for $\sigma P^{-1}$ it is three. At phase zero, in the numerical order $1,i,j,k,-1,-i,-j,-k$, the inverse right-edge transports over those two circuits are respectively

$$
(a^{-1},1,1,b^{-1},a^{-1},1,1,b^{-1}),\qquad
(a^{-1},1,1,1,b^{-1},1,1,1).
$$

The verifier also checks the other starting phases. Every circuit transport in all three lists is $1,a^{-1}$ or $b^{-1}$. Now take $a=q,b=p$ from the [pure-triple encoding](pure-triple-origamis-encode-sphere-triangulations.md). They have orders dividing three and six respectively. Multiplying the coarse return lengths by six proves the exponents of $\sigma,\sigma P,\sigma P^{-1}$. The $Q$ rows are identity, individual generators, or conjugates of their inverses, giving exponent six. Recoverability is the same as in the unrestricted embedding.

## Bounding the remaining face order

Let the input triangulation have edge degrees in $\{4,5,6,9\}$. In the pure-triple pair $p,q$ its commutator or inverse, on each of the three layers, is conjugate to the two-step flag walk of one of the rank pairs $(1,2),(1,3),(2,3)$. Their lengths are respectively three, two, and the degree of the underlying primal edge. This follows by canceling the two reference-colour steps between the factors $P_iP_j^{-1}$ of the pure-triple construction. Hence the commutator order divides $180$. All entries of the extra-face list have order dividing $180$ as well. The column action of $QP$ takes three steps to return to its phase and read the corresponding extra face, so $(QP)^{540}=1$.

Every unrestricted $N$-tetrahedron sphere can first be put in the indicated edge-degree alphabet using at most $18432N$ tetrahedra with at most $\exp(O(N))$ ambiguity. Thus an exponential inventory for the specified fixed quotient's passing actions implies the unrestricted exponential sphere bound. Conversely they still produce spheres with the [induction theorem's](inducing-column-subgroups-from-the-quaternion-kernel.md) bounded ambiguity, so an unbounded exponential base for them suffices. [Bounded-degree reduction and decoding marks](../bounded-edge-retriangulation.md)
