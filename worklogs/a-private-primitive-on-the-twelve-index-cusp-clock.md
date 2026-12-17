# A private primitive on the twelve-index cusp clock

A single clock can register eight independently ordered lists of cusp triples. In each copy of the twelve-index component below, a fixed 32-step circuit in an actual vertex link kills one free generator. The circuits in different copies are disjoint for every order of the lists.

## The switches and their words

Number the sites from 0 to 11. The four numerical triples are the consecutive increasing triples. The second permutation has the four ordered triples

    (10,6,5), (8,11,2), (0,4,7), (3,1,9).

Use two four-visit packets per site. The local slot names for the first packet are (Y, Ua, X, Zb) and for the second they are (Za, V, W, Ub). Slots 0 and 1 are red public visits, and slots 2 and 3 are blue. In slot order their prescribed exit images are (2,3,1,0) and (3,2,0,1), respectively. Extra private switches implement those exits in the actual chronological order. [Native four-visit construction](prescribing-four-visit-returns-on-several-clock-circles.md)

Write each triple as one segment of the public clock. Each of its three gates touches a distinct private sheet twice. In a numerical segment all gates are red. For a second-permutation segment all gates are blue. The two public event lists are

    numerical   G0, Y↑, G1, G2, W↑, G2, G1, (Ub,Ua)↓, G0
    second      G1, X↓, G0, G0, (Zb,Za)↑, G1, G2, V↓, G2.

An arrow iterates over the three entries. A parenthesized pair is emitted together at each entry. Each segment has 18 public events. Each packet touches only one segment of each kind. Its cyclic private trace is consequently fixed by these two internal orders.

The consecutive Ub,Ua and Zb,Za transitions supply the inverse-letter identifications of the double-star clock. Denote the surviving letter at each site by yᵢ, now indexed from 1 to 12. The gates keep all remaining nonempty full-selector words within their own twelve-index component. Reading their cycles gives the following signed rows up to rotation, inversion and free cancellation. [Double-star reductions](a-braid-return-on-the-double-star-clock.md)

     -1   2  -4   5
      2 -10  12  -9   8  -1
      1  -8   7 -11  10  -2
      1  -5   6 -11  10  -4   5  -8   9  -3
     -2   3 -12  11  -6   4
      4 -10  11  -7   8  -5

Eliminate letters 1, 10, 7 and 2 in that order. Their successive replacement words in signed notation are (2,−4,5), (12,−9,8,−5,4), (9,−12,11) and (3,−12,11,−6,4). The two other rows freely cancel. Different modules retain disjoint letters, giving a free group of rank 8m for m copies.

## The extra boundary relation

In the first numerical triple of each component start on the public sheet at its third Y exchange. On the three-colour vertex link omitting colour 0, cross the following faces in order.

    1 3 1 3 1 2 1 3   1 3 1 3 1 3 1 2
    1 3 1 2 3 1 3 1   2 3 1 3 1 3 1 2

With the finite switch choice in the verifier this is a simple closed 32-step circuit. One can check it on a single cut-open module. Every step on a private wire stays between its two registered segments. On the public sheet the walk uses internal positions of the segments, with zero-based positions between 1 and 15 inclusive. Moving a segment to a new position on the public clock, or changing either neighbouring module, preserves the same path. Paths for distinct modules use disjoint link triangles.

The cyclic signed word is (−9,8,−5,4,−2,3). After the four eliminations it becomes (−9,8,−5,6,−11,12). The occurrence of 9 is unique. The 2-handle on this curve therefore changes the group from free rank eight to free rank seven, independently per module. A bounded refinement realizes all the handles in O(m) tetrahedra.

## The two normal fibres

Let U = {0,1,3,4,7,9} in the original zero-based indexing and V its complement. For module j, send every signed letter at a U site to petal uⱼ, and those at the other sites to vⱼ, preserving signs. All three-colour link walks have zero resulting free word on the tested charts. Lift each link to the Cayley tree, and read the usual normal polygons over petal midpoints from the four corner values. In the tested one-, two- and four-module charts, each uⱼ gives a connected closed sphere with 320 normal pieces. Each vⱼ gives a connected closed torus with 304. The native positive links have genera 3m, 3m. The verifier computes the words, connectedness, weights and Euler characteristics directly. [Reproducible chart and checks](verify_twelve_sheet_cusp_meridian.py)

The counting issue can be expressed in terms of three sets of module labels. A numerical register sees four lists. The two pure U lists and the two pure V lists each form their own pair of registers. If the two relative identifications are discarded by cutting, the ordered lists modulo the three independent relabellings have (m!)⁵ possibilities. Removing the two nonseparating cohomology directions and the 32-step primitive would leave rank 5m. That inventory meets the leading coefficient of the genus-dependent boundary-chart charge. A strict gain still requires some additional information or a further independent relation. [Handlebody inventory estimate](amplifying-handlebody-inventories-with-short-boundary-meridians.md)
