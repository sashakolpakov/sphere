# Registering chord matchings by two cyclic layers

Fix a full cycle $P$ on $m$ named sites. Let $D$ be a matching, viewed as the product of its disjoint transpositions with other sites fixed, and assume $PD$ is full. The two full layers $P$ and $PD$ record the matching on the $P$-circle. There is no prescribed cyclic order in which its chords must be noncrossing. The construction below gives a factorial family of candidate matchings and identifies a word-length estimate that would transfer its growth rate to unmarked spheres. [Native selective construction](realizing-selected-permutation-cycles-in-the-six-word-action.md)

## The relative presentation and its closure

Take two orders of the chords of $D$. In one order toggle the chords from $1$ to $D$, then return to $1$ by reversing the other order. At stage $S$ the permutation giving the possible relators is $PS$. A relator for a cycle $(i_1,\dots,i_r)$ is the positive word $a_{i_1}\cdots a_{i_r}$. Retain the full initial layer $P$. Its word allows prefix products $q_i$ ending at $i$ in cyclic $P$-order, normalized by setting one of them to $1$. Then $a_{P(i)}=q_i^{-1}q_{P(i)}$ and the other $m-1$ prefixes freely generate the group modulo this word.

With the same cycle $(i_1,\dots,i_r)$ of $PS$, one has $a_{i_{j+1}}=q_{S(i_j)}^{-1}q_{i_{j+1}}$ with indices cyclic. Thus the cycle word is conjugate to
$$
                  \prod_{j=1}^r q_{i_j}q_{S(i_j)}^{-1}.
$$
Untoggled sites give identity factors. Choose an orientation $(x,y)$ on each chord $e$ and write $z_e=q_xq_y^{-1}$. A toggled chord contributes $z_e$ at $x$ and $z_e^{-1}$ at $y$. These chord differences form part of a free basis of the prefix group: the chord edges are disjoint, so for each pair one may retain one old prefix and replace the other by the difference. If the normalized prefix lies in a pair, that pair contributes its difference alone. Consequently the relative test is a presentation on one abstract generator per chord. It suffices that the selected snapshots force all these generators to be trivial. The literal cost of selecting this cycle is still $r$, even when most of its displayed factors disappear.

To close the test, contract each chord in the cyclic graph of $P$, keeping individual unmatched sites as single vertices. The result is connected and has $c(D)$ vertices. Pick $c(D)-1$ consecutive-site edges $(i,P(i))$ forming a spanning tree after contraction. For each such transposition $t$ append an excursion $1,t,1$. At its midpoint select its singleton daughter with word $a_{P(i)}$. This equates $q_i$ to $q_{P(i)}$. Together with $z_e=1$ for every chord, the tree equates all prefixes, so the full presentation is trivial. The total transposition length is $2|D|+2(c(D)-1)=2(m-1)$, and the chords and tree swaps jointly act transitively. Hence the native six-word action supplies an unmarked sphere with $10B$ tetrahedra when $B$ literal occurrences were retained.

Retain the full $PD$ layer as well for decoding. If $L$ counts the other selected occurrences along the two chord orders, the total is exactly
$$
                           B=2m+c(D)-1+L.
$$
From an unmarked output there are at most $48B$ readings of the numbered native pair. Mark the two disjoint full layers in at most $3^B$ ways. Each variable cycle in the occurrence permutation meets each layer once, identifying their names. The two marked permutations read $P$ and $PD$ on this common set. Their quotient recovers $D$, and choosing the origin of the prescribed $P$ identifies the given names up to at most $m$ rotations. Thus $M_B$ distinct named matchings with successful selections at the same $B$ give
$$
                         S_{10B}\ge \frac{M_B}{48Bm\,3^B}.
$$

## Successful orders for every perfect matching with one final cycle

Take $m=4g$ and any perfect matching $D$ with $PD$ full. Start with $E=1$ and the full circle $PE$. If any chords remain, two of them cross in the current cyclic order. Otherwise all remaining chords are noncrossing: toggling any of them splits a circle and leaves both endpoints of every remaining chord in one daughter, so toggling them all would give more than one cycle. This contradicts the hypothesis on $PD$. Select a crossing pair $e,f$ and replace $E$ by $Eef$. Toggling $e$ first splits the circle, then $f$ joins the daughters because its endpoints alternate with those of $e$. Thus $PEef$ stays full. After $g$ rounds the construction reaches $D$.

Within each round put $e$ first on one path and $f$ first on the other. Retain one daughter of each first toggle. Inductively all previously used chord differences are already trivial. The chosen daughter after toggling $e$ contains exactly one of its endpoints, so its projected word reduces to $z_e^{\pm1}$. The other path likewise forces $z_f=1$. This proves the relative test in the group for every history. Taking the shorter literal daughter in each case gives $L$ equal to the sum of the two shorter cyclic distances in the current $PE$ over all rounds. Other successful orders and selections for the same $D$ can be used in the transfer inequality as well. [Two-path group proof](two-adaptive-geodesics-certify-every-permutation.md)

## How many matchings have one final cycle?

An elementary lower bound follows by running the construction forwards without specifying $D$. At every stage pick any four unused sites; exactly one pairing crosses in their current order. The number of ordered histories of four-site choices is $(4g)!/24^g$. For a fixed final matching on its $2g$ chords, a history partitions those chords into an ordered list of $g$ unordered pairs. There are at most $(2g)!/2^g$ such lists. The number of distinct candidate matchings is therefore at least
$$
                           \frac{(4g)!}{12^g(2g)!}.
$$
The classical Walsh–Lehman count is $(4g-1)!!/(2g+1)$. [Formula and attribution in Krasko, introduction](https://arxiv.org/pdf/1709.00796#page=2)

To derive it in the permutation model, let $H$ be the complex standard representation of $S_m$ and $D$ a uniformly random perfect matching. For any permutation $R$, $\det(1-R|_H)$ is $m$ if $R$ is full and zero otherwise, by its cycle eigenvalues. Write $\chi_r$ for the character of $\bigwedge^r H$. These exterior powers are the irreducible hook representations of dimension $\binom{m-1}{r}$. [Fulton and Harris, §3.2](https://mat.uab.cat/~pitsch/ReadingSeminar/Fulton-Harris.pdf#page=46)

The class average of $\bigwedge^r D$ thus acts by the scalar $\chi_r(D)/\binom{m-1}{r}$. Also $\chi_r(P)=(-1)^r$, since $P$ is a full cycle. Expanding the determinant and taking expectations gives
$$
        \Pr(PD\text{ full})=\frac1m\sum_{r=0}^{m-1}
                                  \frac{\chi_r(D)}{\binom{m-1}{r}}.
$$
The generating polynomial $\sum_r\chi_r(D)x^r=\det(1+xD|_H)$ is $(1-x^2)^{m/2}/(1+x)$. Use $1/[m\binom{m-1}{r}]=\int_0^1t^r(1-t)^{m-1-r}\,dt$ and substitute $x=t/(1-t)$ in this polynomial. The resulting probability is $\int_0^1(1-2t)^{m/2}\,dt=1/(2g+1)$ for $m=4g$. There are $(4g-1)!!$ perfect matchings in all, yielding the count.

Its logarithm is $2g\log g+O(g)$. The displayed construction bounds each of its $2g$ shorter distances by $m/2$, which gives only a quadratic uniform bound for $L$. A family of $\exp(\Omega(g\log g))$ distinct matchings with $L=o(g\log g)$ would give superexponential sphere growth by the transfer inequality and pigeonholing on $B$. More generally it suffices that a family's logarithmic size dominate $m+L$ by a factor tending to infinity.

The target can hold far out in the lower tail. Write $B^*(D)$ for the least protected length over successful pairs of chord orders and the stated closure. Under the uniform distribution on the perfect matchings with $PD$ full, it would suffice, for fixed $0<\epsilon<1/2$ and unbounded $m$, to have
$$
    \Pr\!\left(B^*(D)\le \frac{m\log m}{\log^*m}\right)
       \ \ge\ \exp\!\left[-(1/2-\epsilon)m\log m\right].
$$
Indeed the exact count leaves at least $\exp(\epsilon m\log m-O(m))$ eligible named matchings. Pigeonholing on $B$ and taking logarithms in the unmarked bound then gives $\log S_{10B}/(10B)=\Omega(\log^*m)$ along the resulting subsequence. This estimate is conditional on the displayed lower-tail inequality.

Reordering the toggles can change even the minimum cost after optimizing all retained words. The [lifetime-graph proof](minimum-retained-length-from-the-cycle-lifetime-graph.md#simultaneous-savings-on-factorially-many-matchings) gives a quadratic difference on a family with the same leading logarithmic count.
