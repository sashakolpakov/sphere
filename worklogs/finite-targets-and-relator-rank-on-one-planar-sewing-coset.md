# Homology and finite-group tests on a single planar sewing coset

Take a connected bipartite plane map on a specified set of $m$ edges. The $h$ plus vertices index free generators. Let $A,B$ be the two star rotations and fix one sewing $s_0$ with $s_0 B s_0^{-1}=A^{-1}$ whose cycle words present the trivial group. Let $K$ be any subgroup of the centralizer of $A$ and $t$ the number of edge positions moved by at least one member of $K$. Write $G_s$ for the group presented by the positive cycle words of $s$ and $c(s)$ for their number. A trivial $G_s$ gives an unmarked sphere of exactly $m$ tetrahedra, with at most $8m$ successful sewings per output. These facts include redundant relators. For the full centralizer the stock has size $3^g2^k g!k!$ when there are $g$ trivalent and $k$ bivalent vertices per bank. [Native sewing and inverse](positive-presentations-and-binary-planar-rotations.md#a-single-permutation-coset-with-one-group-condition)

## A determinant that charges every surviving homology class to a lost cycle

Fix a prime $p$. Put $b_p(s)=\dim H_1(G_s;\mathbb F_p)$. On at least
$$
                         \frac{|K|}{\binom{2t}{t}}
                         \tag{1}
$$
distinct sewings $s\in Ks_0$ one has
$$
                         b_p(s)+c(s)\le c(s_0).
                         \tag{2}
$$
In particular, if the number of cycles never falls below its value on the sphere diagonal, at least (1) of the actual native sewings have zero mod-$p$ first homology. If the seed is balanced, $c(s_0)=h$, then (2) is equality, and the cycle words of every sewing counted in (1) have linearly independent exponent vectors. If in addition every sewing yields a compact manifold with only spherical boundary before capping, compressing the genus-$h$ surface gives at least one sphere, so $c(s)\ge h$ throughout. In that case (1) counts mod-$p$ homology spheres among the closed outputs of the native construction. The distinction matters when the sewn table has a blue vertex with a positive-genus link.

To prove (1), form the $m$-by-$h$ matrix $D$ indicating the plus block of each edge. The permutation matrix $P_s$ sends the basis vector of $e$ to that of $s(e)$. Set
$$
                         J_s=[\,I-P_s\mid D\,].
$$
A vector in the left kernel of $I-P_s$ is constant on each cycle. Multiplication by $D$ on these vectors gives the exponent-sum matrix of the relators. Its rank is $h-b_p(s)$. Consequently
$$
          m-\operatorname{rank}J_s=c(s)-h+b_p(s).
$$
Choose a fixed nonzero minor of $J_{s_0}$ of order $\operatorname{rank}J_{s_0}$. Denote the same minor at $s$ by $f(s)$, using the empty determinant convention if necessary. Whenever $f(s)\ne0$, the rank cannot have dropped from the seed, giving (2).

For $w\in K$, this minor is of the form $\det(L+X P_{w|U}Y)$ with fixed rectangular factors and constant square matrix $L$. Here $U$ is the $t$-element support of the action, since $P_w$ is the identity off $U$ and the columns involving $s$ come from $P_w P_{s_0}$. Expanding by multilinearity and Cauchy–Binet expresses $f(ws_0)$ as a fixed linear functional of the matrices $\bigwedge^j P_{w|U}$ for $0\le j\le t$. At $w=u^{-1}v$ the matrix in each exterior degree factors as the representation at $u^{-1}$ times the representation at $v$. A linear functional of that product is a sum of at most $\binom tj^2$ terms separated in $u,v$. Thus $(f(u^{-1}v s_0))_{u,v\in K}$ has rank at most $\sum_j\binom tj^2=\binom{2t}{t}$. Its diagonal is nonzero. A matrix of rank $r$ with a nonzero diagonal of size $d$ has at least $d^2/r$ nonzero entries. Each difference in $K$ occurs $|K|$ times. This proves (1). [Directed support lemma with proof](cross-sewing-registered-pieces-with-full-cycle-tests.md)

## Removing the generator coordinates from the determinant

Every group element commuting with $A$ permutes whole plus blocks. If it moves one slot, it moves every slot on that $A$-cycle. Thus the moving set is a union of $b$ whole blocks. Put $d_0=t-b$. The denominator in (1) can be reduced to $\binom{2d_0}{d_0}$. To see this quotient the slot vector space by the span of the columns of $D$, which form one primitive block indicator per generator. With quotient map $\rho$,
$$
    \operatorname{rank}J_s=h+\operatorname{rank}\bigl(\rho(I-P_s)\bigr).
$$
For $s=w s_0$ the second term is the rank of $\rho-\bar P_w\rho P_{s_0}$. The quotient on all the fixed blocks is unchanged by $w$, and on the moving blocks its dimension is $d_0$. The same fixed-minor and exterior-power expansion now takes place on that smaller representation. This works also in characteristics dividing block lengths, since only the quotient is taken and the fixed and moving blocks are separate direct summands. In particular the bound is $\binom{4g}{2g}$ on the full cubic orbit and $\binom{2(2g+k)}{2g+k}$ on the full mixed orbit.

## A finite target on the very same moving positions

Let $Q$ be a finite group of order prime to $p$ and let $a\in\{1,\ldots,p-1\}$ satisfy $a|Q|\equiv1\pmod p$. Write $d=a|Q|$ and $H_Q(s)=|\operatorname{Hom}(G_s,Q)|$ in $\mathbb F_p$. Then
$$
       \operatorname{rank}_{\mathbb F_p}
               (H_Q(u^{-1}v s_0))_{u,v\in K}\le d^{2t}.              \tag{3}
$$
This applies to the original coset even when the number and lengths of its relators vary. Take one copy of the alphabet $Q\times\{1,\ldots,a\}$ per edge. Work in the vector space with basis these arrays. For each assignment $x$ of elements of $Q$ to the plus generators, let $X_x$ right multiply the group coordinate at $e$ by $x_{b(e)}$, with $b(e)$ its plus endpoint, and keep its second coordinate. Write $T=\sum_x X_x$ and let $P_s$ now permute the array positions. An array fixed by $P_sX_x$ has $h_{s(e)}=h_e x_{b(e)}$ in its first coordinates, and has constant tags on each cycle. Each valid cycle has $d$ choices of initial height and tag, while an invalid cycle has none. Thus over the integers the trace is $d^{c(s)}$ times the number of homomorphisms. In the chosen characteristic it is exactly $H_Q(s)$.

The permutation action of $w\in K$ acts on the $t$ moving factors and is the identity on the rest. Taking the partial trace of $P_{s_0}T$ over those fixed factors produces a single matrix $T'$ of order $d^t$. Hence $H_Q(u^{-1}v s_0)=\operatorname{tr}(P_{u^{-1}}P_v T')$ on the moving factors. Expansion in the two matrix indices proves (3).

There is also a block saving in (3). On each of the $b$ moving plus blocks, independently right multiply all its group heights by the same element of $Q$, leaving every tag in place. This action of $Q^b$ is free on moving configurations. Its averaging projection $E$ exists over $\mathbb F_p$, and has image of dimension $d^t/|Q|^b$ there. Position permutations from $K$ normalize this subgroup. The sum $T$ over all generator assignments satisfies $ET=TE=T$ by invariance of the uniform sum over each generator. In the full trace, insert $E$ on both sides of $P_{s_0}T$ using cyclicity and commutation with $P_w$. Restrict to its image on the moving slots, and take the partial trace over the fixed slots. This gives the smaller rank bound $(d^t/|Q|^b)^2$. Also, the number of tags can be the least positive $a$ satisfying $a|Q|\equiv\pm1\pmod p$. In the negative case the sign correction is $(-1)^{c(s)}=(-1)^m\operatorname{sgn}(s)$, which separates in $u,v$ and leaves the matrix rank unchanged.

These are simultaneous estimates in one field. Multiplying the two matrices entry by entry multiplies their rank bounds and retains the nonzero diagonal. In particular at least
$$
            \frac{|K|}{\binom{2t}{t}\, d^{2t}}                      \tag{4}
$$
different sewings satisfy (2) and $H_Q(s)\ne0$. For any fixed finite battery $Q_j$ of orders prime to the same $p$, one can even require $H_{Q_j}(s)=1$ in $\mathbb F_p$, by multiplying by $1-(H_{Q_j}-1)^{p-1}$ entrywise for each target. For fixed targets and characteristic this changes the denominator of (1) by at most $\exp(O(t+1))$. Equality here is of residues.

## When these two tests count actual spheres

Fix a finite list of nontrivial finitely presented groups of rational first Betti number zero, each with a nontrivial finite quotient. There is one pair $(p,Q)$, $p\nmid |Q|$, for which a free factor from this list forces $H_Q(s)=0$. For each listed group the regular-module construction gives a polynomial with constant term one, so the simultaneous roots can all be chosen nonzero with $p$ avoiding the orders of the fixed quotient groups. This gives the coprime target required in (3). [Finite-target construction](finite-group-counts-for-cross-sewing-with-fixed-prime-summands.md)

Suppose every nontrivial $G_s$ in the orbit either has $b_p(s)>c(s_0)-c(s)$ or contains at least one of those listed groups as a free factor. Then (4) counts actual sphere sewings, and division by $8m$ counts unmarked spheres at exactly $m$ tetrahedra. A sufficient geometric case has a balanced seed, spherical boundary on every crossing, and a listed prime summand on every nonsphere crossing with zero mod-$p$ homology. Positive first Betti number of any size is then handled by the determinant. In particular, for a balanced closed orbit with free fundamental groups one needs only (1), at $p=2$. Whenever $\log |K|/m\to\infty$, these losses preserve superexponential growth because $t\le m$. No such orbit satisfying the coverage hypothesis is established here.

Without the topological hypothesis there is an unconditional consequence for the original native cosets. Take the balanced seed from any one-vertex sphere and its full sewing coset. Here $g=N+1$, $k\le g$, $m\le5g$. At least $3^g2^k g!k!\exp(-O(m))$ different sewings have independent relator columns over the chosen field and contain none of the prescribed free factors. Positive-genus blue boundary remains possible in this statement. In a balanced seed every lost independent relator permits one new homology generator under (2). At $g=0$ the presentation complex is itself a closed surface, which gives examples where the surviving first Betti number grows linearly.

The [finite-field and nonabelian verifier](verify_native_sewing_transfers.py) checks the two cycle-word identities, the fixed-minor support and rank, the quotient by plus-block indicators and the normalized block action on heights. The [surface family](high-betti-survivors-on-the-bivalent-native-coset.md) gives a factorial set attaining (2) with positive Betti number even when every prescribed coprime residue agrees with the trivial group.

## Applying both tests directly to a signed cubic chart

The dimension saving applies before any bivalent spots are introduced. This lets the estimates count signed native face pairings at the original tetrahedron size. Fix a connected plane trivalent graph with $g$ plus and $g$ minus vertices, allowing any signs at the two ends of each graph edge. A registration $\psi$ is an order-reversing bijection from the $3g$ minus darts to the $3g$ plus darts in whole blocks of three. The unsigned circuit alternates a graph edge and a registered pair of darts. Orient each circuit arbitrarily. A passage from a minus to a plus dart records the generator at that plus vertex, and the reverse passage its inverse. Let $c(\psi)$ count these undirected circuits. This is the original signed presentation of the truncated manifold. [Cubic diagrams and original-size reconstruction](../sphere-surface-map-encoding.md)

Let $R_+$ and $R_-$ pull back a vector of the $3g$ graph-edge values to its plus and minus darts, respectively. For every $\psi=w\psi_0$ use
$$
               J_\psi=[R_+-P_w P_{\psi_0}R_-\mid D].
$$
Think of a graph edge as one node and a seam passage as an edge directed from its minus to its plus end. This graph is a union of circuits, allowing loops, and need not be coherently directed. Its signed incidence matrix transposed is $R_+-P_\psi R_-$. In the left kernel each oriented circuit supplies a signed circulation. Multiplication by $D$ on these circulations gives precisely the signed exponent sums. Thus the same left-nullity identity, quotient by block indicators and fixed-minor proof give (1)–(2) on any subgroup of cubic block permutations and rotations, with $\binom{2(t-b)}{t-b}$ as denominator.

For the group test put an array coordinate on each dart. Use a tensor whose coefficient is one if both ends of each fixed graph edge carry the same height and tag, zero otherwise. Pair it with the tensor counting the assignments $x$ for which across each seam the plus height is the minus height times the corresponding $x$, with equal tags. Reading in the reverse direction gives the inverse letter. On contracting the tensors, each valid undirected circuit gives $a|Q|$ choices. Summing the assignments makes the second tensor at $w\psi_0$ the one at $\psi_0$ with $w$ applied to its plus positions, because the generator names may be permuted with those blocks. A linear functional of the matrix for $P_w$ on the moving height arrays thus gives the desired Hom count after the same normalization. The space of all such matrices has dimension $d^{2t}$. Independent simultaneous right translations on the moving plus blocks fix the second tensor by renaming each assigned $x$. Restriction to their averaged subspace gives the sharper rank $(d^t/|Q|^b)^2$ here as well. This proves the combined bound (4) on the cubic pairings themselves.

There is a concrete topological conclusion on every stacked chart obtained from a one-vertex sphere. Fix the signs at its $g=N+1$ matched pairs so that its original registration is the seed. It has $c(\psi_0)=g$ and the orbit of the full plus centralizer has $3^g g!$ different face pairings of the same stacked ball. At least $3^g g!\exp(-O(g))$ of them satisfy (2) and avoid the chosen finite list of free factors. For each such pairing the signed attaching curves are homologically independent over $\mathbb F_p$, since their exponent columns already are. Their complement on the boundary of the red handlebody is connected. Otherwise a union of complementary components has a nontrivial signed boundary relation on the curves. Compressing gives a single connected surface of genus $g-c(\psi)=b_p(\psi)$. The handle chain complex has one zero-handle, $g$ one-handles and $c(\psi)$ independent two-handles, so the truncated manifold is a mod-$p$ homology handlebody of this genus. Thus the raw face table has one vertex, and the genus of its link is exactly its mod-$p$ first Betti number after truncation.

This is an unmarked count of actual $N$-tetrahedron tables even when that sole link has positive genus. To recover the fixed ball presentation of a table, choose a dual spanning tree among at most $2^{2N}$ subsets of the physical faces and identify the opened boundary with the specified oriented map in $O(g)$ ways by a root dart and orientation. The mating and port maps are then recovered. Hence there are $g!\exp(-O(g))$ distinct tables with the stated homology and free-factor properties. Those with genus-zero link are mod-$p$ homology spheres. Counting trivial fundamental groups among these remains an additional condition.
