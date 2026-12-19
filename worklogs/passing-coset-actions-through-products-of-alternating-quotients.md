# Passing coset actions through products of alternating quotients

In the [flag mother](mother-group-permutation-coordinates.md) set
$$
 \Gamma=A_4*_{C_3}S_3,\quad P=\langle b,t\rangle,\quad
 p=b^{-1}t,\quad R(H)=\langle H\cap x\langle p\rangle x^{-1}:x\in\Gamma\rangle .
$$
Call a nontrivial finite coset action a pass here when $PH=\Gamma$ and $R(H)=H$. The [intermediate subgroup calculation](all-intermediate-flag-stabilizers-over-a-one-vertex-pass.md) gives, in **every** nontrivial quotient action on $d$ sites,
$$
                    c(b)+c(t)+c(p)=d+2,\qquad c(p)>d/6.       \tag{1}
$$
For the original pass the factors act freely, $12\mid d$ and $c(p)=d/6+2$.

**Theorem.** Take any finite list of pairwise nonisomorphic passes $X_i$ of sizes $n_i\ge 1000$ with image $\operatorname{Alt}(X_i)$, and write $K_i$ for their kernels in $\Gamma$. Then
$$
 \Gamma/\bigcap_i K_i \simeq \prod_i\operatorname{Alt}(X_i).
$$
The only passes whose stabilizers contain $\bigcap_i K_i$ are the original $X_i$, up to equivariant bijection. This covers arbitrary subgroups of the product and allows coincident restrictions to $P$.

The [all-size substitution](alternating-image-at-every-sufficiently-large-degree.md) gives a supply with the full one-vertex growth rate. The result does not require a particular substitution, isolated prime or bound on return lengths.

## A strict inequality on pairs, valid before assuming alternating image

Take any pass of size $n\ge1000$ with return lengths $l_1,\ldots,l_c$ for $p$. The lengths occur in pairs, since $p=(ab)(at)$ is the product of two fixed-point-free involutions. They have [gcd one](the-first-nontrivial-block-period-in-the-flag-mother.md). Since $c=n/6+2$,
$$
 \sum_i(6-l_i)=12,\qquad \sum_i (l_i-\gcd(l_i,6))\ge 8.       \tag{2}
$$
Indeed each positive summand in the second sum is at least four except for $l_i=4$, giving two. If all lengths divide six, one representative per pair must account for deficit six using $5,4,3$, so the only exceptional lengths are threes. If the only nondivisors are one pair of fours, the remaining deficit per representative is four, forcing one pair of twos. Both violate the gcd condition. This also shows $\operatorname{ord}(p)\ge7$, since the mean exceeds five and order six is impossible.

Put $w(u,v)=u+v-2\gcd(u,v)$ and $T=\sum_{i<j}w(l_i,l_j)$. We claim
$$
                                T>3n.                           \tag{3}
$$
Otherwise, with $\bar l=n/c$,
$$
 \sum_i |l_i-6|\le 12+\sum_i |l_i-\bar l|
 \le 12+2T/c\le48.
$$
Thus at least $c-48$ lengths are six. By (2), $\sum_j w(6,l_j)\ge 12+16=28$. Counting only pairs with exactly one six gives $T\ge28(c-48)>3n$.

On the Cartesian square the cycle count of the diagonal $p$ equals
$$
       \sum_{i,j}\gcd(l_i,l_j)=nc-T<n^2/6-n .
$$
For **any two** passes of sizes $n,m\ge1000$, therefore,
$$
                  c_{X\times Y}(p)<nm/6.                      \tag{4}
$$
Indeed $\gcd(u,v)=\sum_{d\mid u,\ d\mid v}\varphi(d)$, so the mixed sum is the scalar product of the vectors with coordinates $\sqrt{\varphi(d)}\,\#\{i:d\mid l_i\}$. Apply Cauchy–Schwarz. In particular a transitive Cartesian product of two such actions is never a quotient of a pass.

## What a subgroup of one alternating factor can do

Let $G=\operatorname{Alt}(X)$ be the image on a pass $X$ of size $n\ge1000$. Suppose the action of $\Gamma$ through this map on $G/U$, $U<G$, is a quotient of some pass. We prove that $U$ is a point stabilizer on $X$.

For an orthogonal $P$-module $L$ use the additive defect
$$
 \delta(L)=\dim L+2\dim L^P-\dim L^b-\dim L^t-\dim L^p\ge0.
$$
To verify the inequality set $x=b^{-1},y=t,z=p^{-1}$, so $xyz=1$. Map the direct sum of the images of $1-x,1-y,1-z$ to $L$ by $(u,v,w)\mapsto u+xv+xyw$. The orthogonal complement of the image is $L^P$, by testing the three terms successively. The kernel contains all triples $((1-x)h,(1-y)h,(1-z)h)$, of dimension $\dim L-\dim L^P$. This proves the inequality by rank and nullity.

On the real permutation module for unordered pairs of $X$, of dimension $D=\binom n2$, the cycle counts of $b,t$ are $D/3,D/2+n/4$. For $p$ the count is
$$
 \sum_i\lfloor l_i/2\rfloor+\sum_{i<j}\gcd(l_i,l_j)
 \le (nc-T)/2 .
$$
By (3) the sum of the three counts is less than $D$. Thus this module has positive defect. The submodule of functions $f_{ij}=v_i+v_j$ is the natural permutation module and has zero defect by (1). Its orthogonal complement $W$ is irreducible for $G$. Indeed $G$ has three orbits on ordered pairs of two-element sets, by intersection size. Hence the commuting algebra has dimension three, exhausted by projections onto constants, the other natural summand and $W$.

Now the permutation module of $G/U$ has zero defect by (1) and $P$ transitivity. It cannot contain $W$. Consequently $W^U=0$, since any nonzero $U$-fixed vector in $W$ would define a surjection onto $W$ by translating that vector over $G/U$.

Every $U$-invariant simple graph on $X$ therefore has indicator $v_i+v_j$. The only possibilities are constant graphs, stars and complementary stars. Indeed two distinct values of $v_i$ differ by one by comparison with a third site. They cannot both occur twice. Thus either $U$ is transitive on unordered pairs, or it fixes a star centre and is transitive on unordered pairs of the other sites. A nonempty proper subset of the pairs avoiding that centre cannot be any of the allowed graphs. Write $m=n$ or $n-1$ for the size of this set of pair-transitive sites.

If $U$ has a nonidentity element with support of size $s\le6$, then $U$ contains the alternating group on these $m$ sites. Indeed for the intersection size $Z$ of this support with a uniform $U$-translate, pair transitivity gives
$$
 \mathbb E Z=s^2/m,\qquad
 \mathbb E Z(Z-1)=s^2(s-1)^2/(m(m-1))<\mathbb E Z .
$$
So some translate intersects in one site. The commutator of the element with that conjugate is a single three-cycle. Its $U$-conjugates cover every pair, so [connected triple supports generate the alternating group](full-alternating-image-already-in-the-modular-subgroup.md#an-isolated-three-cycle). Properness then forces $m=n-1$ and the claim.

Otherwise every nonidentity $g\in G$ fixes a fraction at most $1/(n-2)$ of $G/U$. Choose $g(a)=b'\ne a$. The $n-2$ conjugates by $(a\,i)$ for $i\notin\{a,b'\}$ are distinct, having different preimages of $b'$. The ratio of any two has support of size at most six, since it is a product of two conjugates of three-cycles. After a common conjugation by any odd permutation at most one belongs to $U$. Averaging over that odd permutation proves the assertion, since each composite conjugator is uniform in $G$. Averaging the fixed fractions over the powers of $p$ now gives
$$
               \frac{c_{G/U}(p)}{[G:U]}\le \frac17+\frac1{n-2}<\frac16 ,
$$
contradicting (1). This proves the point-stabilizer claim.

## Combining the factors

Recall the elementary subdirect product argument for nonabelian simple groups. A proper subdirect product identifies two projections by an isomorphism. Induct on the number of factors. If the projection omitting the last factor is full, its kernel inside the last group is normal there. Either the kernel is the whole group or the last projection is a surjective homomorphism from the preceding product. In the latter case exactly one factor maps onto it since the factor images are commuting normal subgroups.

The joint image of $\Gamma$ is therefore the whole product. Otherwise two $K_i$ agree. The point-stabilizer result applied through the first map to the second pass then identifies the two actions, contrary to hypothesis.

Now let $L$ be the image of a stabilizer $H$ containing $\bigcap K_i$ for which $\Gamma/H$ passes. Each projection $L_i$ is either the full factor or a point stabilizer by the one-factor result. There cannot be two point stabilizers, since the action would project onto their Cartesian product of natural sets, contradicting (4).

Each $L_i$ is again nonabelian simple. A single reduced projection has degree $n_i-1$, different from all full degrees since $12\mid n_j$. If $L$ is proper in $\prod L_i$, two full projections are therefore identified by an isomorphism. This yields a quotient action on the cosets of a graph subgroup of $A_n\times A_n$, where $A_n=\operatorname{Alt}(n)$. After applying the isomorphism on one side this is left and right multiplication on $A_n$. For a power of $p$ nonidentity in the first projection, the fixed fraction is at most $1/n$. The equation $u x=x v$ has either no solutions or a centralizer coset of solutions. The centralizer of a nonidentity element is proper and every proper subgroup has index at least $n$, by simplicity and $|A_n|>(n-1)!$. Thus the cycle fraction is at most $1/7+1/n$, again contradicting (1).

Hence $L=\prod L_i$ and exactly one projection is reduced. This proves the theorem.

## A normal-subgroup formulation of the lower bound

At $n=12N\ge1000$ fix a transitive labelled pair $B,T$ generating $A_n$. Let $r(B,T)$ count choices of the image of $a$ extending $(b,t)\mapsto(B,T)$ to a pass. Put $K(B,T)$ equal to the intersection of the kernels of these extensions, with empty intersection $\Gamma$. There is no further division by a centralizer since $C_{S_n}(A_n)=1$. Hence
$$
 [\Gamma:K(B,T)]=(n!/2)^{r(B,T)},\qquad
 [\Gamma:P K(B,T)]=(n!/2)^{r(B,T)-1}\quad(r(B,T)>0).
$$
Here $P$ maps to the diagonal inside the product. Every pass through this single finite quotient is one of the $r(B,T)$ original actions.

There are only exponentially many possible simultaneous conjugacy classes of the pair. Indeed the cyclic orders $b^{-1},t$ give a connected permutation map with $n$ edges and Euler equality by (1). A rooted spanning tree is encoded by a balanced parenthesis word. Distribute the remaining ends in the ordered tree corners by a weak composition, and record the complementary noncrossing pairing by a second parenthesis word. The colour at the root fixes both types by bipartiteness. All records have linear length.

Consequently the [full-rate theorem](alternating-image-at-every-sufficiently-large-degree.md) gives the following equivalent target for the unrestricted superexponential lower bound, using also the [one-vertex reduction](../sphere-reduction.md).
$$
 \limsup_{n=12N\to\infty}\ \frac1n\max_{B,T}
             \log\!\left(1+\log [\Gamma:K(B,T)]\right)=+\infty .
$$
The product theorem evaluates the index given the successful extensions. A lower bound from this formulation requires an independent way of forcing that index to grow.
