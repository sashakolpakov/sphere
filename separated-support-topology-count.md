# Exact genus counts for the separated-support covers

On 2k sheets fix a(i)=i+1 modulo 2k. For σ∈S_k let t(2i)=2σ(i), fixing odd sheets. This gives k! actual subgroups of the fixed tangle exterior F(a,t), with meridians t and R=at⁻¹ata⁻¹t. The root and full a-cycle uniquely name the sheets. The [complete return calculation](separated-support-hall-ball-covers.md) identifies every source as a handlebody of genus
\[
 r=k+1-c(\sigma)-c(s_k\sigma)=2g,\qquad s_k=(0\ 1\ \cdots\ k-1).
\]
Its mirror double is #^{2g}(S²×S¹), with g=0 meaning S³. This includes arbitrary σ without an Euler-test assumption.

Indeed disjoint supports give R=a²ta⁻¹, conjugate to at. There are k+c(σ) t-cycles; suppressing odd steps in at gives s_kσ. The free source group has rank r and χ=1−r, so H₂=0. Prime decomposition and the handlebody theorem for irreducible three-manifolds with free group identify the source as claimed. [Hempel's Theorem 5.2 quoted by Culler–Shalen](https://marc-culler.info/static/home/papers/HakenVolumesI.pdf#page=15)

The factorization σ·(σ⁻¹s_k⁻¹)=s_k⁻¹ defines a connected bipartite one-face map with k edges and c(σ)+c(s_kσ) vertices. Its surface genus is g. Thus this surface statistic gives the entire three-dimensional source type.

## Jackson's formula applied to the source type

Put F_k(x,y)=Σ_{σ∈S_k}x^{c(σ)}y^{c(s_kσ)}. Then
\[
 F_k(x,y)=k!\!\sum_{\substack{p,q\ge1\\p+q\le k+1}}
 \frac{(k-1)!}{(p-1)!(q-1)!(k+1-p-q)!}
 \binom{x}{p}\binom{y}{q},\qquad
 B_{k,g}=[z^{k+1-2g}]F_k(z,z).
\]
Here B_{k,g} is the exact actual-subgroup count with genus-2g handlebody source, or source #^{2g}(S²×S¹) after doubling. The formula is Jackson's existing surface enumeration. [Schaeffer–Vassilieva, Theorem 1.1](https://www.lix.polytechnique.fr/~schaeffe/Biblio/ScVa06.pdf#page=2) · [Chapuy, equivalent Corollary 11](https://arxiv.org/pdf/1006.5053#page=19)

Its normalization follows also from
\[
 \sum_{u,v\ge1}F_k(u,v)X^{u-1}Y^{v-1}
 =\frac{k!(1-XY)^{k-1}}{(1-X)^{k+1}(1-Y)^{k+1}}.
\]
Insert the finite sum and Σ_{u≥1}binom(u,p)X^{u−1}=X^{p−1}/(1−X)^{p+1}; the multinomial theorem gives the displayed function. These integer evaluations determine the polynomial. In particular Σ_g B_{k,g}=k! and B_{k,0}=Catalan(k). No extra labelling factorial appears.

For odd k, maximal genus (k−1)/2 means both permutations have one cycle, giving
\[
 B_{k,(k-1)/2}=\frac{2(k-1)!}{k+1}.
\]
Thus degree 4g+2 gives exactly (2g)!/(g+1) members with the same genus-2g handlebody source, or #^{2g}(S²×S¹) after doubling. The source type varies with g. [Cangelmi, Theorem 3](https://kam.mff.cuni.cz/~ksemweb/clanky/Cangelmi-permutations_factorizations.pdf#page=3)

## Original-size counts and the sphere restriction

Fix a triangulation carrying the doubled branch link, with t₀ tetrahedra after fixed subdivision. Degree 2k gives N=2kt₀ tetrahedra. The fold of the doubled exterior onto F(a,t) and the flag construction inject the actual subgroups into index 12N in the original mother group, with edge-return quotient F_{2g}. Forgetting root and map loses at most 24N per unoriented triangulation, giving at least B_{k,g}/(24N) unlabelled triangulations of #^{2g}(S²×S¹) at that N. [Transfer and reconstruction](fixed-branched-cover-transfer.md) · [Subgroup normalization](normal-generation-lower-bound-programme.md)

The exact sphere fraction in the k! family is Catalan(k)/k!, with logarithm −k log k+O(k). The factorial multiplicity occurs at growing source genus; its sphere subfamily is exponential. This evaluates full normal generation in an explicit family, not a superexponential sphere lower bound. The next L1 construction must introduce interactions beyond separated support.
