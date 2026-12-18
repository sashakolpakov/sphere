# Normal generation on the marked orbits of an integer interval exchange

In the [interval-exchange wheel for the flag mother](two-interval-orders-in-the-eight-word-wheel.md), let K translate the k source intervals to the target intervals in their given matching order π. Let e be the forward numerical cycle on the target interval names, and let μ be the first return of K to their starts. There may be any number of K-orbits. On the marked starts choose a permutation g, fixing the other root sites, in the definition A=s_Ag, C=fA, B=A⁻¹s. On start indices we write g for the same permutation. Write u≤v when |u|+|u⁻¹v|=|v| in transposition length.

The prefix condition on A,C is exactly g≤e⁻¹. Among these choices the eight based return families normally generate the stabilizer precisely when both conditions hold:

1. μ≤g.
2. The k words r_j, reading the source names from target start j up to but excluding target start μj, normally generate the free group on the k source names.

In particular it suffices to choose g=μ whenever μ≤e⁻¹. This replaces a prescribed full return cycle by every noncrossing permutation of the starts, including disconnected returns. Define M for a given exchange to be the number of sites on K-orbits containing a target start. The resulting sphere for a passing input can be built using exactly 16M tetrahedra and recovers the two interval orders. The other orbit lengths incur no cost.

## Proof from the native permutation rows

The root restriction of A² is g. The root restriction of C² fixes all nonstarts and acts by eg on starts: moving backwards within the associated private packet and then taking the root successor sends its start to the next start and fixes every interior site. Both A and C exchange the two banks. Thus the prefix Euler sum is

    c(A)+c(C)+c(f) = 2(N−k) + c(g)+c(eg) + (k+1).

The pair is transitive since f has a full root cycle and A reaches every private packet. The sum is 2N+2 exactly when g≤e⁻¹. The comparison words W(s),W(fs) still leave one free generator per source interval. The corresponding root letter is its source name, and the corresponding private letter is its inverse as in the interval-exchange proof.

Every K-orbit missing all target starts also misses all source starts, since K sends each source start to the corresponding target start. Translate the entire orbit backwards on the numerical circle by the minimum, over its sites, of the distance to the start of its own source interval. On each visit this translation stays inside the same source interval, so K commutes with it at every step. The translated orbit meets a source start, then a target start, and has exactly the same cyclic sequence of source labels. Its full word and inverse therefore already occur as the private relation of the marked orbit, up to cyclic conjugacy and inversion.

On marked orbits treat the k arcs as letters Y_j for a moment. The private cycles give W(μ), up to inversion. On the root, a K-step landing on a start is followed by g⁻¹, so the root rows give W(g⁻¹μ). In both systems the substitution Y_j=r_j gives the actual relations. Let o count the joint orbits of μ and g. On every such orbit the sum of the exponent vectors in one family equals the sum in the other. Thus the rank of the actual relations after substitution is at most c(μ)+c(g⁻¹μ)−o. The cycle incidence graph of the two permutations has k edges, c(μ)+c(g⁻¹μ) vertices and o components. Its vertex count minus o is at most k, with equality exactly for a forest. Full rank on k source letters forces this equality. The permutation Euler formula for the two rotations μ and (g⁻¹μ)⁻¹ gives

    k−c(μ)−c(g⁻¹μ)+o = 2g_map+c(g)−o.

Here g_map is the sum of the rotation genera. Equality to zero forces o=c(g) and c(μ)+c(g⁻¹μ)=k+c(g), which is μ≤g. Conversely this absolute-order equality means μ restricts on each g-cycle to a prefix of that cycle, so o=c(g) and the cycle incidence graph is a forest. Elimination at its leaves normally kills every formal letter Y_j. Under the substitution the normal closure in the source free group is therefore exactly the normal closure of all r_j. This proves necessity and sufficiency for the whole stabilizer.

## Compressing and decoding

Keep the union of the K-orbits meeting the starts, retaining the original numerical circular order. Every source and target interval retains its first site. The retained portions of each matched pair have equal size and corresponding linear order, by invariance under K. Thus the restricted K is the integer interval exchange of the same order π with these shorter widths. It has identical first-return arcs and words. This proves the stated tetrahedron count by applying the wheel construction on 2M sites.

Given the wheel, read f=CA⁻¹ and s=AB. For k≥2 the root bank is the unique f-cycle of length M. At a root site x the private f-cycle of s(x) supplies the source interval name. The private f-cycle of A⁻¹(x) supplies the target interval name, since A equals the unmodified matching s_A on the private bank. The maximal runs recover both circular orders on the same names. Choosing source origin zero gives at most k normalized orders. Including the 48 possible colour and shore readings, if H orders admit passing witnesses with M≤M₀, some m≤M₀ has

    S_{16m} ≥ H/(48k M₀).

This denominator is independent of the uncompressed widths. The [regression](verify_interval_exchange_marked_orbits.py) compares the native eight-word quotient, the substituted arc systems, and the smaller exchange after deleting entire unmarked orbits.

## A second free presentation with relator lengths equal to the packet widths

On the compressed exchange use numerical sites modulo M. The exact arc presentation for μ≤g is equivalent to the following one. Remove the K-arrow out of the last site of every source interval. This leaves k directed paths, allowing single sites. Write d[x] for the free letter of the path containing x. For each target interval starting at b of width h impose the single word

    d[b+h−1] d[b+h−2] ⋯ d[b] = 1.

Thus the maximum relator length in this presentation is the maximum retained packet width, even if an individual first return has much greater length. To prove that every component after cutting is a path, suppose a K-orbit avoids all source ends. Translating it forward by one gives another K-orbit containing no source start, hence no target start. Compression excluded any such orbit. Cutting k arrows on cycles meeting the cuts therefore leaves exactly k paths.

Introduce potentials p_x with p_b=1 at target starts and p_{Kx}=p_x t_i at each site x in source interval i. Following the marked arcs determines the potentials from the t_i, and consistency at their ends gives exactly the arc words. Conversely we may eliminate each t_i. Equality of the expressions p_x⁻¹p_{Kx} along consecutive sites x,x+1 in the same source interval becomes

    p_{Kx+1} p_{Kx}⁻¹ = p_{x+1} p_x⁻¹

since K(x+1)=Kx+1 there. Set d_x=p_{x+1}p_x⁻¹. Within each numerical target interval the potentials are recovered from its initial potential 1 by successive left multiplication. Its final step gives exactly the reverse-order word above, because the next interval also starts at potential 1. The only other relations are d_{Kx}=d_x on the uncut arrows. Identifying the letters along those paths proves the presentation, including its word order.

For example, eliminate all width-one and width-two words at once. Make a graph on the k path letters, pin the vertices in singleton words, and give each two-letter word d_u d_v an edge imposing d_v=d_u⁻¹. A pinned component dies. An unpinned bipartite component is infinite cyclic, and an unpinned component with an odd circuit has order two. Components use disjoint letters. Every longer target word reads directly in their free product, with signs obtained from path parity. If just one unpinned component remains, the order of the entire quotient is given by the greatest common divisor of the exponent sums of these remaining words, including 2 for an odd component and with gcd zero denoting the infinite cyclic group. This supplies a normal-generation check for families with long return times and only a few longer intervals.
