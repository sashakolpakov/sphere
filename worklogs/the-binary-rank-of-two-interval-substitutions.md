# Binary rank after two interval substitutions

In the [path action of the flag mother](interval-differences-for-a-conjugated-matching.md) let $\theta$ send each path letter to the right side of its equation (2). Write $T$ for the induced endomorphism of the binary abelianization of the free group **before** imposing those equations. Put
$$
             r=\min\{\operatorname{rank} T^2,
                      \operatorname{rank}(T^2+T+I)\}.
$$

**Theorem.** The number of passing assignments on $s$ path letters with $r\le R$ is bounded by $K^s s^{O(R)}$. Thus $r=O(s/\log(2s))$ gives an exponential bound. The proof uses only the two numerical tests and transitivity of $\langle X,Y\rangle$, which is automatic on a pass.

This includes both $T^2=0$ and, for passes, $T^3=I$. Indeed $T-I$ is invertible on a pass, so $\operatorname{rank}(T^2+T+I)=\operatorname{rank}(T^3-I)$. In the first case $\theta^2$ may even kill every word freely. That suffices for triviality since the imposed equations give $g=\theta(g)=\theta^2(g)$ on all words. At the end we give a factorial family before the last numerical test.

## Two orders read on the same sites

Recall $X=(1\,2)\cdots(2s-1\,\,2s)$, $Z=(0\,1)\cdots(2s-2\,\,2s-1)$ and $M=Y^{-1} ZY$. Each omitted singleton is fixed. Call $2i-1$ and $2i$ the upper and lower sites at station $i$ respectively. Station 0 has just the lower site 0. In $ZX$ order the upper bank goes forward and the lower bank goes backward. The $M$ pairs are noncrossing in that order.

Record $(X,Y)$ up to conjugacy. Its transitivity and cycle equality cost $K_1^s$ choices by the common full cycle bound. The station pairs are known from $X$. Mark the two banks and the $M$ singleton. It suffices to recover $M$ in this record. Indeed $Z=Y M Y^{-1}$ then recovers the original numerical path, starting at the singleton of $X$. There is no cost for naming stations.

Put $W=Y X Y^{-1}$, already known. For each $M$ pair $e$ at stations $a\le b$ use the site interval
$$
                       I_e=\{2a,2a+1,\ldots,2b-1\}.
$$
Choose $\epsilon\in\{0,1\}$ so that $T^2+\epsilon(T+I)$ has rank $r$. With $\triangle$ denoting symmetric difference define
$$
     J_e=I_e\ \triangle\
        \mathop{\triangle}_{p\in e}(\{Yp\}\triangle\{Y^2p\})
$$
when $\epsilon=1$, and $J_e=I_e$ otherwise. Repeated individual sites in the toggles always cancel, even for a fixed point of $Y$. Define $H_{e,f}=|J_e\cap f|\bmod 2$ on the $W$ pairs $f$.

**Identity.** $\operatorname{rank}H=r$. The first substitution on the letter of the $Z$ pair $Ye$ uses, modulo two, the letters of the successive $Z$ pairs in $I_e$. After the second substitution change the output basis from increments to station potentials $D_1,\ldots,D_s$. The coefficient of $D_j$ is the parity of the sites in $I_e$ whose $Y^{-1}$ images are at station $j$. These candidates are exactly the $W$ pair of that station. Toggling $Yp$ for the two endpoints adds the potentials at their stations, the first-substitution term. Toggling $Y^2p$ adds the potentials at the ends of $Ye$, the identity term. This gives the claimed rank after the invertible basis change.

Mark same-station pairs directly. The other pairs fall in four classes by the banks of the left and right endpoint. In each same-bank class the intervals are laminar (nested or disjoint). In each class joining opposite banks the left endpoints and right endpoints have the same linear order. Both facts follow from noncrossing in $ZX$ order. Mark class and endpoint role at each site. These marks all cost $O(s)$ bits.


## What a vanishing sum of rows transmits

Take any collection $F$ of pairs whose $H$ rows sum to zero. Write $I(F)$ and $J(F)$ for the symmetric differences of their respective sets. Then $J(F)$ is $W$-invariant. It meets every $W$ pair evenly, and even cardinality excludes the one singleton.

We can encode a perfect matching of the $2|F|$ endpoint occurrences by walks using only the known permutations, of total length $O(|F|+|I(F)|)$. The matched occurrences need not be the two ends of a true $M$ pair. To see this, supply each occurrence at $p$ with a connection to its $X$ station. If $\epsilon=1$, give it two more connections to the stations of $Yp,Y^2p$. Add all $W$ edges in $J(F)$ as edges between their $X$ stations.

Each station has even degree. Indeed the projection of $I_e$ to stations modulo two consists exactly of its endpoint stations, with multiplicity, since the intervening pairs cancel. The extra connections account for the toggles. Each occurrence has odd degree. Pair all incident half-edges at each station, and pair all but one at each occurrence. This leaves walks matching the occurrences and possibly closed walks, which can be dropped. Every step between actual sites uses a bounded number of $X,W,Y$ or inverse arrows. Hence recording the walks in a fixed alphabet with delimiters costs only $O(|F|+|I(F)|)$ bits. Where each endpoint has two occurrence slots for two different sums, add a bit identifying the destination slot. The decoder can follow each walk without knowing the members of $F$.


## An auxiliary tree for each class

Build a tree with one edge per $M$ pair of the class. At each node $v$ use the set $F_v$ of incident edges.

For a same-bank class use the inclusion tree of the intervals with an extra outer root. The edge of an interval joins its node to its immediate parent. Thus $I(F_v)$ at a nonroot is the region left after subtracting its children, and at the root it is the union of the outer intervals. Every site occurs at most twice over the nodes.

For a cross-bank class use a path of edges in increasing left-endpoint order. Every numerical site belongs to a consecutive run of intervals since the right endpoints increase too. Again it lies in at most two of the sets $I(F_v)$, including at the two ends of the path.

Call a node exceptional if its incident rows of $H$ sum to a nonzero row. There are at most $12r$ such nodes in each tree. Indeed the matrix of these sums has rank at most $r$. Each site belongs to at most two raw regions and is toggled from at most two endpoints ($Y$ and $Y^2$ are bijections), each contributing at two nodes. Therefore it belongs to at most six corrected regions. A column for a $W$ pair is supported on at most twelve nodes. Take a column basis to bound the number of nonzero rows.

For every ordinary node send the matching of its endpoint occurrences just constructed. The total walk cost is $O(s)$ by the two-occurrence bound for raw regions and $\sum_v |F_v|=2|E|$ in each tree.


## Recovering the true pairs

Give each site of each class two slots, one for each end of its auxiliary tree edge. Join the two slots of that site. The transmitted walks at the ordinary nodes join these site segments into circuits and paths. Their projection to the auxiliary tree traverses each tree edge twice overall, once for each endpoint site of the unknown $M$ pair. The decoder knows the circuits and paths from the slots, even though it has no names for nodes of the auxiliary tree.

Whenever a path projects to a walk with both ends at the same exceptional node, mark it by one bit and close it. The remaining paths project between distinct exceptional nodes. There are only $O(r)$ of these. In the minimal subtree connecting the exceptional nodes, suppress ordinary degree-two nodes. The resulting tree has $O(r)$ edges since all its leaves are exceptional. Each path between distinct exceptional nodes must traverse a whole one of the suppressed chains, and any such chain can be traversed at most twice in total. For zero or one exceptional node there are no remaining paths. Pair the remaining ends at each exceptional node, possible because the original count of slots there was even and we have removed pairs. Transmit these last pairings explicitly at cost $O(r\log(2s))$.

Every resulting circuit projects to a closed walk in a tree. It uses both copies of each edge that it visits, since every edge is a cut. Moreover the pairs of visits are noncrossing along the circuit. Between the two traversals of any one edge the walk stays on one side of that cut, and outside them it stays on the other side. Thus a noncrossing matching on each known circuit recovers all actual $M$ pairs. The total cost of these matchings is $O(s)$ bits. This proves the theorem.

## Why the two-substitution test looked promising

Here is an explicit stock with no group debt and factorial multiplicity before the cycle sum in (1) of the [path test](interval-differences-for-a-conjugated-matching.md). Use $s=5k$ and name each consecutive packet of stations $a_i,c_i,d_i,b_i,r_i$ in that order. Fix 0 in $M$. In each bank match the sites of $a_i,b_i$ and the sites of $c_i,d_i$. At $r_i$ match the upper site to the lower site. These pairs are noncrossing.

Name the letters by station, and put $S_i=g_{c_i}g_{d_i}g_{b_i}$. For any permutation $\pi$ of the packets assign the two outer pairs of packet $\pi i$ to rows $c_i,b_i$ with opposite directions. Thus $\theta(g_{c_i})=S_{\pi i}$ and $\theta(g_{b_i})=S_{\pi i}^{-1}$. Assign the same-station pairs to the $d_i$ rows, where the image is empty. Assign the inner pairs arbitrarily to all remaining rows, giving images $g_{d_j}^{\pm1}$. Then $\theta(S_i)=1$ identically and every word dies under two substitutions.

This gives at least $(k!)^2(2k)!$ assignments for one fixed noncrossing matching. The theorem shows that imposing the remaining cycle sum leaves only exponentially many. A superexponential construction in this model must avoid the low-rank bounds for both binary operators.

[Checks of the operators, the walks and the circuit matching](verify_two_interval_substitutions.py)
