# Cographic balanced cores and the fibre of parking choices

This isolates what Hall matchings and spanning-tree multiplicities can supply in the [balanced short-core model](balanced-short-cores-of-two-planar-bank-spheres.md). It does not prove a superexponential sphere count.

## Exact classification of the balanced selections

Let S3=H union H' be a genus-g Heegaard splitting. Let D_e, e in E, be m pairwise disjoint meridian disks of H' whose complement consists of v balls. Include separating disks, parallel disks and repeated incidence patterns. Let Gamma be their dual multigraph: one vertex per ball and one edge per disk. Then Gamma is connected and g=m-v+1.

Read the m disk boundaries as words in a cut-system basis of H. Their exponent vectors represent the **cographic matroid** of Gamma. Consequently, for a g-element subset B of the disks, the following conditions are equivalent:

1. Its exponent vectors are independent over Q.
2. The graph Gamma with the edges B deleted is a spanning tree.
3. The chosen disks are a complete disk system of H'.
4. The chosen boundary words normally generate pi1(H).
5. Attaching only their actual 2-handles to H gives a ball.

Here is the integral identification behind the first assertion. Retraction of H' to Gamma identifies H2(H',boundary H') with H1(Gamma;Z) dual, or equivalently

```
Z^E / image(coboundary: Z^V -> Z^E).
```

The relative class of D_e is the image of the e-coordinate vector. The boundary map into H1(boundary H') is injective. For a sphere Heegaard splitting, Mayer--Vietoris identifies its image isomorphically with H1(H;Z). Thus the exponent vectors are exactly the edge-coordinate classes in this quotient, up to an integral change of basis and individual signs. A set of g such classes is a basis precisely when its complementary v-1 edges form a spanning tree; the corresponding determinant is then plus or minus one.

Cutting along B leaves a regular neighbourhood of Gamma minus B. This proves (2) iff (3). A complete opposite disk system recovers a punctured S3 after attachment to H, giving (5) and (4). Conversely (4) forces full exponent rank, so all five conditions agree. This proves the selection criterion without treating an arbitrary algebraic normally generating family as a geometric meridian system.

There are therefore exactly tau(Gamma) balanced selections. In particular

```
tau(Gamma) <= binom(m,g) <= 2^m.
```

In the two-planar-bank setting g=k-1 and m<=2k, so all these selections contribute at most 4^(g+1). Even the exact determinant-one condition does not hide a factorial number of balanced cores at one fixed material diagram.

## Hall pivots and parking choices

For a fixed literal occurrence system of total length L, the number of perfect pivot matchings is at most the product of its nonzero row lengths, hence at most 3^(L/3). If occurrences of one generator repeat, count their physical occurrences separately; the same bound applies. Hall's theorem can guarantee that a matching exists, but cannot add more choices than this incidence budget permits.

For a connected graph, the number of graph parking functions at a fixed sink is tau(Gamma), by the burning bijection. [Perkinson--Yang--Yu, *G-parking functions and tree inversions*](https://arxiv.org/abs/1309.2201) Choosing the sink multiplies this by at most |V|. Introducing a rotor order is additional data; if that cyclic order is physically retained, its angular incidences must also be charged. This is consistent with the [existing injective sphere construction for all dual spanning trees](moving-anchor-sphere-actions.md): its multiplicity is real, but its logarithm remains linear in the material graph size.

There is a concrete factorial fibre in the tempting complete-graph source. A parking-function/tree bijection on n named vertices produces n^(n-2) trees, but forgetting the vertex names leaves only exponentially many tree types. Rooting and plane ordering overcounts these types by the Catalan number, so no unlabelled superexponential source follows. Recovering the old labels needs a second intrinsic registration, such as a retained order of the original n sites. An arbitrary tree together with that order is substantially richer than a tree alone; the existing tree-surgery decoder does not retain it.

## The remaining positive target

The balanced-core reduction is useful because it makes the multiplicity exact and removes an avoidable gauge ambiguity. A lower construction must now vary the registered geometric system itself, or share a large fixed address scaffold over many operations while retaining a second independent correspondence. Counting different sinks, legal elimination orders, pivot choices, or parking histories on one sparse incidence graph cannot supply the requested unbounded logarithmic growth per tetrahedron. For a proposed repeated construction the required inverse should recover its full incidence registration, not only the selected cographic basis or its abstract tree.
