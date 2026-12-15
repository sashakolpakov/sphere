# Factorially many contact graphs have edge-disjoint four-step routes on a linear-size sphere

Let \(d=2^h\), \(B=2^d\) and \(n=B/(2d)\). A single triangulated three-sphere of size \(O(B)\) carries a subdivided cube on \(n\) distinguished vertices. There are \(\exp(\Omega(B\log d))\) **unlabelled simple graphs** on these vertices whose edges have simultaneous routes of at most four cube edges and whose routes are pairwise disjoint on cube edges. The graphs can be taken to be subgraphs of the [exclusive contacts of the extended Hamming code](hamming-reporters-retain-their-orders-in-an-unlabelled-contact-graph.md). At a cube vertex different routes may pass through each other or end at a reporter through which another route passes. The latter incidences are the remaining geometric problem.

## A systematic coordinate cube

Index the \(d\) coordinates by \(\mathbb F_2^h\). In the parity and syndrome check matrix with columns \((1,i)\), discard the \(h+1\) positions indexed by zero and the unit vectors of \(\mathbb F_2^h\). Those columns are independent. Projection identifies the code \(C\) bijectively and linearly with \(\mathbb F_2^D\), where \(D=d-h-1\) and \(2^D=n\). A nonzero codeword supported on four coordinates projects to a vector of weight between one and four.

Take the boundary of a neighborly cubical four-polytope with graph \(Q_D\), for \(D\ge4\). Its cube count is \((D-2)2^{D-2}\) by the Euler relation, so barycentric subdivision gives \(O(nD)=O(B)\) tetrahedra. Give the systematic coordinates a fixed total order. For a contact between two reporters, orient it by a fixed convention, then toggle the differing systematic bits in increasing order. Its endpoints differ in precisely four full coordinates. This gives a simple route of at most four cube edges. [Joswig and Ziegler, *Neighborly cubical polytopes*](https://arxiv.org/abs/math/9812033)

## A uniform second moment for every cube edge

Choose independent alternating wheels as in the contact construction, with only opposite corners selected by exactly two reporters making contacts. Write \(Q_e\) for the number of routed simple contacts using cube edge \(e\). Uniformly in \(e\) and \(d\),
\[
                            \mathbb E Q_e^2=O(1).
\]
Here are the dependencies behind that bound. An elementary witness consists of two distinct reporters and their prescribed cross-bank turns at a common opposite corner. For an upper bound ignore the test on any other reporter at that corner, count both possible starting ends and count separate witnesses for one contact. The indicator for each elementary witness now uses just two independent wheels and has expectation \((2/m)^2\), where \(m=d/2\).

Fix the systematic bit \(a\) of \(e\). The four-coordinate support \(P\) of an elementary witness using \(e\) must contain \(a\), and its coordinates sum to zero in \(\mathbb F_2^h\). Two further indices determine the last, giving \(O(d^2)\) possibilities. For fixed \(P\) and traversal direction of \(e\), reverse the toggles of its earlier systematic coordinates from the entering vertex of \(e\); this determines the entire starting reporter. There are at most six choices of the first turn from \(P\), and the second turn is its complement. Thus only \(O(d^2)\) elementary indicators can contribute to \(Q_e\).

At one wheel, two different prescribed turns have joint probability \(O(d^{-2})\). If they share a direction its two neighbours are uniform without replacement. For disjoint turns, condition on the first. The remaining \((m-1)^2\) choices disjoint from its endpoints are equivalent under bank permutations and at most \(2m\) of them occur in the wheel. A specified single turn has probability \(2/m\).

Consider pairs of elementary indicators. Those with four distinct reporters, or with three distinct reporters and *different* turns at the shared reporter, each have joint probability \(O(d^{-4})\). There are at most \(O(d^4)\) pairs in total. For three reporters with the *same* turn \(\{i,j\}\) at the shared one, the other turn of the second witness must have the form \(\{k,k+i+j\}\). This leaves only \(O(d)\) choices of the other reporter per first witness, up to a bounded number of order conventions. These \(O(d^3)\) pairs have joint probability \(O(d^{-3})\). Finally, two identical reporter addresses determine \(P\) and leave only constantly many oriented witnesses. All such pairs, diagonals included, contribute \(O(d^2)O(d^{-2})\). This proves the estimate.

## Extracting edge-disjoint routes without losing the logarithmic scale

Delete every contact whose route meets an edge with \(Q_e>K\). The mean number deleted is at most
\[
       \sum_e\mathbb E[Q_e\mathbf 1_{Q_e>K}]
       \le K^{-1}\sum_e\mathbb E Q_e^2=O(B/K).
\]
Given the surviving **named** graph, each deleted edge can be described by listing its four coordinate indices at a specified reporter. In a fixed reporter order give the count of outgoing deletions and the corresponding lists. Outgoing degrees are at most \(d\); the counts cost \(O(n\log(d+1))\), and the expected cost of the lists is \(O((B/K)\log d)\) bits. Naming the reporters costs at most \(\log(n!)=O(B)\). Since the input graph has entropy \(\Omega(B\log d)\), choosing a sufficiently large absolute \(K\) leaves this same order of entropy in the surviving graph.

A surviving route conflicts on an edge with at most \(4(K-1)\) others. Colour the route conflict graph greedily with \(4K\) colours in a fixed order. The union of the named colour classes reconstructs the surviving graph. By entropy subadditivity at least one class has entropy \(\Omega(B\log d)\), even after forgetting its reporter names at cost \(O(B)\). Each member of this class is a graph with pairwise edge-disjoint routes. Passing to a fixed colour depending on \(d\) is allowed. This proves the stated cardinality claim.

## What needs to be triangulated

Truncate small disjoint balls at the systematic cube vertices and use a thin tube for each cube edge. The ambient cubical sphere and these boundaries have \(O(B)\) total mesh after a fixed refinement. On each used tube carry a single strand along its length. Inside each vertex ball the passing routes specify a partial matching of its used feet. The remaining used feet there are endpoints and must join a single reporter vertex, disjoint from the passing arcs. Every cube edge has at most one strand, so there is no permutation to implement inside an edge tube.

If such relative ball charts exist with total mesh \(o(B\log d)\) on \(\exp(\Omega(B\log d))\) different unlabelled graphs, replacing the old vertex balls gives three-spheres with those graphs as minors. Only a fixed palette on the result is required to read the graphs. The number of readings is at most exponential in the tetrahedron count, yielding superexponential sphere growth under the stated chart estimate. Edge-disjoint routes alone are graph immersions and do not establish that estimate. The distinction matters here because the fixed cube sphere itself has only \(\exp(O(B))\) graph minors.

[Finite checks of the contact witnesses and the edge-disjoint extraction](verify_hamming_contact_routes.py)
