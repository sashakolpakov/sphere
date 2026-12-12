# Lowering the genus of the interface by routing part of a donor matching

Start with the two-order handlebody for a permutation $\pi\in S_g$. Its old vertex ball has two marked attachment disks for each donor handle. Choose corresponding points in the interiors of the two disks. Suppose some $r$ donor pairs can be joined by disjoint proper arcs in a ball with this prescribed triangulated boundary. Let $s$ bound the total number of tetrahedra of that ball with the arcs as a subcomplex, allowing bounded subdivision at the attachment points. The selected pairs and the ball may depend on $\pi$. The arcs may be knotted. [Two-order handlebodies](two-order-words-in-a-linearly-triangulated-handlebody.md)

**Partial routing theorem.** At cost $O(g+s)$ one obtains a marked genus-$(g-r)$ handlebody that still records $\pi$, a complete disk system in it and a graph geometrically dual to those disks. At positive remaining genus it is a new input for the bouquet excursion theorem. At genus zero the surgery gives a sphere, from which a small open ball away from the archive can be removed to give the genus-zero handlebody. The meridians on its new boundary are the edge meridians of a graph on the complementary donors. This construction changes the genus of the actual interface.

## The double and its two graphs

Double $K_\pi$ using the identity on its triangulated boundary. Keep the first copy as constructed. In the second copy replace only its old vertex ball by the routing ball. The replacement is homeomorphic to the old ball relative to its boundary. In the cut-and-band construction of the complete disks $E_i$, their parts in donor and private handles and in the two attaching handles miss the interior of the old vertex ball. Consequently the disk systems still double to disjoint spheres $P_i$. These are the belt spheres of the $g$ four-dimensional 1-handles in $K_\pi\times I$.

Close each selected arc through its donor core in the second copy, to obtain $r$ disjoint circles. For the other $m=g-r$ donors, put an embedded tree in a thin collar in the second vertex ball reaching all their core ends. To keep it disjoint from the selected arcs, insert a product collar on the prescribed sphere, extending the selected tips radially. Remove small disks about those tips from an intermediate sphere in the collar. Its connected remainder has a spanning tree reaching all the unselected attachment sites, after a subdivision of total size $O(g)$. Join the sites to the core ends by short radial segments. The tree and the remaining donor cores form a connected graph $J_2$ of rank $m$ if $m>0$. Its edges outside the tree each meet precisely their own $P_i$ once. In the first vertex ball take radial spokes and the same $m$ donor cores to make a second dual graph $J_1$, disjoint from $J_2$ and from all the surgery circles. All these graphs miss the old surface in the interior of the first chart on which the words are read. The readout uses the marked surface and meridian boundaries and does not require an entire donor meridian disk to survive drilling.

Perform framed surgery on the $r$ circles. Each attaching circle crosses one distinct belt sphere geometrically once and misses all the others. The corresponding four-dimensional 1/2-handle pairs cancel, leaving boundary $X\cong\#_m(S^1\times S^2)$, where $m=0$ gives $S^3$. In the remaining $m$ cases the belt spheres persist and have the same intersections with both graphs. Surgery costs $O(g+s)$ in total. Subdivide disjoint regular neighbourhoods of the circles, choose one parallel framing path through each successive tube and vertex ball, and fill along the framed parallels. The total edge and vertex incidence in these neighbourhoods is linear in the mesh size. The framing can be chosen for this cost because each cancelling attaching circle has just one geometric passage over its handle. [Framing and cancellation](two-order-words-in-a-linearly-triangulated-handlebody.md#a-sufficient-remaining-cap-cost-in-the-actual-sphere)

For $m>0$ drill $J_2$ from $X$ to obtain $Z$. The $m$ surviving spheres punctured by its regular neighbourhood give pairwise disjoint properly embedded disks in $Z$. On the graph neighbourhood these boundary circles are a complete meridian system, since cutting its non-tree edges leaves the tree. Inserting the neighbourhood back into $Z$ kills just these meridians on fundamental groups. They already bound disks in $Z$, so $\pi_1(Z)\cong F_m$. Cutting $Z$ on the punctured spheres leaves a connected manifold with one sphere as boundary, since compression of its boundary at the indicated curves gives a single sphere. Its fundamental group is a free factor of $F_m$ with zero abelianization, hence trivial. The Poincaré theorem and PL Schoenflies identify this cut manifold with a ball. Thus $Z$ is a handlebody with this marked complete disk system. The graph $J_1$ meets the disks exactly once per corresponding donor and misses all others. Drilling $J_1$ gives the claimed transition. A tree connecting the ends of the independent edges is allowed in either graph. Its regular neighbourhood is a ball, and the meridian and cut arguments are identical to those for a single bouquet vertex. The first copy still supplies the two marked words. [Relative handlebody identities and word assembly](complementary-caps-for-marked-turn-graph-cobordisms.md#composing-bouquet-exteriors-with-only-one-initial-pair-of-caps)

## Count at the reduced genus

Let $P_{g,r}(s)$ count permutations admitting such a choice. The new registered boundary is $\partial\nu J_2$ in its actual triangulation, with the meridians just described. Cutting at the meridians gives a sphere with $2m$ spots. A plane map of size $O(g+s)$ and a matching of those spots specify the boundary and its handlebody filling up to an exponential factor. Therefore some single incoming state has at least
$$
 \frac{P_{g,r}(s)}{\exp(O(g+s))\,[2(g-r)-1]!!}
$$
distinct marked excursions. Their cost per letter is $O(g+s)$, and one initial complementary pair of end caps can be reused for arbitrarily long words. For $r=g$ the surgery has already produced the spheres directly. All markings assigning roles to the graphs, meridians and old words use a fixed alphabet. [Single-wall counting and removal of markings](counting-bouquet-excursions-from-a-common-boundary.md)

In particular if $P_{g,r}(s)\ge g!e^{-L_g}$, $r=o(g)$, then
$$
       \frac{r\log g-L_g}{g+s}\longrightarrow\infty
$$
suffices for superexponential sphere growth. On $g!e^{-O(g)}$ permutations, it would suffice to route $\lceil g\log^*g/\log g\rceil$ pairs at linear total cost. This criterion allows disjoint arcs in the three-dimensional vertex ball, with no requirement that their boundary shadows have a linear overlay. The general construction costs $O(g+r\log(r+1))$. It already routes $\lfloor g/\log g\rfloor$ pairs on **every** permutation at linear total cost. At the proposed iterated-log threshold its cost guarantee grows to $O(g\log^*g)$, the same order as the log count gained. [General relative routing bound](euler-pattern-pruning-by-unmarked-ball-replacements.md#a-relative-pairing-ball)

## A direct sphere count with exact completion multiplicities

For counting alone there is a shorter construction. Cap the routing ball itself by a cone on its boundary. Mark the interface sphere, the two directed sets of turns, the private sites, the donor entrance and exit spots, and the $r$ arc components in the ball. All these marks have fixed types. In particular the $m$ unjoined donor pairs are **not** marked. This produces a marked $S^3$ with at most $C(g+s)$ tetrahedra. One can select one witness for each successful $\pi$.

On this marked sphere read the two bijections $R,S$ from donor exits to donor entrances determined by the directed turns. When traversing the private letter, go from its entrance to its marked exit and continue, keeping that location as the word start. The $r$ disjoint arcs specify a partial bijection from entrances to exits. For each word separately follow a turn, then a known donor if present, then the next turn, stopping at the first free entrance. For $m>0$, a closed component at this stage would be a proper closed subword after every completion, which is impossible on a successful input. The walks therefore give two bijections $R',S'$ from the $m$ free exits to the $m$ free entrances. Disjoint path components and bijectivity follow because the intermediate sites have indegree and outdegree one.

Given the marked sphere, name its free sites temporarily in any fixed way. Each completion is a bijection $M$ from free entrances to free exits. Both original words are single tours precisely when $h=R'M$ and $S'M=Dh$ are single $m$-cycles on the entrances, where $D=S'(R')^{-1}$. Thus the number of admissible completions of the literal sites is exactly
$$
  f_m(D)=\#\{h\in S_m:h\text{ and }Dh\text{ are }m\text{-cycles}\}.
$$
The value is invariant under renaming the sites. Each completion yields at most one $\pi$, by numbering donors from the marked start of the first word and reading the second from its own start. A symmetry of the marked sphere can only decrease the number of distinct permutations read this way. For $m=0$ set the fibre bound to one.

Equivalently $D=(Dh)h^{-1}$, so $f_m(D)$ is the classical number of ordered factorizations of $D$ into two full cycles. It vanishes for odd $D$. For every even $D$, putting $u$ equal to the number of sites moved by $D$, Zagier gives
$$
 \frac{2(m-1)!}{u+2}\ \le\ f_m(D)\ \le\
 \min\!\left\{(m-1)!,\frac{2(m-1)!}{u+19/29}\right\}.
$$
The first entry in the minimum just counts all choices of $h$. Thus, among residual permutations which can occur, imposing both tours changes the multiplicity from $(m-1)!$ by at most a polynomial factor, uniformly in its entire cycle profile. [Zagier, inequality (7)](https://people.mpim-bonn.mpg.de/zagier/files/tex/CyclesOfElemsSymmGroups/fulltext.pdf)

For each selected witness write $D_\pi$ for its residual permutation. With absolute constants depending only on the chart conventions,
$$
  \sum_{\pi\ \mathrm{with\ a\ selected\ witness}} \frac{1}{f_m(D_\pi)}
  \ \le\ \sum_{N\le C(g+s)} C_0^N S_N .
$$
Indeed the residual cycle type is read from the decorated output and its fibre has at most $f_m(D)$ inputs. This is a positive sum at the actual sphere size, with no end caps to amortize. For $m\ge1$ its left side is at least $P_{g,r}(s)/(m-1)!$. If this last quantity has unbounded logarithm per $g+s$, the unmarked sphere count has unbounded roots. Sharpening the cycle-profile factor within its exact range can save at most $O(\log(g+1))$ in the log count. The unknown geometric quantity is how many permutations admit short partial routings.

The finite check compares the two full-tour decisions for each candidate donor matching with the two decisions after contraction. It also checks the numerical bounds on the whole fibre. Through six donors it compares 242,939 completions, using cyclic representatives for the second word and every nonempty set of free sites. [Exhaustive permutation check](verify_partial_donor_tour_completions.py)

## Spatial trees can register whole groups at once

The direct count also permits a forest instead of paired arcs. In the vertex ball require disjoint embedded trees reaching the donor sites of groups of sizes $s_1,\ldots,s_j$, with $\sum_i s_i=g$. Each tree meets the boundary precisely at the entrances and exits of its group, and each actual donor has both ends on the same tree. Arbitrary branching within a tree is allowed. Suppose a ball relative to the turn chart, with this forest marked as a subcomplex, has size at most $s$. On capping the ball as above, its marked forest components identify the groups without names, prescribed cyclic orders, or edges connecting different trees. Once one takes a representative of the marked sphere, the unregistered matching has at most $\prod_i s_i!$ possibilities. Indeed the directed turns distinguish the $s_i$ entrances from the $s_i$ exits, and every possible donor pairing is a bijection within each component. Either full-tour test can discard further completions. This argument also permits marking some connected donor groups and treating every terminal outside them as one implicit residual group.

For a family $\mathcal P$ and one such witness for each input, there is accordingly a positive bound
$$
   \sum_{\pi\in\mathcal P}\frac{1}{\prod_i s_i(\pi)!}
          \ \le\ \sum_{N\le C(g+s)}C_0^N S_N .
$$
Writing $p_i=s_i/g$ and $H(p)=\sum_i p_i\log(1/p_i)$, elementary bounds on factorials give $\log(g!)-\sum_i\log(s_i!)=gH(p)+O(g)$ uniformly, including singleton groups. If $|\mathcal P|\ge g!e^{-L_g}$, unbounded $(g\inf_{\pi\in\mathcal P}H(p(\pi))-L_g)/(g+s)$ suffices. Thus it would be enough to spatially connect groups at this net cost, even if none of the partners within any nonsingleton group are individually identifiable. Existence of such forests on a sufficiently large stock remains open.
