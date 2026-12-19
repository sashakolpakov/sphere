# Selecting cliques of first returns in the flag mother

Use the [flag mother](a-quarter-bound-in-the-flag-mother.md#the-return-matrix)
$$
   \Gamma=A_4*_{C_3}S_3=\langle a,b,t\mid a^3=b^3=(ab)^2=t^2=(at)^2=1\rangle,\qquad p=b^{-1}t .
$$
Count conjugacy classes of index-$12N$ subgroups $H$ with both factors acting freely on the cosets. Let $R_H$ be normally generated in $H$ by the first returns of $p$. Write $b_H$ for the dimension of the abelianization of $H/R_H$ over $\mathbb F_2$.

**Theorem.** With $\rho=290/2261$ and $A=\rho+3/20$, uniformly for $0\le h\le N+1$,
$$
 \log\#\{[H]:b_H\le h\}
 \ \le\ \left(\frac{1-\rho}{5}N+\frac{4+A}{5}h\right)\log(N+1)+O(N).
$$
In particular for the unmarked generalized sphere count at the original size,
$$
             \log S_N\le \frac{1971}{11305}N\log(N+1)+O(N).
$$
The coefficient is $0.17434763379\ldots$. Over the rationals the same coefficient follows with remainder $O(N\log\log(N+3))$ by using the [field-independent one-fifth bound](one-fifth-by-propagating-two-entry-returns.md) in the last step.

## Neighbours of a first return

Use the [independent return selection](choosing-the-flag-tree-around-independent-return-supports.md) before specifying any tree. In the graph $D$ of factor orbits with the bivalent side suppressed there are $N$ vertices, $2N$ edges and cycle rank $g=N+1$. Each vertex has four ports, with one turn for each unordered pair of different ports. Opposite turns use disjoint ports. A crossing transports the three slots at a port bijectively to those at the paired port. Alternating turns and crossings give the circuits for the two orientations of the first returns. Their lengths in turns sum to $6N$.

Select any $g-b_H$ circuits with independent edge circulations. This is possible since projection to any cotree coordinates identifies the cycle space of $D$ with the generator coordinates. Join two distinct selected circuits in a conflict graph when they visit the same vertex of $D$.

Fix a selected circuit of length $\ell$. Place two positions at each crossing, for the two other slots carried across the same paired ports. Place one more position at every turn, for the opposite turn. These $3\ell$ positions cover all conflict neighbours. At each visit the two positions from the preceding crossing, the opposite turn and the two positions from the following crossing designate circuits passing through the current vertex. The two positions of a crossing work at **both** adjacent visits. This uses the actual transport of slots, also when the paired ports have the same vertex.

Assign each distinct conflict neighbour to just one of its positions. Treat unused positions as dummies, including repeated or self occurrences. Give the selected circuits independent continuous uniform priorities and use independent priorities for every dummy. Keep a circuit of length at most eleven if its earlier positions are contained in the five positions of a single visit. Longer circuits are skipped. In the resulting order all earlier kept neighbours of a kept circuit form a clique.

For $\ell\ge3$ the visit sets each have five positions and two consecutive sets share exactly two. Nonconsecutive sets are disjoint and each position occurs at most twice. Hence the numbers of subsets of sizes $2,3,4,5$ contained in some visit set are
$$
                    9\ell,\quad 10\ell,\quad 5\ell,\quad \ell .
$$
Conditional on the number of earlier positions, a uniform subset of that size is earlier, and the number itself is uniform on $0,\ldots,3\ell$. Thus at lengths $3\le\ell\le11$ the retention probability is
$$
 p_\ell=\frac{1}{3\ell+1}
     \left(2+\frac{9\ell}{\binom{3\ell}2}
             +\frac{10\ell}{\binom{3\ell}3}
             +\frac{5\ell}{\binom{3\ell}4}
             +\frac{\ell}{\binom{3\ell}5}\right).
$$
For $\ell=1,2$ just the events with zero or one earlier position give $2/(3\ell+1)$. The [finite rational inequalities](verify_flag_return_cliques.py) give $p_6=\rho$ and a lower bound $A-\ell/40$ on the probability for every length, since this expression is negative from length twelve onwards. Consequently some selection keeps at least
$$
                 A(g-b_H)-6N/40\ \ge\ \rho N-A b_H
$$
circuits. No independence between the retention events is required.

## Paying a linear cost for the whole support

The kept conflict graph has bags of size at most six. For each kept circuit use a bag consisting of itself and all its earlier kept neighbours. Attach it to the bag of its latest earlier kept neighbour, if any. The other earlier neighbours also belong to the parent bag because they form a clique with that parent. Thus the bags containing any fixed circuit are connected, and every conflict edge has both ends together in a bag.

Let $D_0$ be the union of the kept walks, retaining distinct edges in $D$. Enlarge each bag to contain all vertices visited by its circuits. Each enlarged bag has at most 66 vertices. Every edge of $D_0$ appears within one of these bags. All circuits visiting a fixed vertex form a clique, so their bag subtrees intersect pairwise. Their union is connected, proving the connectedness condition for that vertex.

Thus $D_0$, up to isomorphism with ports and slot maps retained, costs $O(N)$ bits in total even if its components are large. Order and root the bag forest. Give a bounded number of vertex slots in each bag, a partial bijection of slots on each forest edge for the common vertices, and every graph edge at one bag containing both ends. Each graph vertex has degree at most four, so this costs a bounded amount per bag including loops, multiplicities and slot maps. Equalities along forest edges recover all vertices. The contour of the forest costs a linear number of bits.

Choose a spanning tree of each component of $D_0$ and extend their union to a spanning tree of $D$. Record the latter by the usual rooted flag tree code. Mark the local trees in both records, including singletons. List the component records in tree discovery order, with component sizes or delimiters. For each component mark corresponding roots and the correspondence of the child edges at every vertex. Bounded degree gives a total cost $O(N)$, and propagating from the roots now identifies every support vertex in the full tree. Thus all the support crossings are installed. In particular there is no factorial for aligning equal components.

## Remaining port pairs

Write $k$ for the number of installed cotree edges. It is the cycle rank of $D_0$, hence at least the number of kept circuits by independence. After following tree and installed crossings there remain $2(g-k)$ ports with known strands pairing their slots. Closed strands can be discarded since they have zero projection. The remaining return matrix has rank at least $g-b_H-k$ by deletion of $k$ coordinates.

Apply the [linear decoder, binary one-fifth bound](linear-decoder-for-cubic-parity-pruning.md#binary-one-fifth-bound-with-linear-remainder) to the remaining $g-k$ pairs. The log count is at most
$$
            \frac{g-k+4b_H}{5}\log(1+g)+O(g).
$$
Together with $k\ge\rho N-A b_H$ this proves the theorem. With a different coefficient field use the same support code and the earlier one-fifth decoder with its larger instruction bound. Finally the [flag correspondence](mother-group-permutation-coordinates.md) gives the assertion for spheres by normal generation, with a root costing at most $12N$ choices.
