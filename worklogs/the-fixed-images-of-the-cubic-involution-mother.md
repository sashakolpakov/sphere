# Fixed images of the cubic involution mother

Use the [tree actions and four-block lift](primitive-tree-actions-and-a-four-block-lift.md)
in $\Gamma=C_3*C_3*C_2$ with $\Delta=\langle x,y\rangle=C_3*C_3$.
Write $d=3n+1$. The following image statements hold for every
sufficiently large $n$. There is no genericity assumption on the
tree or orientation, or any need for the extension test in proving
the image statements.

1. On the tree, $\Delta$ already has image $A_d$ in its natural
   action. For even $n$, so does $\Gamma$ for **every** candidate.
2. In the four-block lift of that tree, $\Delta$ has image
   $A_d^4\rtimes A_4$. For even $n$ and the fixed transport
   $\pi=\rho^{-1}$, the image of $\Gamma$ is $A_d^4\rtimes S_4$.
   The same holds for any even transport.
3. With the numerical tree data fixed, different choices of the
   involution in either even case have different normal cores of
   point stabilizers. In particular the unrestricted comparison
   can count distinct kernels at each of these fixed images.

## The fixed primitive subgroup

Write $X,R$ for the two generators on the tree and $F=R X^{-1}$.
By the [bridge and leaf arguments](primitive-tree-actions-and-a-four-block-lift.md#a-bridge-test-before-choosing-the-involution)
the action is primitive and for $n>1$ is nonaffine. The generators
are even, each has just one fixed site, and $c(F)=n+1$.

Here we use the large-degree classification in
[Neftin and Zieve, Theorems 1.1 and 1.4](https://arxiv.org/pdf/2403.17167#page=2).
Its permutation formulation applies to a primitive product-one
generating tuple of total transposition length $2d-2$ (the
genus-zero case, by the usual Riemann existence correspondence).
Use the tuple $R,X^{-1},F^{-1}$, with lengths $2n,2n,2n$.
Besides the natural alternating and symmetric groups the
possibilities are the solvable affine case, the action on pairs
of distinct letters, and the product case. Theorem 1.4 specifies
the two-element-subset action in the second case. The product
case has a nontrivial quotient which is a 2-group, by factoring
out the two alternating factors. The generators of order three
rule it out. A primitive solvable group is affine, since its
minimal normal subgroup is elementary abelian and transitive,
hence regular.

In the two-element-subset case let the underlying degree be $l$,
so $d=l(l-1)/2$. Each generator fixes exactly two underlying
letters, since an element of order three fixes a two-element
subset exactly when it fixes both letters. In this action the
two generators each have $(l+4)/3$ cycles. By the transitive
cycle inequality, $F$ has at most $(l-2)/3$ cycles there. Write
their lengths $u_1,\ldots,u_b$. The cycle count on two-element
subsets is
$$
  \sum_i\lfloor u_i/2\rfloor+\sum_{i<j}\gcd(u_i,u_j)
   \le lb/2\le l(l-2)/6 < (d+2)/3 .
$$
Indeed inside a cycle the separation determines the orbit,
and between cycles take the difference modulo their gcd. The
bound uses $\gcd(u_i,u_j)\le(u_i+u_j)/2$. But the required
count is $n+1=(d+2)/3$. This leaves only the natural alternating
group by parity.

## The imprimitive image

Call the inner pair $\rho,\tau$. In the
[four-block notation](primitive-tree-actions-and-a-four-block-lift.md#the-same-count-in-four-blocks)
the fixed image $G$ lies in $A_d^4\rtimes A_4$, since all
within-block transports are even. On the blocks it generates
$A_4$ by the two displayed three-cycles. A block stabilizer
acts on its own block by the entire $A_d$. Indeed one can reach
either fixed block by index-preserving steps, use $\rho$ or
$\tau$ there and return. These steps use the common index in
the inter-block triples.

Let $B$ be the kernel on blocks. The element $(R X^{-1})^3$
fixes the first block pointwise and on the second induces
$\tau\rho^{-1}\ne1$. Hence the projection of $B$ on that
second block is a nontrivial normal subgroup of $A_d$, so it
is all of $A_d$. The same holds on all blocks. By double
transitivity on blocks the four projections have pairwise
distinct kernels.

For completeness, for each coordinate $i$ and each $j\ne i$
the kernel of projection to $j$ projects onto factor $i$,
by simplicity and distinctness. Take iterated commutators of
these three kernels. They fix the other factors pointwise and
still project onto $i$ by perfectness. Thus $B=A_d^4$, proving
the fixed image assertion.

With $n$ even, $U$ is even. With even $\pi$ the new generator
lies in $A_d^4\rtimes S_4$, and exchanges two blocks. This
gives the asserted image, with $G$ normal of index two.
On the original tree even $n$ simply puts the last generator
inside the already fixed $A_d$.

## Separating the kernels

The kernel equals the core of any point stabilizer by
transitivity. Equal kernels would give an isomorphism of the
images fixing the prescribed $\Delta$ image pointwise. In the
tree case that is the whole image. In the four-block case the
two involutions would act identically by conjugation on $G$
since $G$ is normal. Their quotient would centralize $G$.
But already $X,R$ act transitively with a unique fixed point
of $X$, so the centralizer is trivial. Thus the two involutions
coincide.

In particular, if $K_n$ maximizes the number of these distinct
passing cores over fixed tree data, in the four-block case with
$\pi=\rho^{-1}$ and the prescribed inner target set, then
$K_n=D_n$ from the
[one-bijection bound](one-bijection-in-the-cubic-involution-mother.md#the-fixed-action-and-the-two-tests)
for sufficiently large even $n$. Its unrestricted upper comparison
uses exactly even $n=2(6N+1-w)$. In both representations every
candidate has the same image, so the growth question is the
count of which kernels satisfy the five-return test.

The large-degree qualification is needed. On the outward two-edge
path with the root at one end, take
$\rho=(1\,3\,5)(2\,4\,6)$ and conjugate it by $(3\,7)(5\,4)$
to get $\tau$. This group has order $168$, of index $15$ in
$A_7$. The [GAP check](verify_cubic_involution_images.g) verifies
this exception and all three image orders on outward paths at
$d=13,19,25$. The proof supplies no explicit uniform threshold.
