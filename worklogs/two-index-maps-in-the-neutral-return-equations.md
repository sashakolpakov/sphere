# Two index maps in the neutral return equations

For maps λ,μ on h numbered sites put
$$ H(\lambda,\mu)=\langle d_1,\ldots,d_h\mid
 d_{\lambda(i)}d_i d_{\lambda(i)}^{-1}=d_{\mu(i)}^2\quad(1\le i\le h)\rangle. $$

There is no nontrivial finite quotient exactly when every directed cycle of μ is a fixed point, independently of λ. Indeed the abelianization has one cyclic direct summand of order 2ˡ−1 for every μ-cycle of length l. The additive equations are dᵢ=2d_{μ(i)}. Remove all off-cycle generators by substitution and go once around each remaining cycle.

Suppose μ has only fixed-point cycles. In a finite image the order of dᵢ is the order of the square of d_{μ(i)}. Every root generator has odd order and all generators in its rooted tree have that same order. If any generator survives, choose the least prime p dividing any generator order and a root r with order divisible by p. On its order-p subgroup conjugation by d_{λ(r)} induces squaring. The multiplicative order of 2 modulo p exceeds one, divides p−1, and divides the order of d_{λ(r)}. A prime divisor of this multiplicative order contradicts minimality of p.

Fix one root r, take any μ-tree directed to r, set λ(r)=r, and choose every other λ(i) freely. Now the abstract group itself is trivial. The root equation gives d_r=1. At each child i of a killed vertex the conjugate of dᵢ is 1 regardless of λ(i). With μ a directed Hamilton path ending at r and λ any permutation fixing r, this gives exactly ((h−1)!)² pairs on the numbered indices. Generator multiplicities stay bounded. More generally, a compatible compact three-manifold presentation with H(λ,μ) as a free factor forces that factor to be residually finite. If μ has only fixed-point cycles then it must vanish. [Residual finiteness](https://arxiv.org/abs/1004.3619)

## Exact test for the earlier one-map group

For μ the identity, the abstract group is trivial precisely when every cycle of λ has length at most three. On a λ-cycle we have the cyclic Higman presentation, trivial for lengths 1,2,3 and infinite for lengths at least 4. Its group is a retract of the full group by killing every generator outside that cycle. When the cycles are trivial, pull back along each tree to kill its generators. This also classifies the abstract groups that vanish in the repo's punctured-triple construction. [Diekert, Laun and Ushakov](https://arxiv.org/pdf/1103.1232) · [Monod, introduction](https://www.epfl.ch/labs/egg/wp-content/uploads/2020/06/var.pdf) · [Punctured-triple reduction](mixed-power-conjugacy-caps-on-punctured-triple-words.md)

Let a_m be the coefficient of zᵐ in A(z)=exp(z+z²/2+z³/3). The number of these λ on h labelled sites is

$$ \sum_{m=1}^h \binom{h}{m}m!a_m\,m h^{h-m-1}
   \;\sim\; 3e^{11/6} h^{h-1}. $$

Choose the m cyclic points and permute them in cycles of size at most three, giving m!a_m possibilities on the chosen points. The directed forest on the h sites with these specified roots has m h^{h−m−1} choices, including m=h. For m<h the rooted forest minor of the complete-graph Laplacian is hI−J on the h−m nonroots. Its eigenvalues are h and m with multiplicities h−m−1 and one. After division by h^{h−1} the m-th summand tends to m a_m and is bounded by it. Their sum is A′(1)=3 exp(11/6). The exact group test thus costs only a factor asymptotic to h/(3 exp(11/6)) among all labelled maps.

## Factoring the equations into marked slots

Use the [neutral interval construction](free-colour-classes-from-neutral-interval-generators.md) with two slots at visit i and a comparison tree within each colour. Take E₀=1 and put dᵢ=EᵢEᵢ₋₁⁻¹, a free basis for the remaining neutral generators. For arbitrary neutral words Uᵢ,Vᵢ use the slots

$$ E_{i-1}^{-1}U_iX_i,\qquad E_i^{-1}V_iX_i. $$

Introducing one name z_c for the common slot value on each tree yields dᵢ=VᵢUᵢ⁻¹ and Xᵢ=Uᵢ⁻¹Eᵢ₋₁z_c. Eliminating the Xᵢ gives a free product of F_g with the neutral group. The split

$$ V_i=d_{\lambda(i)}^{-1}d_{\mu(i)},\qquad
   U_i=d_{\lambda(i)}^{-1}d_{\mu(i)}^{-1} $$

gives H(λ,μ) as neutral factor with six literal native letters per slot. Other splittings of the same product are allowed. A common neutral prefix and suffix on both complete slots of a visit are allowed as well. The common prefix conjugates their equality and the common suffix cancels.

The two distinguished E-endpoints and their Xᵢ recover the numerical path. In the displayed split the two marked difference tokens recover λ(i) and μ(i), even if their indices coincide. All protections need O(h) bits. In the rooted family the map Eᵢ↦1 and Xᵢ↦z_c is a free-basis isomorphism. Each compatible table therefore has native size and faithful free-basis price O(h). Both maps are recorded even with a single data colour, when the remaining disk has only one pairing. A stock of exp(ω(h)) different pairs admitting compatible signed rotations would suffice for the superexponential sphere lower bound. The two factorials above count algebraically successful pairs before this rotation test.

For this literal two-token split the [positive-pole recovery theorem](cyclic-orders-transported-along-repeated-slot-words.md#all-numerical-map-pairs-for-the-literal-two-token-splitting) bounds all pairs admitting the rotations by exp(O(h)) at linear written size. It applies even to noninjective maps. Thus the factorial algebraic count does not survive this realization. Exhaustion of all maps on h=1,…,6 sites gives 1, 4, 27, 250, 2951, 42432 for the one-map cycle test, agreeing with the exact formula.
