# How much can a circular weld forget about its endpoints?

The [antipodal retirement construction](antipodal-retirement-in-circular-sphere-registers.md) starts with $s=2^H$ seeds carrying $k=4H$ stations each. Write $B=sk$. Every endpoint matching in its indexed stock is different. Its logarithmic size is

$$
    (B/8)\log H+O(B).
$$

Two weaker observations of a final matching also have this order of growth. They describe specific alternatives to physically preserving the entire initial station order.

## Unordered packets inside a seed

In each of the two endpoint banks of each seed, partition its $k$ positions into packets of a fixed size $d$, apart from a possible short packet. Keep only the incidence relation saying which endpoints belong to each packet, which packets belong to a bank and which two banks belong to the same seed. Forget **all** orders and names, including the orders inside the packets. Also keep the final arcs as unordered endpoint pairs. If $p=\lceil k/d\rceil$, the logarithm of the number of indexed matchings yielding any one such observation is at most

$$
  \log(s!)+s\log 2+2s\log(p!)+2sp\log(d!)
       \le (2/d)B\log H+O_d(B).
$$

Indeed choose the seed and bank names, then the packet and within-packet permutations independently. Allowing permutations of the shorter packet only enlarges the bound. The first term is $O(B)$ since $\log s=H\log 2$. Thus for every fixed $d>16$ the observations have log multiplicity at least $(1/8-2/d)B\log H-O_d(B)$. At $d=32$ this retains at least half the asymptotic leading coefficient. Permuting each bank independently even forgets which two original ends belonged to the same station.

## Ordered short strands with no seed grouping

Alternatively, cut each original endpoint bank into consecutive strands of length at most $D$. Inside each strand retain the linear adjacency of its endpoints. Completely forget the banks, seeds, and which strands used to be consecutive. With $q=2s\lceil k/D\rceil$ strands, the loss is at most $\log(q!)+q\log 2$: one may permute the strands and reverse each. Taking, for example, $D=\lceil 32 H/\log H\rceil$ for large $H$ gives

$$
 \log(q!)+q\log2 \le ((\log2)/16+o(1))B\log H .
$$

Here $q\le 2B/D+2s$ and $\log q\le H\log 2+O(\log H)$. Thus even disconnected pieces of the seed orders, without any identification of their seed of origin, retain a positive fraction of the log stock. The number of stations per strand is $o(H)$. For comparison, using full-length strands per bank gives a loss of only $O(B)$.

## From either observation to a sphere count

For the first observation the desired spatial graph consists of a seed vertex, its two bank vertices, their packet vertices and their incident endpoint leaves, together with the final matching edges. For the second it consists only of disjoint register paths on the endpoints and the matching edges. A minor model of the appropriate graph in the triangulation's one-skeleton suffices. Each branch set can be shrunk to a tree on its used terminals. Mark its tree edges, one edge for each required adjacency, and the finitely many vertex and edge roles, using a fixed palette. Contraction reads the abstract observation, including any coincident endpoint adjacencies by their different edge roles. There are at most $\exp(O(T))$ such colourings in $T$ tetrahedra. The same reasoning works with literal marked subcomplexes or with bounded subdivisions of the triangulation.

Consequently a price of $O(B\log H/\log^* B)$ tetrahedra for either observation keeps the iterated-log margin. A price of $o(B\log H)$ keeps a superexponential margin. These price tests concern the complete model in a closed sphere. Keeping one distinguished vertex for a whole packet, or keeping consecutive labels joined during a split, requires a geometric realization. The counting argument allows the two different forms of data loss without assuming either realization. [All-size padding argument](marking-budget-for-iterated-log-sphere-growth.md)
