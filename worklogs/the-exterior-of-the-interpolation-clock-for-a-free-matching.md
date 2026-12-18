# The exterior of the interpolation clock for a free matching

In the [interpolation test](interpolating-two-conjugate-row-permutations-for-a-free-matching.md), write $C=T^{-1}U$, $U=VTV^{-1}$ and let $P$ be the one large cycle with the $n$ nonconstant potential intervals. One can cut out this clock **before** choosing the other noncrossing permutations. The entire exterior has genus zero and all the $P$ terminals of each component lie on a single face. After suppressing the terminal leaves, just one component connects different surviving $D$ circuits. It has a vertex adjacent to each of them, and each has four parallel connections to its private $R$ circuit.

Here are the actual permutations and the proof. In the rotation pair $(U,C^{-1})$, replace the rotation of $P$ by the identity on its individual sites. Its former incidences are now pendant vertices, one terminal per site. The second shore of the bipartite graph of rotations consists, apart from these terminals, of the other long cycle $H$ on the $b_{x_i}$, the $n$ unabsorbed faces $D_i$ for $i\in I$, and the $2n$ faces $R_i$. In tables set $D_i=P$ for $i\notin I$; each occurrence of $P$ is a separate terminal. Put $J=BLB$.

Each first-shore rotation is a conjugated $T$-row. The list below gives its incident second-shore names in order, up to cyclic shift. The old potential-cycle notation is justified in the [free matching potential calculation](reading-the-free-matching-group-on-one-return-cycle.md).

| Conjugated row | Incidences |
|---|---|
| The triples at $x_i$ | $P,D_{Bi},R_i$ |
| The triples at $y_i$ | $D_{Bi},P,R_i$, with another $P$ just after the first entry at $i\in I$ |
| The doublets at $d_{x_i},d_{y_i}$ | Two copies of $D_j,R_{Bj}$ after reindexing $j$ |
| The pair at $X_{u_{x_i}}$ | $D_i,D_{Ji}$ |
| The pair at $X_{v_{x_i}}$ | $H,D_i$ |
| The pair at $X_{u_{y_i}}$ | $P,D_{Ji}$ |
| The pair at $X_{v_{y_i}}$ | $D_i,P$ |

Indeed each row simply reads the old cycles at the $V$-images of its sites. The two doublets have $j=L^{-1}Bi$ and $j=L^{-1}i$, respectively. The independent long cycle occurs at $VX_{v_{x_i}}=b_{x_i}$. At the private sites only the old $D_{Bi}$ cycles with $i\in I$ are absorbed into $P$.

After ignoring all pendant terminals and suppressing first-shore vertices with two remaining incidences, the large component has the following edges. There is a spoke $H D_i$ at every $i\in I$, four edges $D_iR_{Bi}$ at each such $i$, and the edges $D_iD_{Ji}$ for $i,Ji\in I$. The latter form paths: applying $B$ identifies them with consecutive elements of the proper subset $BI$ in the long order $L$. At the other $R_i$, $i\in I$, there is a separate tree with four incident first-shore vertices and seven terminals, by the first three lines of the table. The remaining components are a single first-shore pair connecting two terminals. In particular the overall circuit rank of the exterior is $3n+e$, with $e=\#\{i:i,Ji\in I\}$.

The original third permutation is $UC^{-1}=T$. Every $T$-cycle disjoint from $P$ survives as a face with no terminal. Exactly $3n+e$ such faces survive. The triples at $x_i$ avoid $P$ precisely for $i,Ji\in I$: their first and third sites are in $D_i,D_{Ji}$ and their middle site is on $H$. The $y_i$ triples and the $d_j$ doublets all meet $P$. For the pairs $(X_h,Z_h)$ the second site never belongs to $P$. In order $h=u_{x_i},u_{y_i},v_{x_i},v_{y_i}$, the locations of the first site are $P,D_{Bi},D_{L^{-1}Bi},D_{L^{-1}i}$. These give $3n$ further surviving faces. Every exterior component contains terminals. A connected rotation graph of circuit rank $a$ has at most $a+1$ faces. The surviving faces exhaust the entire circuit rank, so equality holds componentwise and precisely one additional face contains all the terminals of each component. This proves planarity and the asserted boundary condition without choosing rotations at the surviving circuits.

## A sufficient forest test on the two returns

Here is one way of using the exterior while working over the full free group. First choose $R_0$, a product of inverse noncrossing prefixes on $C$-cycles that preserves the [free potential](reading-the-free-matching-group-on-one-return-cycle.md) at every site. This allows arbitrary noncrossing subdivisions of all constant-potential circuits and subdivisions within equal-potential regions of $P$. Write $U_0=UR_0$. Choose $n$ disjoint transpositions $Q$ on the sites, and require both of the following.

* $(R_0Q)^{-1}$ is a prefix of $C$. The $n$ pairs of region labels connected by $Q$ form a spanning tree on $1,p_1,\ldots,p_n$.
* $Q$ splits $U_0$ maximally: $c(U_0Q)=c(U_0)+n$. Equivalently, its pairs are internal and noncrossing on each $U_0$ circuit.

Then $W=U_0Q$ passes the interpolation test. More generally the second condition is necessary if the first holds and all exterior choices are held fixed. In fact the words of $W$ are cyclic products of the oriented differences across the $Q$ arrows, since the other jumps preserve potential. These $n$ differences form a free basis by the tree property. Each transposition contributes one occurrence of its generator at either end with opposite signs. In the graph whose vertices are the $W$ cycles and whose edges are these $n$ transpositions, the relators are their incident letters in cyclic order. This graph is a forest exactly when all generators die: leaves eliminate tree edges, and a circuit leaves a nonzero abelian quotient. Its connected components are unchanged on merging the pairs in reverse, since connectivity is the orbit equivalence of $\langle W,Q\rangle=\langle U_0,Q\rangle$. If all forward switches split, this graph starts from disjoint $U_0$ vertices and each split creates two vertices linked by a new edge, so it is a forest. Conversely its being a forest means each reverse switch merges two cycles, giving precisely the displayed maximal count. This establishes the claim.

The boundary reduction and forest criterion apply to arbitrary input matchings. The faces available to an exterior routing are explicit, but the two noncrossing conditions in the forest test still constrain their relative orders.

## Two explicit short routes to the second clock

With repeated gaps the available words are directed paths: the edge indexed by gap $j$ runs from the $C$ face at $VT^{-1}j$ to the one at $Vj$. Equivalently, these edges follow $U$ arrows; each step reads the corresponding arrival letter. A $U$ transposition gives one edge in either direction and the two words are inverse. The exterior above contains two short reversible routes for every selected $i$.

* From the $p_i$ interval on $P$ use its site $g_{u_{x_{Si}}}$. A single $U$ transposition connects it to $b_{x_{Bi}}$ on $H$.
* From the zero site $g_{v_{x_{Bi}}}$ immediately before that interval, one transposition reaches $b_{y_i}$ on $D_i$. At that face one can use the transposition from $g_{u_{x_{SBi}}}$ to $b_{x_i}$ on $H$. Both sites of the middle turn belong to $D_i$.

These are the $V$-images of the corresponding $(X_h,Z_h)$ pairs, so their length bound is independent of the distance of the matched positions on either clock. With one use of each route the turns on the distinct $D_i$ are independent. To obtain normal generators one may, for example, pair the $n$ potential ports to the $n$ zero ports, close the circuits in the same pairing on $H$, and orient each to read $p_i^{\pm1}$. The only conditions for that closure are noncrossing of the pairing in the two displayed terminal orders. This particular single-use strategy contributes at most exponentially many numerical input matchings: specify $I$, a noncrossing pairing on each of the two clocks, and their origins. On $P$ the zero port and potential port for each $i$ are grouped in the $Bi$ block; on $H$, in the $B$-conjugate of the reverse numerical order, the zero ports occur at the positions $Bi$ and the potential ports at $i$. Therefore the zero-port correspondence is fixed by $I$ and the two pairings recover the potential-port correspondence, hence $B$. Arbitrary multiword paths still have both short routes available.
