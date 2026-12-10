# An order-two exceptional fibre and an odd number of asymmetric cusp choices

Let $V$ be a compact connected orientable Seifert manifold with nonempty torus boundary and orientable planar base orbifold of negative orbifold Euler characteristic. Let $\rho$ be an orientation-reversing involution preserving every boundary torus, with nonempty fixed curves on each. Suppose at least one exceptional fibre remains in $V$.

There is the following positive extension of the [planar-product mirror filling](one-asymmetric-slope-on-a-nonorientable-mirrored-handlebody.md#a-positive-fraction-of-simultaneous-half-integer-choices):

* If any simultaneous filling gives $S^3$, then $V$ has exactly one exceptional fibre, of order two.
* Conversely, with that single order-two fibre, the canonical short mirror slopes described below give sphere fillings. There are an odd number $2u+1$ of Möbius cusps. The exact successful fraction among their independent binary choices is
  $$
  \frac{2\binom{2u+1}{u}}{2^{2u+1}}
  =\frac{\binom{2u+1}{u}}{4^u}
  =\Theta((u+1)^{-1/2}).                       \tag{1}
  $$

Here an exceptional fibre means one already present before the boundary fillings. The necessity assertion allows arbitrary filling slopes, not just the canonical choices. Negative orbifold Euler characteristic is a hypothesis on this supplied Seifert structure; it excludes the solid-torus and Euclidean fibration ambiguities.

## Why the retained exceptional fibre must have order two

Write $f$ for an oriented regular fibre. First, no boundary component can be filled along $f$ in a sphere filling when an old exceptional fibre exists. In the standard Seifert presentation, killing $f$ leaves the old exceptional relations $x_j^{\alpha_j}=1$. Use one fibre-filled boundary generator to eliminate the global product relation. All other filled boundaries add relations only on their own boundary generators. The resulting group is a free product containing every old cyclic factor $C_{\alpha_j}$, so is nontrivial.

Thus every sphere filling extends the Seifert fibration. Its base is $S^2$, with all old exceptional fibres retained and possibly additional ones. A Seifert fibration of $S^3$ has at most two exceptional fibres, of coprime orders. The group calculation already gives the needed restriction: three or more cone points have a nontrivial triangle-orbifold quotient, and two cone points have cyclic orbifold group of order the gcd. The familiar two-solid-torus description supplies the classification. [Hatcher, *Notes on Basic 3-Manifold Topology*, §2.1, Theorem 2.3](https://sschleimer.warwick.ac.uk/Teach/2018_3MFDS/References/Hatchers_notes.pdf#page=28)

For a Seifert structure of negative orbifold Euler characteristic, a homeomorphism can be isotoped to preserve the fibres; the induced boundary slope maps are unchanged. This follows from the vertical-annulus proof of fibration uniqueness. Consequently $\rho$ permutes the old exceptional fibres, preserving their orders, and sends $f$ to $\epsilon f$ for one sign $\epsilon$. [Hatcher, Proposition 2.4 and its boundary-case proof](https://sschleimer.warwick.ac.uk/Teach/2018_3MFDS/References/Hatchers_notes.pdf#page=29)

If two old exceptional fibres remained, their orders would be coprime and hence distinct. Each would be preserved individually. Around any individually preserved exceptional fibre choose a section curve $s$, so its meridian is $\alpha s+\beta f$, with $\alpha>1$ and $\gcd(\alpha,\beta)=1$. On this torus,
$$
 \rho f=\epsilon f,\qquad \rho s=-\epsilon s+t f.
$$
Preserving the meridian gives $\alpha t=-2\epsilon\beta$. Thus $\alpha\mid2$, so $\alpha=2$. Two such orders cannot be coprime. At least one old exceptional fibre was assumed, proving that precisely one remains and its order is two.

This argument uses a fibre-preserving representative only for the slope calculation; it does not assert that an arbitrary isotopy preserves the involution equation pointwise.

## Exact simultaneous filling formula

Drill the single exceptional fibre. The result is $F_{0,k+1}\times S^1$. Choose section curves $s_0,s_1,\ldots,s_k$ with sum zero, where cusp 0 is refilled along
$$
                          2s_0+\beta f,
                   \qquad \beta\text{ odd}.
$$
No normalization of the odd integer $\beta$ is needed. In these section coordinates,
$$
 \rho s_i=-\epsilon s_i+t_i f,\qquad
 t_0=-\epsilon\beta,\qquad
 \sum_{i=1}^k t_i=\epsilon\beta.                \tag{2}
$$
The first equality follows from boundary orientation, the second from the exceptional meridian, and the third from the section relation. Therefore an odd number $2u+1$ of external $t_i$ are odd.

The fixed-curve assumption identifies even $t_i$ with annular quotient cusps and odd $t_i$ with Möbius quotient cusps. It excludes fixed-point-free glide involutions, whose quotients are Klein bottles. On cusp $i$, the action on $s_i+x f$ is
$$
                         x\longmapsto-\epsilon t_i-x.
$$
Set $x_i^*=-\epsilon t_i/2$. At an even cusp use its invariant section slope $s_i+x_i^*f$. At an odd cusp choose
$$
           s_i+(x_i^*+\eta_i/2)f,\qquad \eta_i\in\{-1,1\}.
$$
These two primitive slopes meet both primitive mirror eigen-slopes once, so they are the intrinsic two short choices already available on the original Möbius cusp grid. Equation (2) gives
$$
 e=\frac\beta2+\sum_{i=1}^k x_i
   =\frac12\sum_{t_i\text{ odd}}\eta_i.         \tag{3}
$$
All external slopes meet the fibre once, so introduce no further exceptional fibres. The result has base $S^2$ and one order-two exceptional fibre. It is a lens space, with cyclic fundamental group of order
$$
                            |2e|=\left|\sum\eta_i\right|.
$$
The sign convention can also be checked directly: use $x^2f^\beta=1$ for the exceptional meridian and $x\prod_i d_i=1$ for the base relation. The external fillings give $d_i=f^{-x_i}$, hence $x=f^{\sum_i x_i}$ and the remaining relation is $f^{\beta+2\sum_i x_i}=1$.
The sum is odd, hence never zero. It is $S^3$ exactly when the signed sum is $+1$ or $-1$. These are the two binomial layers counted in (1). In particular both choices succeed when $u=0$.

## Producing this case and retaining the linear mesh bound

The case is attained from the existing product construction. Start with an actual twisted interval bundle over a planar surface whose vertical boundary has $2u+2$ Möbius components. Its oriented mirror is a planar surface times $S^1$. Fill one Möbius cusp along its invariant eigen-slope transverse twice to the fibre. This produces the one order-two exceptional fibre and leaves $2u+1$ Möbius cusps. Keep enough other boundary components to satisfy the negative orbifold Euler hypothesis; with one cone point of order two, two external boundary components suffice.

The mirror extends over that invariant filling. Its quotient after filling may have an isolated cone-on-$\mathbb{RP}^2$ point; **no claim that the new quotient half is a manifold is needed**. The filled upstairs space is an ordinary orientable Seifert manifold, and the remaining cusp involutions are unchanged.

If the supplied $V$ is obtained by canonical invariant fillings of an $n$-block CFMP mirror, all the new slopes in (3) are original cusp eigen-slopes or their common distance-one neighbours. They and transverse core curves have total length $O(n)$ on the original cusp grids. The [existing relative filling construction](one-asymmetric-slope-on-a-nonorientable-mirrored-handlebody.md#tetrahedra-inverse-and-a-half-handlebody-test) therefore completes and marks the sphere in $O(n)$ tetrahedra, without drawing the section used in (2). Drilling the retained filling cores recovers the original exterior and its CFMP table.

This expands the certified class of partial fillings and removes a potential exponentially small final filling fraction. It supplies no new superexponential count of distinct input tables by itself.

## Executable checks

[`verify_order_two_mirror_fillings.py`](verify_order_two_mirror_fillings.py) checks (2)–(3), both fibre signs, odd exceptional coefficients, nonzero section changes, every binary choice through 13 odd cusps, the exact binomial count, and the invariant order-two creation slope. Optional Regina checks construct the actual closed Seifert spaces and recognize the sphere cases, checking the predicted first homology in every case. This is a Seifert-filling regression; it does not certify that an arbitrary CFMP partial filling has the required Seifert structure.

The default regression passed 87,376 exact choices. Regina 7.4 passed all 56 distinct closed Seifert fixtures requested by those cases. The successful counts for $1,3,5,7,9,11,13$ odd cusps are respectively $2,6,20,70,252,924,3432$.
