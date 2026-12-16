# Minimum retained length along a successful transposition schedule

Fix a permutation $T$ of $m\ge 2$ names. Let $V_0,\ldots,V_{L-1}$ be a periodic list with $V_L=V_0$, where $V_{h+1}=V_h t_h$ for transpositions $t_h$. Assume $L=2m-2$ and the graph of the pairs $t_h$ on the names is connected. Write $P_h=TV_h$. A cycle of $P_h$ supplies the positive word in its cyclically ordered names. Let $Q$ be the group on the $m$ names with all these words as relators.

If $Q$ has finite abelianization, there is an exact formula for the least total literal length of words from these snapshots that still present $Q$. In particular it applies to a path pair that certifies the trivial group. It also accounts for the cost of retaining both full snapshots used to recover the input. [Adaptive path construction](two-adaptive-geodesics-certify-every-permutation.md) · [Realization at total retained length](realizing-selected-permutation-cycles-in-the-six-word-action.md)

## Graph and group

Make one vertex for each switch $P_h\longrightarrow P_{h+1}$. Other than the cycles involved in a switch, every cycle continues unchanged across it. A maximal run of this continuation is one *lifetime*. Direct an edge from the switch creating a lifetime to the switch consuming it, following time periodically. A cycle that disappears and is recreated later starts a new lifetime. Set $w_e$ equal to the number of names in the cycle on edge $e$.

Every name belongs to a switching pair somewhere, so every lifetime has endpoints. A fixed name traces a connected closed walk in this graph as time runs around the schedule. The walks for the two names of each switching pair meet at its switch. Connectivity on the names therefore gives a connected multigraph $G$. Each switch joins two cycles into one or splits one into two, hence $G$ has $2m-2$ trivalent vertices, $3m-3$ edges and cycle rank $m$.

At a switch, the longer cyclic word is a concatenation of cyclic representatives of the two shorter ones. For example, a split by $(i\,j)$ in one cycle gives its two complementary intervals $(i,j]$ and $(j,i]$. Thus imposing any two incident words implies the third in normal closure. **Deleting one occurrence per lifetime except for a single representative, and then omitting any forest of lifetimes, preserves the full group.** For the forest assertion start with a leaf of the omitted forest. The other two incident words are already implied, so the missing word is implied as well. Remove this edge from the omitted forest and repeat.

Conversely suppose that $Q$ has finite abelianization. Let $A$ be the matrix with one row per lifetime and one column per name, with entry one if that name occurs and zero otherwise. The row rank over $\mathbb Q$ is $m$. Use the time orientation to form the vertex-edge incidence matrix $\partial$ of $G$. The exponent vectors are conserved at each switch, giving $\partial A=0$. Connectivity gives $\operatorname{rank}\partial=2m-3$. Since $G$ has $3m-3$ edges, this is exactly the dimension of the space of row dependencies of $A$. Every rational dependency is therefore a linear combination of the vertex equations.

Write $D$ for a set of omitted lifetimes. The remaining rows of $A$ still span $\mathbb Q^m$ precisely when every assignment of coefficients on $D$ extends to a dependency of $A$. Indeed this is equivalent to expressing each omitted row in terms of the remaining rows. By the preceding paragraph the extension condition means that $\partial$ restricted to the columns in $D$ has column rank $|D|$. Columns of a graph incidence matrix are independent precisely on forests. Thus omitting a set containing a graph cycle leaves positive rational abelianization. Together with leaf elimination, this proves that preserving $Q$ is equivalent to omitting a forest.

## Exact integral and mandatory snapshots

For any graph $J$ here, include all the vertices, count parallel edges separately, and put $\beta(J)=|E(J)|-|V(J)|+c(J)$, where $c$ includes isolated vertices. Write $J_{\ge q}$ for the graph keeping edges of weight at least $q$. With no compulsory snapshot, the minimum cost is
$$
 B_{\rm free}
   =\sum_{e\in G} w_e-\max_{F\text{ spanning tree of }G}\sum_{e\in F} w_e
   =\sum_{q=1}^m\beta(G_{\ge q}).
$$
For the second equality build a maximum-weight forest by considering edges in decreasing weight order. At each threshold its selected edges span every component of $G_{\ge q}$. The other edges above that threshold number precisely $\beta(G_{\ge q})$. Summing over integer thresholds counts each retained edge by its weight.

Now prescribe two distinct snapshot layers, for instance $V_0=1$ and $V_{m-1}=K$ with $K$ a fixed full cycle. Retaining each whole layer costs $m$ physical occurrences. Let $H$ consist of all lifetimes present at either layer. A lifetime present at both is paid twice in the layers and needs no other occurrence. The remaining lifetimes can each be represented at any one of their layers. The omitted forest must avoid $H$. Applying the same maximum-forest argument just to $G\setminus H$ gives
$$
 \boxed{\displaystyle B_{\rm protected}
    =2m+\sum_{q=1}^m\beta\big((G\setminus H)_{\ge q}\big).}
$$
This is a minimum for the given schedule, input, and compulsory layers. It uses the original positive word lengths. No substitutions or hypothetical relations enter the cost. The finite abelianization hypothesis is essential to the necessity argument. To produce a sphere one still needs triviality of the full nonabelian presentation, which the adaptive construction supplies for its path pairs.

For the specific two paths built out of synchronized two-switch batches in the adaptive proof, the formula also proves optimality of its stated cost. At the intermediate split on each path, both daughters last exactly until the next switch, which rejoins them. They are two parallel edges outside $H$, so a forest can omit at most one of them. These pairs have disjoint edge sets. Paying for at least the shorter daughter in each pair, and for both compulsory layers, gives exactly the cost achieved by the explicit certificate. Optimizing the choice of words on those same paths therefore gives the same value. Other path pairs may have different lifetime graphs.

## A counting criterion for the lower bound

The two protected snapshots allow paths to be chosen separately for every $T$. If $M$ inputs admit successful schedules with protected cost at most $b$, then for some $B\le b$ at least $M/\lfloor b\rfloor$ inputs have the same cost. At that size the unmarked count satisfies
$$
 S_{10B}\ \ge\ \frac{M}{\lfloor b\rfloor\,48Bm\,3^B}.
$$

For example, it suffices to find $\exp(c m\log m)$ inputs, for fixed $c>0$ and unbounded $m$, with successful schedules for which the unprotected edges of weight $>w(m)$ form a forest, for some $w=o(\log m)$. Indeed every higher threshold then has zero cycle rank and every lower one has rank at most $m$. Hence $B\le 2m+mw$. More generally the heavy edges may contain cycles so long as their total contribution to the displayed integral keeps $B=o(m\log m)$. For thinner families the same pigeonhole argument applies whenever $\log M/b$ tends to infinity. The universal existence of a successful path pair does not give this estimate on its cost.

There is also a one-sided test using only the splits. The graph $G\setminus H$ is acyclic as a directed graph. Cutting time at a compulsory layer orders its switches linearly, since no surviving lifetime crosses the cut. Every threshold subgraph inherits this order. Each weakly connected component has a sink, and every vertex has outdegree at most two. Thus in each such component the cycle rank is the number of vertices of outdegree two minus the number of sinks plus one. In particular it is at most the number of splits with two surviving daughters at that threshold. Summing in $q$ bounds $B_{\rm protected}-2m$ by the sum of the shorter daughter lengths over all splits. Reversing time gives the same bound using joins instead. There are exactly $m-1$ splits. If every split except at most $u$ has a daughter of length at most $w$, then
$$
 B_{\rm protected}\le 2m+(m-1)w+u\lfloor m/2\rfloor.
$$
Consequently a factorial-size family with successful schedules and $u+w=o(\log m)$ would suffice, however long the surviving parent cycles become. This condition concerns the distribution of switches on successful schedules, which remains to be bounded.

The [verifier](verify_adaptive_cycle_certificates.py) checks the two-layer formula against an exhaustive search over actual retained words on small schedules. Its lower test uses mod-two rank, and the minimizers are checked in the group by Tietze elimination.

## Sliding a join past a split lowers or preserves the minimum

Suppose two consecutive switches are disjoint transpositions $t,s$. Starting from $P$, the switch $t$ joins cycles $A,B$. On the original $P$, both names of $s$ lie in $A$. Hence $s$ splits $A$ into $A_1,A_2$, with $A_2$ containing the name of $t$ in $A$. Write $u=|A_1|$, $v=|A_2|$, $a=u+v$, and $b=|B|$. The same endpoint $Pts=Pst$ has cycles $A_1$ and a cycle joining $A_2$ to $B$. Other cycles continue unchanged.

The two orders give the same full group. The intermediate word for the join in the original order follows from the initial words for $A,B$. In the new order $W(A_1)$ occurs at the common endpoint; $W(A)$ and $W(A_1)$ imply $W(A_2)$ by the split relation. This accounts for every intermediate word using only common layers. Disjointness makes the endpoint permutations equal, so all switches outside this window are valid as written.

Assume there is no compulsory layer inside the changed window. The lifetime diagrams have the same four exterior arms, including their cyclic words, weights and protection status. Any protected exterior arm is deleted in both threshold graphs. The internal edge is unprotected in both diagrams. Its weight changes from $a+b$ in the join-first order to $v$ in the split-first order. In the join-first diagram the two incoming arms share a vertex and the two outgoing arms share a vertex. In the split-first diagram the arms $A,A_1$ share a vertex, as do $B$ and the outgoing cycle of weight $v+b$.

At a threshold $q\le v$ the internal edge connects the two local vertices in either order. The local graph is a tree connecting the same surviving arms, so the two global cycle ranks agree. If $v<q\le a+b$, the old local tree still connects every surviving arm. In the new local forest the two vertices are separate. This can only decrease the global cycle rank: contract the old internal tree to a vertex and obtain the new attachment by splitting that vertex in two. Splitting a vertex lowers cycle rank by one if its two new vertices remain externally connected and otherwise leaves the rank unchanged. At $q>a+b$ none of the four arms or the internal edge survives. Summing these comparisons proves that the split-first minimum never exceeds the join-first minimum.

A strict saving follows if $A$ and $B$ were the two daughters of the immediately preceding split and both daughter lifetimes are unprotected. For each integer $\max(u,v)<q\le\min(a,b)$ both incoming arms survive and meet at that preceding switch. They attach to different split-first vertices, so these vertices are externally connected and the cycle rank drops by one. The cost saving is at least
$$
                     \max\{0,\min(a,b)-\max(u,v)\}.
$$
The estimate pays for these thresholds even if other heavy cycles elsewhere in the schedule remain. It permits moving several joins past splits one valid slide at a time while retaining the group certificate.

## Simultaneous savings on factorially many matchings

Use the [matching construction with two protected cyclic layers](registering-one-face-chord-matchings-by-two-cyclic-layers.md), on $m=4g$ sites. There are at least $\exp((m/2)\log m-O(m))$ distinct named matchings that admit **two successful schedules whose minimum protected lengths differ by $\Omega(m^2)$**. This is a saving against the first schedule on the same input. The resulting absolute upper bound on the cost is still $O(m^2)$.

Put $r=\lfloor m/10000\rfloor$. Start each of the first $r$ blocks of two rounds on its current full circle, taking the numerical site $1$ as origin. Use positions counted as fractions of its length. Select chords $t,q,s$ with one unused endpoint in each indicated interval of radius $1/256$ about the indicated center, interpreting the intervals cyclically:

| Chord | Centers of the two intervals |
| --- | --- |
| $t$ | $1/32,\ 17/32$ |
| $q$ | $9/32,\ 25/32$ |
| $s$ | $3/32,\ 11/32$ |

Throughout these blocks at most $8r$ old sites have been used. Every indicated interval has at least a constant times $m$ available sites for sufficiently large $m$. The four ends of $t,q$ alternate, so $t$ splits and $q$ rejoins. Before $q$, both ends of $s$ lie in the same daughter $A$ of $t$, the arc from the first $t$-site to the second. With the notation of the slide lemma both $a,b$ differ from $m/2$ by at most $m/128+2$, and both $u,v$ from $m/4$ by at most $m/64+4$. In the full circle after $t,q$, the two arcs cut by $s$ have lengths $u$ and $v+b$. Each has a constant times $m$ unused interior sites. Choose a fourth chord $z$ with one such site in each arc, so that $s,z$ alternate on this full circle. Both rounds are therefore valid crossed pairs.

Use the order $t,q,s,z$ on one path and $q,t,z,s$ on the other. At the end of this block both reach the same full circle. Complete the remaining rounds by choosing any four available sites each time and taking the crossing pairing in the current circle. There are at least $(c m^8)^r (m-8r)!/24^{g-2r}$ histories for an absolute $c>0$. In the unrestricted rounds fix one deterministic order for the two chords. The ordered list of all $2g$ chords determines the history, so each final matching accounts for at most $(2g)!$ histories. As $m^{8r}(m-8r)!\ge m!$, the logarithm of the number of outputs is at least $(m/2)\log m-O(m)$ before forgetting the site names.

The two original paths force every chord difference to vanish. Append the same consecutive-site excursions in both schedules to obtain the trivial full group and protect the two layers recording the matching. On the first path commute $q$ past $s$ in each of the $r$ indicated blocks. The daughters of $t$ are interior lifetimes, so neither meets a protected layer. Each slide saves at least $m/8$ in the exact minimum for all sufficiently large $m$. The windows are disjoint and have the same endpoint permutations after reordering, so the strict comparison applies successively to the full schedule. The revised schedule for the same matching still presents the trivial group. This proves the claimed total saving.
