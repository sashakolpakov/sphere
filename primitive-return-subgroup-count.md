# Subgroup counts with a primitive return and a fixed word list

Fix a basis F_r=⟨t,a₁,…,a_{r−1}⟩, r≥2, and a finite list of cyclic words W₁,…,W_m. For an actual index-d subgroup H let N_H be the normal closure **inside H** of all its actual cycle returns of t and the W_i. No normality of H in F_r is imposed. Let L_i count all occurrences of a_i or its inverse in the word list, and put L=max L_i. For L≥1, any field K and integer b≥0, the count with c(t)=j and b₁(H/N_H;K)≤b is at most
$$ C^d(d+1)^{h-(h-b)_+/L},\qquad h=(r-1)d+1-j. \tag{1}$$
Consequently the count over all actual subgroups is at most
$$ C^d(d+1)^{(1-1/L)(r-1)d+b/L}. \tag{2}$$
The constant depends only on the fixed rank and words, not the field or degree. These bounds include all H=N_H. At L=1,b=0 the bound is exponential. No manifold realization is required.

## Graph and strand data

Cap and contract every t-cycle in the Schreier graph. The connected resulting graph J has j cyclically decorated vertices, E=(r−1)d directed generator-coloured edges and cycle rank h. Each sheet position has a head and a tail port of each generator colour. The unknown pair O_{i,z}—I_{i,a_i z} recovers a_i; the cyclic vertex decorations recover t.

Each occurrence of a_i or its inverse in the word list contributes a typed end at every port of colour i. Intervening powers of t prescribe all local turns. True pairings join equal occurrence types and complete exactly the actual word-return circuits, including repeated and opposite traversals. Each port has at most L ends. Words containing only t become trivial after the first contraction.

Choose a spanning tree of J. The matrix of return circulations in cotree coordinates has h rows with at most L nonzeros each. Over the rationals its rank is h−b₁(H/N_H;Q). The rational Betti number is at most its counterpart over any field, so the stated sublevel gives a nonsingular minor of order at least (h−b)₊.

## Sparse pivots

An invertible square matrix of order s with at most L nonzeros per row has a triangular submatrix of order at least s/L. Retain a nonzero pivot on one row and remove all u≤L columns incident to that row. The remaining s−u columns vanish there and are independent. Choose a nonsingular square minor on other rows and repeat. Put the first pivot before the residual minor. All pivots remain entries of the original matrix, and each retained row pays for at most L removed columns.

## Reconstruction

The decorated spanning tree costs C^d. Use a rooted plane tree, list children in the cyclic order of coloured head and tail ports, and give the positive t-cycle lengths in traversal order. Their sum is d. Mark tree ports and the parent port at each nonroot vertex. Subsets and the product of vertex valences cost exponentially in the total 2(r−1)d ports. Tree order then fixes every tree mate. All word turns are known.

Reserve the p≥(h−b)₊/L selected cotree pairs by marking their ports. Pair the other cotree ports freely in at most ((r−1)d+1)^{h−p} ways. At each open port record a maximal pairing of opposite-directed ends belonging to the same eventual return circuit. Only this bounded local matching is stored, not the circuit names. The remaining strand paths give a graph of degree at most L on open ports.

The [signed decoder](tangle-meridian-port-count.md#recovering-the-reserved-mates) applies with singleton blocks. On the designated column of a last surviving pivot, all other surviving rows are zero. Rational signed cancellation removes all ends there. Balance and the nonzero pivot force its two true ports into the same component of that circuit's paths, and hence make them adjacent. A deterministic queue of adjacent port pairs, with a recorded bit saying whether each is true, therefore always finds a true pair. Each installation changes boundedly many strand connections, path endpoints and queue entries, so the total bit count is O(d). Early installations preserve a triangular witness on the remaining rows.

All generator permutations are now recovered on temporary sheet names. Mark one sheet, at cost at most d, to recover an actual subgroup. No factorial ordering of isomorphic vertices or sheet names is stored. Absorb (r−1)^{h−p} into C^d to obtain (1). Since h≤(r−1)d and h−(h−b)₊/L≤(1−1/L)h+b/L, summing the at most d bins proves (2).

If L=0, the additional returns impose no further relation and the quotient is free of rank h; no division by L is used.

At L=1 there is also an exact group computation. Ignore t-only words and let q be the sum of the numbers of cycles of the remaining W_i in the given action. Every such return disk traverses a private non-t edge exactly once, and that edge occurs in no other return: each generator has only one occurrence in the entire word list, and its lifted occurrences partition the sheets. Remove one private edge together with each disk. The remaining graph stays connected, so H/N_H is free of rank h−q. Thus full normal generation is equivalent to
$$c(t)+\sum_{W_i\text{ not t-only}}c(W_i)=(r-1)d+1.$$
For the fixed list this is tested in O(d) time by evaluating the word permutations and counting cycles. This recovers the free-basis case: select one non-t letter from each relevant word and replace it by that word in the basis. No other word contains the selected letter, so these elementary basis changes put all the relevant words together with t into a common free basis. This identification is not a new classification of arbitrary peripheral words.

## Three occurrences and scope

For L≤3 the [13/25 selection theorem](three-entry-tree-pivots.md) also gives C^d(d+1)^{h−(13/25)(h−b)₊}, using blocks of order at most 1024 in the same decoder. At L=1 the singleton bound is stronger. For the marked two-string tangle a separate surface count combines with this estimate to give the [12/37 bound](tangle-meridian-port-count.md).

These exponents use the free subgroup's own index. Transfer to the original tetrahedral group still requires the index conversion and inverse multiplicity. No sphere lower construction follows from these upper bounds.
