# Recovering dihedral orbits from partial reflections

Use the [three-bank action](two-plane-charts-for-unrestricted-dihedral-returns.md) of $\Lambda=S_3*_{C_2}S_3$ with perfect involutions $P,L$ on $n$ sites. Put
$$
 T=LP,\qquad R=PLP,\qquad A=FL .
$$
Both $(F,P)$ and $(F,L)$ must be connected at cycle equality. Only these two tests are used in the count. The dihedral orbits are the $k$ alternating polygons of $P,L$. A polygon on $2s$ sites can have $s=1$.

Given $F,L$ up to renaming, we have to count the possible $P$. A $P$ pair with both sites in one $F$-cycle is called a loop. The following information costs at most $C^n$ choices, including $F,L$.

* Take all the $P$ loops.
* At any $A$-cycle carried to itself by $R$ acting as a rotation or reflection of its cyclic order, take all its $R$ arrows.
* One can also take specified subsets of $P$ and $R$ arrows whose joint inventory given $F,L$ is exponential.

Indeed a connected pair $(F,L)$ at equality has an exponential inventory by the ordered tree and noncrossing completion count. For the first instruction, mark the loop ends and take a noncrossing pairing on each $F$-cycle. In the transposition expansion of $FP$, two alternating pairs applied first would split and then join a cycle. Connectivity between distinct original cycles still requires $c(F)-1$ further joins, exceeding the budget of exactly $c(F)-1$. For the second instruction, mark the cycles and, at length $d$, choose among at most $2d$ dihedral permutations. The product is exponential.

## Closing the known arrows

Start with the graph of all $L$ edges and the known $P,R$ edges. Iterate the following rules, adding every applicable edge in a round before starting the next round.

1. Take every $P$ or $R$ edge whose ends are already in one graph component.
2. If $R$ conjugates $A$ to $A$ or to $A^{-1}$, one known $R$ image determines the entire bijection on that $A$-cycle. Add those edges.

The second rule can be omitted, or used on a marked set of cycles on which the indicated conjugacy holds, with a sign per cycle. There is no bound on the number of rounds. Let $h$ count the final graph components. Let $b$ count the components using the **$F$ edges and known $P$ edges** instead.

**Count.** For given parameters the number of triples up to renaming is at most
$$
                   C^n\min\{(h-k)!, (b-1)!\}.                     \tag{1}
$$
In particular there are only exponentially many if every polygon becomes connected, even without the conjugacy assumption.

Here is why the first rule can actually be decoded at exponential cost over all rounds. Choose one $T$-orbit on each polygon as the plus side and name its sites $i_j$ with $T i_j=i_{j+1}$. Mark the two sides with one bit per site. Collapse each known $L$ edge to its plus end indexed by $j\in\mathbb Z/s$. With $P i_j$ on the $L$ edge at $j+1$ and $R i_j=P i_{j+1}$ on the edge at $j+2$, the unknown permutations are encoded by directed steps of lengths one and two.

In a connected component of $d$ collapsed vertices, add the signed lengths along a spanning tree from one vertex. If $s$ is known, the resulting integers modulo $s$ are the exact coordinates up to translation. So all internal edges can be read. If $s>2d$, ordinary integers suffice for these tests. A tree path followed by a single test edge has total absolute length at most $2(d-1)+2$.

To supply the moduli throughout the process, consider the nested component partitions in the actual closure. In each polygon select every inclusion-minimal component occurring in these partitions with $2d\ge s$. These selected components are pairwise disjoint. Mark one site in each and give its $s$ in unary. The sum of the encoded moduli is at most twice the total number of collapsed vertices. A component containing a marked site can always use its modulus, including before the selected component first appears. Any component without a mark has $2d<s$. Thus the decoder duplicates every round, by induction, with a single exponential record.

## Completing the permutations

The final graph components refine the $k$ polygons. Choose $h-k$ further $P$ edges joining them to spanning trees within the polygons. Such edges exist since all $L$ edges are known. Marking their ends and pairing plus to minus costs at most $2^n(h-k)!$. The connected components now give each polygon with its modulus, so the step calculation recovers all $P$ arrows. This proves the first estimate.

Alternatively take $b-1$ additional $P$ edges connecting the graph on the $F$ cycles. Again the price is at most $2^n(b-1)!$. The known $P$ edges now connect all $F$ cycles. Extend the current partial matching by fixed sites and multiply $F$ by it. Every remaining pair must split a current cycle. Indeed the already used pairs required at least $c(F)-1$ joins and the final equality allows exactly that many. Thus the remaining ends pair noncrossingly in the current product cycles. This proves the second estimate.

When $R$ conjugates $A$ to $A^{\pm1}$ and every polygon has odd half-length, a third estimate is $C^n u!$, with $2u$ the number of $A$ cycles whose $R$-images have not been read. All cycles fixed as sets were supplied initially. Matching the remaining cycles in pairs costs at most $2^u u!$, and the phase of each cyclic bijection costs at most the cycle length. Now $RL=T^{-2}$ determines $T$, since $T$ has odd order. This recovers $P=LT$.

## Application to arbitrary parent lists on three slots

In the [commuting construction](reversing-the-rotation-of-the-dihedral-action.md), suppose each polygon has odd half-length $s\ge11$. On its plus side all $A$ labels belong to a single $R$-invariant root cycle except possibly at $j=2,3,8$. Require the $P$ edges at 0 and 4 to be loops. The labels at 2, 3 and 8 can coincide, be root labels, or be repeated across arbitrarily many polygons.

On the collapsed $L$ edges we know the entire step-two cycle apart from at most the arrows leaving $2,3,8$. Removing all three leaves paths
$$
         4,6,8\qquad
         10,12,\ldots,s-1,1,3\qquad
         5,7,\ldots,s-2,0,2 .
$$
The two known step-one arrows $0\to1$ and $4\to5$ connect these three paths. Thus $h=k$ already at initialization. All the admissible triples together cost at most exponentially many choices, uniformly over lengths and parent lists. The formal freedom of the parent functions disappears when both connected cycle equalities are imposed. The same argument applies to any pattern in which the known step-one and step-two arrows connect each polygon.

[Step reconstruction and binary character checks](verify_dihedral_orbit_recovery.py)

## A rank test for the components left over

Suppose $R$ commutes with or reverses $A$. Write $u$ for the remaining pairs of $A$ cycles, $m$ for the total number of unknown $R$ transpositions, and $\ell$ for the number of $P$ loops. Write $a=c(FP)$. If the action passes, then
$$
                      h-k\ \le\ m-u+a-1-\ell .                    \tag{2}
$$
In particular if the $P$ edges outside the loops form a tree, only the repeated occurrences in the unresolved pairs can contribute to this bound. The $m-u$ term can be replaced by the actual binary rank of the differences below.

Give each known graph component a binary variable. Write $f_j$ for the component variable on the collapsed $L$ edge of $i_j$. On each polygon set $w_j=f_j+f_{j+1}$ on the $P$ edge at $i_j$. These edge values have dimension $h-k$ since they lose precisely the constants on individual polygons. They vanish on every known $P$ edge.

For each unresolved pair of $A$ cycles require $f_j+f_{j+2}$ to take the same value on all its $R$ transpositions. This is at most $m-u$ linear conditions. Let $z$ be the common value on the two $A$ cycles, taking zero on all known cycles. Thus $w_j+w_{j+1}=z_{[i_j]_A}$ also on known arrows. As in the [four-term calculation](reversing-the-rotation-of-the-dihedral-action.md), adding two such equations at distance two supplies all the dual coboundaries. A common additive shift of $z$ can normalize the chosen root.

There remain at most $a-1-\ell$ tests to realize $w$ as differences of potentials on $F$ cycles. Indeed the connected incidence graph of $F,P$ has rank $a-1$ by Euler equality, and its $\ell$ loops are independent one-edge circuits on which $w$ is already zero. A surviving nonzero $w$ gives a nonzero binary character of the native group by the four-term formula. This proves (2).
