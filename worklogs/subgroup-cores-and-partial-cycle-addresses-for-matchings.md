# Recovering a matching from a labelled carrier

Let $t=2m$. Take vertices $v_i$ indexed modulo $t$, oriented edges $v_i\to v_{i+1}$ labelled $a$, and oriented edges $v_i\to v_{\sigma(i)}$ labelled $b$, where $0\le i<m$ and $\sigma$ is a bijection to the last $m$ positions. Denote the resulting labelled graph by $\Gamma_\sigma$. At any vertex the available outgoing oriented letters are $a,a^{-1}$ and exactly one of $b,b^{-1}$. Thus this is a deterministic inverse graph over the two-petal rose. All its vertices have undirected valence three. The $b$-edges here are ordinary directed free-generator edges. A traversal backwards reads $b^{-1}$. The separate construction with involution edges gives an action of the free product of an infinite cyclic and a two-element group. [Private cubic graph](private-copy-of-the-indexed-cubic-matching-graph.md)

Let $H_\sigma\le F(a,b)$ be the group of words read by closed walks at $v_0$. These subgroups have rank $m+1$. The $a$-edges other than the wraparound edge give a spanning path, so the $m+1$ words

$$
a^t,\qquad a^i b a^{-\sigma(i)}\quad(0\le i<m)
$$

form a free basis. Among the $a$-edges, exactly one has a $b$-head as its starting vertex and a $b$-tail as its ending vertex. Its ending vertex is $v_0$. The unbased labelled graph therefore determines the full indexed bijection. The unbased cores distinguish conjugacy classes of these subgroups, including the origin for free. At least $m!-2(m-1)!\ge m!/2$ of them avoid the two possible cycle-adjacent matching edges for $m\ge4$.

## Sufficient material carrier

Extract a finite connected graph $K$ from marked incidences of the output. Each edge has a direction and one of the two labels. Optional epsilon edges may first be contracted if their two endpoints have the same intended image. Assume there is a labelled graph map $p:K\to\Gamma_\sigma$ taking each remaining edge homeomorphically onto an edge with its indicated letter. The map is a construction certificate and need not be provided to the decoder. Choose any vertex $u$ of $K$. Suppose the closed-walk image at $u$ is the whole closed-walk group at $p(u)$. Then folding equally labelled outgoing germs to saturation and removing all degree-one tails recovers $\Gamma_\sigma$, without a root flag or an undo history. It is sufficient, for example, to certify a vertex above $v_0$ with closed lifts of the displayed basis words. Mere coverage of all vertices and edges is insufficient since a spanning traversal can be a tree.

More generally the same matching can be decoded whenever the closed-walk group $J$ at $u$ has **finite index** in the closed-walk group at $p(u)$. Changing $u$ along a carrier path conjugates both groups by the same path word. Form the finite connected covering $Y$ of $\Gamma_\sigma$ corresponding to $J$. It immerses in the rose and each of its vertices still has valence three. The unbased folded, trimmed core of $K$ is $Y$. For completeness, completing any folded graph to a covering of the rose by appending trees gives the based covering for its loop subgroup. Removing hanging trees from that cover gives the unique unbased core. Folding preserves the loop subgroup because paths across an identified equal-letter pair lift up to connecting backtracks of trivial word. The same covering completion from $Y$ has loop subgroup $J$ and core $Y$. Equivalently this is the standard folded core correspondence. [Kapovich and Myasnikov, *Stallings foldings and subgroups of free groups*](https://arxiv.org/abs/math/0202285)

The decoder does not need a covering map from $Y$. Starting at any vertex of $Y$, follow $t$ successive outgoing $a$-steps and record the presence of an outgoing $b$ at each visited vertex. The word is a cyclic shift of $1^m0^m$, by the covering property. This word has least period $t$, so it determines the index of the starting vertex in $\Gamma_\sigma$. The indices at the two ends of every $b$-edge give its matching pair. Every target pair occurs. The case of full subgroup image is the degree-one case. The input value $m$ can be fixed across the counted family or read as the length of a full run of identical availability bits.

## Partial readout with multiple circle or path carriers

A separate relaxation concerns a carrier whose closed-walk image is not known. Suppose material routing gives a graph mapping to $\Gamma_\sigma$ as above and identifies edge-disjoint directed $a$-walks with a specified continuation at their joins. They need not form one connected component. Suppose $s$ of these walks are open and $c$ are closed, with total length $L$. Give one starting index modulo $t$ per walk and propagate by adding one at each step. For a closed walk choose an origin by a fixed rule on any numbered version of the marked output; its starting index absorbs this choice. Every nonempty closed walk has length divisible by $t$, hence $c\le L/t$. If the two endpoints of a marked $b$-edge occur anywhere on indexed walks, that edge gives its true pair, even when its two walks are different. The index guesses cost at most

$$
(s+L/t)\log t
$$

in natural logarithms of multiplicity. The estimate applies equally to a certificate by a connected walk and to one by multiple long fragments. For short fragments it explicitly charges each missing phase. At high-valence junctions the walk continuations must be actual incidence data or have an independently bounded description. A free permutation of all edge germs at a common carrier vertex would invalidate the accounting.

If the carrier reports $q$ distinct pairs, an indexed partial injection extends to at most $(m-q)!$ full bijections. Thus the number of distinct represented outputs with at most $N$ tetrahedra is at least the input count divided by

$$
\exp\!\big(O(N)+(s+L/t)\log t\big)\,(m-q)! ,
$$

provided finitely many marks per tetrahedral incidence suffice to extract the walks, edges and their continuations. For $q\ge\delta m$ with fixed $\delta>0$, $s=o(m)$, $L=O(N)$ and $N=o(m\log m)$, the logarithm of that lower bound is $\Omega_\delta(m\log m)$. On this scale the multiplicity for closed carriers is negligible even if they carry unrelated phase origins. This criterion allows spending the unrecovered matching edges and adding tree-like copies. Constructing spheres on that size scale that satisfy any of these material hypotheses remains open.

Root independently checked the free basis, intrinsic head-to-tail origin, finite-cover core argument and phase decoder. A connected finite covering preserves the b-availability word with least period 2m, even when an a-orbit wraps several times. The partial-readout budget also checks: each closed a-walk uses at least 2m edges, and a linear number of recovered pairs leaves a factorial quotient with logarithm of order m log m. The carrier-map, finite-index and continuation hypotheses must still be supplied by the geometry; they do not follow merely from edge coverage.
