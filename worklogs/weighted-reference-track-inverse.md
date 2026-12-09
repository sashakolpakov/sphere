# Pairing reference ports on a weighted ordered track

A private path per cap pair is sufficient for the reference inverse but is not necessary. Several paths may share a carrier if their local routing is ordered and their multiplicities have a short description. This statement is purely combinatorial. It does not assert that the current sphere charts supply this carrier.

Take a finite directed carrier graph with an order on the parallel strands in each edge band. Give each edge e a nonnegative integer width m_e. Allowed vertices are ordered splits and merges: a band of width x+y separates into bands of widths x and y, the first x strands taking the first branch and the rest the second. Merges are the reverse operation. A fixed crossing template may pass two entire bands through each other without reordering either band. Local templates and edge directions come from a fixed finite list. Terminal ports have width one.

Expand each edge into its m_e formal lanes and apply the local bijections. Every interior lane end has exactly one continuation. Following lanes from terminals recovers a unique terminal pairing; internal closed components can be ignored. Many paired paths may use the same carrier edge. An unspecified permutation of lanes at a switch is excluded: it could carry factorial information.

Let M be the carrier size and W=sum_e log_2(1+m_e). The local types and widths have a self-delimiting description of O(M+W) bits. For example binary integers prefixed by their bit lengths in unary achieve this bound, with a fixed delimiter per edge. Once this data is supplied, the terminal pairing is deterministic. A fixed uncoloured N-tetrahedron sphere containing a carrier on O(N) marked flags consequently has at most exp(O(N+W)) candidate pairings from these certificates. A fixed palette suffices for the carrier and local types; their geometric support and terminal incidences must actually be present.

This extends the private-switch strategy in its pairing step only. After recovering cap pairs, the established finite-port smoothings recover the original reference graph. Arbitrary intersecting curves cannot simply be declared an ordered track.

## A logarithmic width budget for balanced carriers

For a rooted full binary merge tree with n unit leaves, let each edge width be its number of descendant leaves. Every internal vertex has two children of positive width. Suppose each child's width is at least eta times the parent's for a fixed eta>0. Then sum_e log(1+m_e)=O_eta(n). This estimate applies after suppressing unary vertices; extra geometric subdivisions of a weighted edge must be charged separately if each copy requires a fresh width code.

For threshold t, prune at the first descendant with weight less than t. Each terminal pruned piece below a weight-at-least-t node has weight at least eta t. They are disjoint, so there are O(n/(eta t)) such pieces. The binary tree above them has at most twice as many nodes. Hence #{e:m_e>=t}=O(n/(eta t)). Summing at dyadic thresholds gives

    sum_e log(1+m_e) <= O(sum_{j>=0} #{e:m_e>=2^j}) = O_eta(n).

An arbitrary merge order need not satisfy this estimate: a caterpillar with unit leaves has widths 1,2,...,n along its spine and budget Theta(n log n). The established original-base forest tail gives another linear logarithmic budget after fixing a suitable forest, without balanced splitting. Neither estimate automatically bounds the widths of a new geometric carrier.

## Only independent circulation widths need to be transmitted

The preceding edge-by-edge width budget is sufficient, not necessary. In particular even the caterpillar's widths are determined by its unit leaves and require no additional code once that tree is known.

More generally retain the directed ordered carrier, its local types, and its marked unit sources and sinks. At every split or merge, widths obey integer flow conservation. Treat a whole-band crossing as two separate through-passages for this incidence calculation; it is not a mixing junction. Let beta be the cycle rank E-V+c of the resulting carrier. Choose a deterministic spanning forest from its already decoded finite incidence table. Transmit the width of each of the beta remaining edges. Subtract their contributions from the prescribed vertex divergences. The widths on the forest edges are now uniquely determined: successively remove leaves and solve their conservation equations. This gives an integer solution, and invalid signs or local splits can be discarded.

Consequently the same pairing decoder uses

    O(M + sum_{e outside the forest} log(1+m_e))

bits. It is legitimate to minimize this cost over spanning forests if the chosen forest is also specified with O(M) bits. With all widths at most L this becomes O(M+beta log(1+L)). A forest carrier needs no width annotation at all. No balance hypothesis on its merge order is required.

For the current temporal parameters, a geometric carrier with M=O(n), beta=O(B), and L bounded by a fixed power of n would have linear total code, since n=Bh and log n=O(h). This is a conditional target, not a claimed property of the present sphere chart. Nor is L automatically bounded by the number of terminal strands: a path can use different lanes of the same carrier edge several times. A width or winding bound must be proved if the polynomial-width form is used.

## Unoriented tracks and a total circulation budget

The same forest reconstruction works for an embedded ribbon track without a globally consistent orientation. At each switch its two ordered banks give an equation with coefficients +1 on one bank and -1 on the other. Every internal edge has two signed incidences; a loop contributes twice at its vertex. Unit terminal legs give known constant terms. After specifying the cotree weights, a leaf of the remaining forest has exactly one unknown with coefficient +1 or -1. Eliminate these leaves as before. The last equation in each component is a consistency test. Thus the possible signed incidence constraints do not require extra free parameters. The actual switch banks and ribbon orders must still be recovered or priced.

If the beta cotree weights have total at most U, there are at most binom(U+beta,beta) possible nonnegative integer assignments. The pairing ambiguity is consequently

    exp(O(M)) binom(U+beta,beta).

In particular U=O(n), M=O(n), beta=O(n) is affordable, even without a sublinear bound on the number of independent cycles. Alternatively only O(B) cotree weights may be large, with polynomial magnitude, and the remaining cotree weights can have total O(n). The large and small sets can be marked with O(M) bits. A geometric track and a bound on this independent traffic still have to be established; neither follows from low ambient genus.

## What a sphere application must establish

The clock agent independently audited the signed extension and total-load bound. Loop contributions are subtracted with both native incidence signs before eliminating forest leaves; every remaining leaf coefficient is a unit. The nonnegative cotree assignments of total at most U have the stated stars-and-bars bound. This does not supply a geometric clock track.

One needs an actual carrier with O(N) switches, both cap banks as terminals, fixed local strand orders through every relative replacement, and W=o(n log h), or widths determined from other already decoded data. An arbitrary lane permutation cannot be charged as a fixed crossing. Nor may widths be declared readable from the graph unless its incidence constraints determine them.

Together with exp(c n log h) clock entropy and N=o(n log h), these hypotheses would retain a superexponential lower bound. Establishing the geometric conditions remains necessary. This note supplies an independently proved alternative inverse without using a literature interval-pairing algorithm.
