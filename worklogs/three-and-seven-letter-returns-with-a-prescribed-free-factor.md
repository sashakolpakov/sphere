# Three- and seven-letter returns with a prescribed free factor

In the [open Whitehead test](open-whitehead-graphs-and-the-return-cactus.md) there are factorially many systems satisfying its three combinatorial tests with the same stabilizer quotient. They have $N=4m$ components, for $m$ even, and their group is exactly $F_{m/2}*C_2$. A free basis for the free factor is visible at the same numerical positions for every input.

## Constructing the ports

Use the two numerical lanes and the straight slot of the [singleton cycle construction](the-central-cyclic-quotient-of-the-five-letter-returns.md). The $a$ letters are the $N$ singleton words on this cycle. Give its two lanes the directions $d=+,+,-,-$ on every tile $4i,\ldots,4i+3$, with $i\in\mathbb Z/m$. At each $b$ port the numerical slot $d$ matches the straight slot at the opposite end of its letter. Its other numerical slot matches the other numerical slot across that letter.

Make two copies $S,C$ of $Z=(\mathbb Z/m)\times\{+,-\}\times\{0,1\}$, with positions in tile $i$ given by

| Sign | $S$ | $C$ |
|---|---:|---:|
| $+$ | 1 | 0 |
| $-$ | 2 | 3 |

The last coordinate is the lane. Write $a$ for the lane swap on $Z$, $t$ for the sign swap at the same tile, and $v$ for the involution pairing $(i,-,\ell)$ to $(i+1,+,\ell)$. The uses of $a$ for a permutation and for a singleton letter are distinguished by their arguments. Traversing a numerical edge can connect two slots of type $d$ at $S(z),S(tz)$, two slots of type $-d$ at $C(z),C(vz)$, or opposite slot types from $C(z)$ at $d$ to $S(z)$ at $-d$. This describes all horizontal steps.

Let $P$ preserve $\mathrm{sign}(z)(-1)^\ell$ on $Z$. Pair the $b$ port $S(z)$ to $C(Pz)$ with value $f_z$ when read in this direction. The slot orders at opposite ends reverse by the parity condition on $P$. From $C(Pz)$ the short loop reads $f_z^{-1} f_{tz}$ and ends at $C(Ptz)$. From $S(z)$ the other loop reads
$$
       f_z f_{Pz} f_{P^{-1}vP^2z}^{-1} f_{P^{-2}vP^2z}^{-1}
$$
and ends at $S(P^{-2}vP^2z)$. The two and four $b$ steps alternate with one and three numerical steps respectively. These walks use all the slots: each $b$ edge has endpoint readings at $S,C$ and its remaining internal passage occurs in the long walks. The ends close at the other port of their numerical site precisely when
$$
                         P t P^{-1}=a,\qquad P^2 a P^{-2}=v.
$$
This gives the required four-cycle local charts, cactus and order tests. The exact word equations after removing the $a$ singletons are
$$
                   f_{tz}=f_z,\qquad f_z f_{Pz}= f_{az} f_{Paz}.       \tag{1}
$$

There is a free quotient even before choosing a specific $P$. Set $e=P a P^{-1}$. Then $t,a,e$ are commuting involutions: $a,e$ are the images of $t,a$ under $P$, and $t,e$ have images $a,v$, which also commute. Assign an independent free generator to each $\langle t,a,e\rangle$ orbit, using it for every $f_z$ in that orbit. Equations (1) hold term by term on each side. Hence every such registration surjects onto a free group of rank at least $|Z|/8$. The same argument permits several numerical clocks and arbitrary phase permutations between them provided that the aggregate matches still have $PtP^{-1}=a$, $P^2aP^{-2}=v$, and $[t,a]=[a,v]=1$. It identifies which endpoint or word pattern a repair must change.

## Permuting the small orbits

Set $H(i)=i+m/2$ and $e(i,s,\ell)=(H(i),s,1-\ell)$. Both triples $(t,a,e)$ and $(a,e,v)$ consist of commuting involutions and act freely as groups of order eight on $Z$. For the first triple the product $ae$ supplies the nonzero half-turn and $t$ an independent sign flip. For the second, $v$ supplies an independent sign flip. Each triple therefore has $m/2$ regular orbits. Choose any bijection between the two orbit sets and transport their three ordered generators by $P$:
$$
                   Pt=aP,\qquad Pa=eP,\qquad Pe=vP .
$$
Choose images of basepoints with the same sign times lane parity. Each generator flips this parity on both sides. The equivariant extension supplies a permitted $P$ for every bijection. The endpoint conditions above hold.

The marked numerical data distinguish the $(m/2)!$ bijections because the letter pairing from $S$ to $C$ reads $P$. Erasing marks costs at most exponentially many readings. Indeed one can specify the origin and direction of the singleton cycle, the four positions modulo four and the order of the two ports at each numerical site for that cost. The singleton words and the open four-vertex graphs are read directly from the linear word system.

## Calculating the nonabelian group

By (1) the value on $S(i,s,\ell)$ is independent of $s$. Write it as $g_i r_i^\ell$. Equation (1) identifies
$$
               f_z^{-1}f_{az}=f_{Pz}f_{ePz}^{-1}.
$$
Replacing $z$ by $tz$ leaves the left side unchanged and flips the lane of $Pz$. Evaluating both target lanes at tile $j$ gives
$$
   g_j r_{Hj}^{-1}g_{Hj}^{-1}=g_j r_j g_{Hj}^{-1},\qquad
   r_{Hj}=r_j^{-1}.
$$
Call the common target value $D_j$. In particular $D_{Hj}=D_j^{-1}$. Replacing $z$ by $ez$ changes $(i,\ell)$ to $(Hi,1-\ell)$, preserving the left side because $r_{Hi}=r_i^{-1}$. On the target it applies $v$ to $Pz$, so $D_j=D_{j+1}$ at every numerical boundary. Thus there is one $D$ with $D^2=1$. Taking lane zero on the left gives $r_i=D$ for every $i$, and the definition of $D_j$ gives $g_{Hj}=Dg_jD$.

Conversely choose one arbitrary $g_i$ for each half-turn pair and an arbitrary involution $D$ (possibly the identity). Set $g_{Hi}=Dg_iD$ and $f_z=g_iD^\ell$. Then the two sides of $f_z^{-1}f_{az}=f_{Pz}f_{ePz}^{-1}$ both equal $D$. This proves the claimed free product. One value $f_{(i,+,0)}$ from each numerical half-turn pair freely generates its free factor.

A second set of comparisons would collapse all these generators to one. Adjoin $f_{az}=f_z$ and $f_z f_{Pz}=f_{ez} f_{Pez}$ for every $z$. The first kills $D$; the second then gives $g_j=g_{j+1}$ since $Pe=vP$. The resulting group is infinite cyclic. Realizing these comparisons as native rows and closing the cyclic group are additional requirements.

[Check the physical slot walks and free-product substitutions on distinct cube bijections](verify_three_seven_free_factor.py)

## A graph that must acquire enough closed walks in a repair

Set $k=m/2$ and write $I$ for $i$ modulo the half-turn. Make a cycle on these $k$ indices with an extra midpoint on every edge. Each source cube is indexed by $I$. A target cube is indexed by one midpoint, since $v$ connects the minus sign at $j$ to the plus sign at $j+1$ and $ae$ makes the half-turn. For the chosen bijection, add an edge from each $I$ to its assigned midpoint. This gives a bipartite cubic multigraph $G$ on $2k$ vertices with its numerical cycle singled out.

After keeping the numerical singleton cycle, the $a,b$ letters can be seen as edges of the graph on $4m$ physical sites. Each nonsingleton cactus loop, including any newly shortened loop, is a closed walk there before its $a$ letters are erased. Project this graph to $G$ by sending each physical site of tile $i$ to $I$. Each $a$ step goes to a constant path or two steps of the numerical cycle. The directed $b$ step from $S(z)$ to $C(Pz)$ goes along the new edge of its source cube to its assigned midpoint, then from there to the endpoint indexed by the tile of $Pz$. In particular different $b$ letters in the same source cube use the same matching edge.

Suppose a repair keeps these letter pairings and this numerical cycle, with the remaining rows again loops at their physical sites. It may change the slot choices and all the loop lengths. Project each word after erasing its $a$ letters to its vector of matching-edge usages modulo two. If the repaired binary group is zero, the word vectors span the entire binary space on the $b$ letters. The subsequent projection onto matching-edge coordinates is onto $\mathbb F_2^k$, since each of the $k$ new edges is used by a $b$ letter. Thus there must be $k$ closed walks in $G$ independent on these coordinates. Their total length is at most $10N$: each physical loop letter contributes at most two projected steps and there are $5N$ physical loop letters in total. The same argument applies if new letters are included, provided there is still a projection of bounded length per step that has full matching-edge rank after erasing the singleton edges.

For a uniformly random cube bijection, with probability tending to one this condition fails. For $L<k/2$, the expected number of simple cycles of length at most $L$ is $O(3^L)$. To see this, start from any of $2k$ vertices and prescribe the successive choices of forward numerical, backward numerical or matching edge. A cycle shorter than the numerical cycle includes a matching step. Expose the uniform matching through all but the last matching step of the pattern. For a simple cycle that step uses a fresh edge: its endpoint is prescribed by the remaining numerical steps and is uniform on at least $k-L+1$ possibilities. Count both orientations, including the possible digons formed by a matching and a numerical edge. This proves the expectation bound by summing the geometric series over lengths.

Choose $L=\lfloor(\log k)/(4\log 3)\rfloor$. With probability tending to one there are fewer than $k/2$ simple cycles of length at most $L$. Short closed walks decompose modulo two into these simple cycles. Consequently at least $k/2$ of the independent projected walks must have length greater than $L$, contradicting the linear budget for large $k$. This restriction applies to repairs carrying the stated projection. A construction can change the projection itself or select a different distribution of registrations.
