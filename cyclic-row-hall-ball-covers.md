# Hall ball covers with cyclic dependencies on arbitrarily many sheets

For the fixed two-string tangle with free exterior basis a,t and meridians t and R=at⁻¹ata⁻¹t, normalize a(j)=j+1 on the rooted sheets. There is an explicit family of m! actions of degree 4m containing exactly Cat(m)=binom(2m,m)/(m+1) ball covers. The source group on the successful tables is killed by cancellation in the full group. For a noncrossing permutation without fixed points, its cycle lengths h give strongly connected components of size 2h in the active-run dependency graph, and the minimum feedback vertex set has size exactly m. A single cycle gives arbitrarily large examples that cannot be obtained as a nontrivial fixed-sheet splice. Padding by one sheet gives exponentially many examples with a linear-size strongly connected component and natural symmetric or alternating image already on the two named meridians. The count in this family is exponential.

## Row substitution and Euler criterion

Use rows sᵢ,bᵢ,eᵢ,fᵢ in that order around the a-circle, for i modulo m. One may insert extra fixed sheets after the last fᵢ. For three permutations α,β,τ of the rows put

    t(sᵢ) = e_{αi},   t(bᵢ) = b_{βi},   t(eᵢ) = s_{τi},   t(fᵢ) = fᵢ.

Write gᵢ=a⁻¹sᵢ, K=t a⁻¹, and B=KtK⁻¹. All gᵢ are fixed by t. Directly K(sᵢ)=gᵢ, K(bᵢ)=e_{αi}, K(eᵢ)=b_{βi}, so

    B(gᵢ) = b_{βαi},   B(bᵢ) = g_{τβ⁻¹i},   B(eᵢ) = e_{αβα⁻¹i}.

Every other sheet is fixed by B. The Euler test is that B⁻¹ is a noncrossing permutation in the native circle order, with the positive circle order on each block. This follows from K(Rt⁻¹)K⁻¹=a and the genus-zero criterion for a full-cycle factorization. Once it passes, the group of the completed source has generators xⱼ and relations x_{aj}=xⱼ x_{tj}⁻¹ for all sheets. A fixed sheet kills the generator at its successor. [Euler criterion and active-run presentation](hall-active-runs.md)

Consequently x_{sᵢ}=1. Put zᵢ=x_{eᵢ}. The equation based at sᵢ gives x_{bᵢ}=z_{αi}⁻¹, and that at bᵢ gives zᵢ=z_{αi}⁻¹ z_{αβi}. The equation based at eᵢ merely sets x_{fᵢ}=zᵢ. Equations at consecutive extra fixed sheets kill the next extra generator or row start. These eliminations remain valid when some bᵢ is fixed. In particular the exact residual group of every row table passing Euler is

    π₁(Y) = ⟨ zᵢ | z_{αi} zᵢ = z_{αβi} for every i ⟩.

Now take β=τ=α⁻¹. Then B interchanges gᵢ with bᵢ and permutes the eᵢ by α⁻¹. The arc from gᵢ forward to bᵢ contains only the fixed sheet sᵢ of B. The private pairs are disjoint and leave all eᵢ on their common outer face. Thus the Euler condition is precisely noncrossing of α on the row indices. Every surviving relation says z_{αi}zᵢ=zᵢ, killing each generator by right cancellation. The connected completed source has Euler characteristic one, so trivial fundamental group makes it a ball by duality, capping and Poincaré. Distinct row permutations give distinct rooted actions since the marked full cycle fixes all sheet names. This proves the exact Catalan count, also valid with any prescribed number of extra fixed sheets. Forgetting the root in a general degree-d family costs at most d.

## The cyclic dependencies and indecomposable examples

Assume α has no fixed points. The active runs are exactly (sᵢ,bᵢ,eᵢ), each of length three. Their surviving generators are bᵢ,eᵢ. The dependency arrows go from bᵢ to e_{αi}, and from eᵢ to both bᵢ and b_{α⁻¹i}. Thus each bᵢ,e_{αi} is a directed two-cycle. They are vertex-disjoint and removing all bᵢ destroys every cycle. The extra arrows join those pairs cyclically in precisely the order given by each α-cycle. This proves the feedback and component assertions. No generator is killed by an initial step that requires all its dependency targets to be trivial.

Take no extra sheets and let α be the forward full cycle on m≥2 rows. After deleting the incoming a-edge at every t-fixed sheet, the remaining undirected graph on the sheets, with its a- and t-edges, is connected. Indeed the surviving a-segments consist of f_{i−1},sᵢ,bᵢ,eᵢ, and t(sᵢ)=e_{αi} joins them transitively. A nontrivial two-input fixed-sheet splice disconnects into its two original sheet sets when its two switched edges are deleted. The same necessary disconnection holds when a simultaneous fixed-sheet rewiring joins more than one original component. Deleting even all the eligible edges leaves this example connected, so it admits neither decomposition. Its dependency graph is one strongly connected component of size 2m, with m disjoint directed two-cycles. [Fixed-sheet splice operation](hall-fixed-sheet-splicing.md) · [Arbitrary isolated fixed-sheet rewiring](hall-arbitrary-fixed-sheet-rewiring.md)

## Natural images of the named meridians

For r≥1 choose a forward three-block on the first three rows, a forward block of length L=6r+1 on the next rows, and any noncrossing partition of the remaining 5r rows into five-blocks. Optionally insert a separate two-block before the five-block part. Let α be the corresponding positive block permutation and add one fixed sheet after the last row, giving d=4m+1. These cases have opposite signs for t as α has respectively r+2 or r+3 cycles. The formula follows either from the table or from sign(t)=(−1)^m sign(α)=(−1)^{c(α)}. Both cases give at least 2^{floor(r/2)} distinct choices: pair successive groups of ten rows, and on each group independently take consecutive five-blocks or their cyclic shift by one. For an odd r use the last five rows as a single block.

Let h=lcm(2,5,L). Since 3 does not divide h, t^h is a single three-cycle on the three marked b sheets. The word c=Rt⁻¹ is conjugate by K to a. Under this conjugation the support of t^h becomes the three marked e sheets, with positions 2,6,10 in the a-circle (numbering s₀=0). Conjugating the three-cycle by powers of a gives all triples of successive letters in the cyclic order with step four. As gcd(4,d)=1, those three-cycles generate A_d (the consecutive three-cycles generate the alternating group). Hence the two boundary meridians t,R generate A_d when t is even and S_d otherwise, as c is a full cycle of odd degree. In particular the exterior image has the same natural action. The unbased actions are distinct for each of the prescribed layouts: an isomorphism must commute with a and hence be a translation, and it must preserve the fixed three-element support of t^h. Its cyclic gaps are 4,4,d−8, with a unique long gap, so the translation is the identity.

Each example has an SCC of size 2L and feedback number m, both linear in d. Here ind(t)=2m−c(α), so the Euler test gives c(R)=1+2m−c(α). At least d−2c(R)=2c(α)−1 sheets are moved by R², and at least m−2 are moved by t². For tᵃ=ata⁻¹, the products t tᵃ and tᵃ t disagree at every bᵢ. Indeed tᵃ(bᵢ)=a(e_{αi})=f_{αi} and tᵃt(bᵢ)=fᵢ, distinct for every row in these derangements. Thus the commutator has support at least m and index at least m/2. The construction preserves these density bounds while relying on exact cancellation throughout the large cyclic component.

The usual marked doubling of these balls gives closed covers by S³. The fixed tangle and the fixed triangulation transfer cost only a constant multiplicative factor in the tetrahedron count and at most a polynomial loss after forgetting markings. This gives an exponential family, and supplies cyclic components of unbounded size without assuming any growth rate for sphere triangulations. [Marked doubling and subgroup normalization](nontrivial-free-tangle-ball-covers.md)

## The full topology on all m! unpadded tables

For β=τ=α⁻¹ and no padding, the completed source is a handlebody for **every** α, including those that fail the Euler test for a ball. Write s(i)=i+1 on the row labels and c for permutation cycle count. Its genus is

    η = m+1−c(α)−c(sα⁻¹).

Contract each disk over a t-cycle, leaving one directed edge Aⱼ per native a-step with endpoints in the respective t-orbits. Attaching the remaining R-return disks computes the group of the completed source. Name the four edges in row i, in order, pᵢ,qᵢ,rᵢ,hᵢ. In chronological path order the lift of R from a sheet x contributes A_z⁻¹ A_{tz} A_{t⁻¹atz}, with z=a⁻¹tx. Substitution gives the following paths between the t-orbit vertices. The end sheet indicates how to concatenate paths into actual R-returns.

| x | Rx | path |
|---|---|---|
| eᵢ | fᵢ | rᵢ |
| fᵢ | eᵢ | rᵢ⁻¹ p_{α⁻¹i} qᵢ |
| sᵢ | b_{α⁻¹i} | q_{αi}⁻¹ qᵢ p_{α⁻¹i} |
| bᵢ | s_{i+1} | p_{α⁻¹i}⁻¹ rᵢ hᵢ |

The two-visit circuits based at eᵢ give p_{α⁻¹i}qᵢ=1. Each replaces qᵢ by p_{α⁻¹i}⁻¹ in all remaining paths, preserving endpoints. The third line becomes pᵢ. At this point hᵢ occurs once, in the fourth line alone, across all residual circuits. Each residual circuit has a fourth-line occurrence and therefore has a private h-edge. Eliminate the circuit together with one such edge. The rest of its attaching path joins the endpoints of the removed edge, so the remaining graph stays connected. These path substitutions preserve homotopy type of the presentation complex: homotope the remaining disk attachments across the eliminating disk, then collapse the private edge and its disk. In particular the completed source has free fundamental group.

The initial graph has 4m edges and 2m+c(α) vertices. The e,f returns remove m edges, and the remaining returns correspond to the cycles of sα⁻¹ on the s sheets. The rank of the resulting connected graph is η. Also c(R)=m+c(sα⁻¹), so χ(Y)=1−η geometrically and hence H₂(Y;ℚ)=0. Prime decomposition and the irreducible free-group handlebody theorem now identify the source, by the same argument as in the [separated-support handlebody proof](separated-support-hall-ball-covers.md). Its mirror double is the connected sum of η copies of S²×S¹.

Substitution σ=α⁻¹ gives precisely the two permutation statistics in [Jackson's source-genus count](separated-support-topology-count.md). At degree 4m the number with genus 2g is therefore B_{m,g} in that formula. This evaluates all m! original subgroups in the interacting family. At m=2g+1 the count with genus 2g is (2g)!/(g+1). Only genus zero gives spheres after doubling.
