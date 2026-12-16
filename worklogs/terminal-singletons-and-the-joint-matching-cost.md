# Terminal singletons and the joint matching cost

Let $P$ be a full cycle on $m$ sites and let $D$ consist of $n\ge2$ disjoint chords, allowing unmatched sites. Write $c=c(PD)$ and $2g=n+1-c$. The parity follows by counting joins and splits along any order of the chords. Take the site graph $\Gamma$, a spanning tree $U$, the complementary $n+1$ names $H$, and the two registered layers $P_H,(PD)_H$ of the [tree projection](projecting-chord-relations-along-a-spanning-tree-of-pins.md). Put $R=\operatorname{supp}((PD)_H)$, the names belonging to nonsingleton terminal words.

## Exact number of optional cycles and a reduced cost

Assume the two chord orders are successful when all words are used, in the relative sense of the tree projection. Cutting the periodic lifetime graph at the initial and terminal layers separates it into its two arms. Within either arm put a vertex at each switch and discard the boundary ends of the lifetimes meeting a registered layer. There are $n$ trivalent switches and $1+c$ boundary ends. The initial full word changes at the first switch. Every subsequent switch is reachable from that switch following the evolution of its incoming cycles, so the internal graph is connected. The same reasoning applies to the other arm when read from its full initial layer. Each internal graph has $(3n-1-c)/2$ edges and cycle rank $g$. Equivalently the unprotected lifetime graph has rank $2g$. Deleting a maximal forest in each arm leaves exactly $2g$ optional cycles whose relations suffice along with the two registered layers.

Every name $i\in H\setminus R$ has a singleton terminal relator. Keep that occurrence and its occurrence at the initial layer. Around its variable cycle, remove all the other occurrences by starting at the singleton and applying the native singleton deletion on either side, stopping at the compulsory initial occurrence. This can be done independently for every such variable; the singleton never disappears and the group stays trivial. Although the ambient column order may change, the two marked layers still give the same permutations on the same names, as required by the matching inverse.

In particular any spanning tree $U$ and maximal forest $F$ of the unprotected lifetime graph give a sphere at column cost
$$
                  B=2(n+1)+\sum_{e\notin A\cup F}|I_e\cap R|,
$$
using the original lifetime site sets $I_e$ and the protected lifetimes $A$. Empty optional words cost zero. Here $R$ depends on $U$ and is a subset of $H$. This is an attainable cost after the additional singleton deletion; the earlier joint minimum was exact within the whole-cycle projection. The resulting native sphere has $10B$ tetrahedra.

## Which terminal cycles can be made singletons?

Form the undirected multigraph $J$ on the $c$ cycles of $PD$. For each chord join the cycles containing its endpoints, with a loop if these are the same. This graph is connected since $PD$ and $D$ together generate a group containing $P$. Its cycle rank is $n-c+1=2g$. Write $\tau(J)$ for the minimum number of vertices one must remove to destroy every cycle, including loops and circuits of length two.

For a set $S$ of terminal cycles, the edges of $\Gamma$ traversed by these cycles are distinct. Their union is obtained from $|S|$ disjoint directed circles by identifying two original site vertices for each chord internal to $S$. The chords are disjoint, so each identification decreases the number of vertices by one. Chords with one endpoint outside $S$ identify no distinct vertices in the union. Its component count is that of $J[S]$ and its cycle rank is
$$
                        |S|+\beta_1(J[S]).
$$
If all cycles in $S$ project to singletons, there is just one omitted site edge on each of their circles. Removing these $|S|$ edges leaves a subgraph of $U$. The rank formula forces $J[S]$ to be a forest.

Conversely, suppose $J[S]$ is a forest. Its lack of loops makes each constituent circle simple apart from the closing vertex, allowing a one-edge loop as a circle. Break each circle by deleting any one edge. The resulting paths, including length-zero paths, intersect as the forest $J[S]$ prescribes. They therefore form a forest in $\Gamma$ and extend to a spanning tree $U$. The broken edge of each circle cannot belong to that tree because its endpoints are already connected by the retained path. Thus each cycle of $S$ projects to a singleton.

It follows that the minimum number of nonsingleton terminal relators is exactly $\tau(J)$. Since the terminal permutation on $n+1$ names has $c$ cycles, the sizes of its nontrivial cycles sum to $2g$ plus their number. Hence
$$
                 \min_U |R|=2g+\tau(J),\qquad \tau(J)\le g.
$$
Here is a direct permutation proof of the last inequality, using the vertex-splitting operation underlying Chapuy's trisection lemma. First erase any unmatched sites; each terminal cycle meets a matched site, and the incidences of $J$ are unchanged. On its $2n$ darts let $\alpha=D$ pair the ends of the edges. Write $\gamma=P$ for the full cycle and $\sigma=\gamma\alpha$ for the cycles at the vertices. Number the darts along $\gamma$. There are $n+1$ positions with $\sigma(i)\le i$. Each pair $i<j$ contributes $j$, and the unique pair with $j=2n$ also contributes $i$. If $g>0$, then $n+1>c(\sigma)$, so some vertex cycle has more than one such descent. Its cyclic order disagrees with that of $\gamma$ on some triple. [Chapuy, trisections and down-steps](https://arxiv.org/abs/1006.5053)

Let $\pi$ cycle those three sites in their $\gamma$-order. Left multiplication by $\pi$ cuts their oppositely ordered $\sigma$-cycle into three, while $\pi\gamma$ remains full. Since $\pi\sigma=(\pi\gamma)\alpha$, the new graph is connected with the same edges and two more vertices. Iterating $g$ times gives a connected graph with $n$ edges and $n+1$ vertices, hence a tree. At most $g$ original vertices have been split. The graph induced on all other original vertices is unchanged inside the final tree and contains no cycle. This proves $\tau(J)\le g$, and hence there is always a choice with at most $3g$ active names. A tree maximizing the number of terminal singletons need not minimize the residual incidence sum.

## A uniform certificate for every matching

Start with the full circle $P$ and no activated chords. If two unactivated chords cross in the current full circle, activate both as one batch. The first splits the circle and the second rejoins it. Reverse the order of these two switches on the other path. One intermediate daughter word on each path kills the corresponding new chord difference modulo the previously killed differences: it traverses exactly one end of its first chord. Either daughter supplies this relation. [Crossed-pair group calculation](registering-one-face-chord-matchings-by-two-cyclic-layers.md)

Stop when the remaining chords are noncrossing in the current full circle. Activating them successively now only splits cycles. All words along this suffix follow from the final layer by reading the splits backwards as joins. Modulo the earlier chord differences, one daughter at each step expresses its new chord difference with exponent $1$ or $-1$, so induction kills every remaining chord difference. If $r$ chords remain on entering this suffix, the final cycle count is $1+r=c$. There were exactly $(n-r)/2=g$ crossed pairs. This proves success for arbitrary $D$, including terminal permutations with more than one cycle.

Choose a site tree realizing $|R|=2g+\tau(J)$. At each of the $2g$ intermediate splits for which a daughter must be retained, the daughters partition the full circle. Choose the daughter with fewer $R$-names. It has at most $\lfloor |R|/2\rfloor$ such names. Project and erase the pinned optional names as above. This gives every matching the absolute column budget
$$
                    B\le 2(n+1)+2g\left\lfloor\frac{2g+\tau(J)}2\right\rfloor .
$$
The bound keeps both complete projected layers and applies their stated decoding multiplicity. It does not estimate the number of matchings whose actual residual cost is smaller than their logarithmic inventory.

## Removing the fixed names even from the registered layers

When $g>0$, choose the same tree and put $s=|R|=2g+\tau(J)\ge3$. After optional pin erasure, each $i\in H\setminus R$ has just two occurrences, its initial occurrence and its terminal singleton. The same deletion at the singleton now erases the initial occurrence too. Its last occurrence is isolated in both occurrence partitions and is its own relator; deleting it removes a generator with its defining singleton and preserves the planar realization. The two surviving registered layers are $P_R=(P_H)_R$ and $F_R=((PD)_H)|_R$. They still meet every remaining variable exactly once per layer. The shorter-daughter construction therefore costs at most
$$
                   2s+2g\lfloor s/2\rfloor
$$
columns independently of $n$.

For decoding, mark these two smaller layers as before. The missing positions on the $P_H$-circle are specified by a binary mask of length $n+1$, with a choice of cyclic alignment. Extend $F_R$ by fixed points there to reconstruct $(P_H,(PD)_H)$. The original matching inverse then applies, with the new mask and alignment absorbed by its $\exp(O(m))$ allowance. This transfer does not assert that adding arbitrary fixed positions creates distinguishable outputs.

The smaller schedules can also be built directly, including for unsynchronized orders. On one projected arm write $V_0=1,\ldots,V_n=K$ for its shortest transposition path, $F=P_H K$ and $L_h=K^{-1}V_h$. The $L_h$ go from the full cycle $K^{-1}$ to the identity by splits only. After first return to $R$, each split is either invisible or still a split, and exactly $s-1$ are visible. Since $F$ fixes every name outside $R$, the first return of the actual snapshot $P_H V_h=F L_h$ is $F_R (L_h)_R$. A word entirely on removed names vanishes. Any other projected word reads the first return cycle with those names deleted. Thus all the shortened words remain available after suppressing repeated stages. Both arms together have $2(s-1)$ switches and their endpoint displacement is full, as the next calculation shows. The projected group is trivial whenever the original one was, since precisely the variables killed by terminal singletons have been set to one. This directly realizes the surviving simultaneous relations in the smaller permutation action.

There is a second, purely algebraic way to encode this reduced pair. Set $F=(PD)_H$ and $K=P_H^{-1}F$, which is full by the tree projection. Since $F$ fixes every omitted name and preserves $R$, the first return of $K$ to $R$ is $K_R=P_R^{-1}F_R$: from $i\in R$ start at $F_R(i)$ and follow $P_H^{-1}$ to the next site of $R$. Thus $K_R$ is full. Number the $s$ sites along $P_R$ from any origin. The resulting single named full cycle $K_R$ records $F_R=P_RK_R$. The [prefix construction](sharing-prefix-relations-for-every-cyclic-order.md) gives a sphere with $O(s\log s)=O(g\log(g+1))$ tetrahedra from this cyclic datum alone. It recovers the datum with polynomial ambiguity (the exceptional fixed size $s=3$ changes the constant). Restoring the original matching still costs at most $\exp(O(m))$ possibilities. This alternative reaches the factorial logarithmic scale; a faster rate still needs cheaper encoding for enough distinct data.

The reduced data retain the leading factorial term. Put $t=c(F_R)$, so $s-t=2g$. In the fixed $P_R$ order the number of possible $F_R$ for given $s,t$ is at most $s!\binom{s-1}{t-1}/t!$. Indeed, list all names and place dividers between the $t$ cycles; every permutation so represented admits at least $t!$ listings. Since $s\le3g$, summing over sizes gives at most $\exp(2g\log g+O(g))$ reduced data. Conversely take $n=2g$ and the [perfect matchings with a single terminal cycle](registering-one-face-chord-matchings-by-two-cyclic-layers.md). Their number is $(4g-1)!!/(2g+1)$, they all have $s=2g+1$, and the original-matching inverse costs $\exp(O(g))$ per reduced datum. Thus at least $\exp(2g\log g-O(g))$ different data actually occur. The counting question after reduction concerns how many of these admit cheap simultaneous relations.

## The mean length needed for a counting gain

For perfect matchings on $2n$ sites, suppose $M$ distinct inputs at the same $n,g>0$ admit successful choices with $2g$ optional words whose average surviving length is at most $a$. Keeping the two projected endpoint layers gives at most $b=2(n+1)+2ga$ columns. The inverse and pigeonholing on size give some $B\le b$ with
$$
       \log S_{10B}\ \ge\ \log M-O(n+B+\log b).
$$
Thus it suffices that $\log M/(n+ga)$ tend to infinity. In particular, for $n=O(g)$ and $M\ge\exp(c_0g\log g)$ with fixed $c_0>0$, **any** mean $a=o(\log g)$ suffices. If $a=O(\log g/h(g))$ with $h(g)\to\infty$ and $h(g)\le\log g$, the logarithmic count per tetrahedron is $\Omega(h(g))$ along the selected sizes. At $n=2g$ the [one-cycle matching inventory](registering-one-face-chord-matchings-by-two-cyclic-layers.md) supplies the required order of magnitude for the total number of successful inputs. No estimate here gives the required mean for that many inputs.
