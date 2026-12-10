# An exact matching model for the iterated pinned actions

Every perfect matching on $2m$ ordered positions gives a distinct rooted, three-coloured cubic graph on $2(2m+1)$ vertices whose three pairs of colours are Hamiltonian. The images are exactly the graphs obtained by iterating the [pinned two-site insertion](pinned-edge-two-site-extensions-of-three-full-returns.md) from one letter. The correspondence preserves the minimum size of a triangulated sphere hosting the record, in both directions, up to a universal constant factor and an additive $O(m)$. A size bound holding for any fraction of one population transfers to at least that fraction of the other.

## Reading and recovering the matching

Fix the first position and the reading direction. Call the earlier endpoint of each pair its opening. Label the openings in order $d_m,d_{m-1},\ldots,d_1$ and label the partner of $d_i$ by $a_i$. If the resulting word is $v$, use the two permutations
$$
  \gamma=(0,a_m,d_m,\ldots,a_1,d_1),\qquad b=(0,v).
$$
The graph has edges from $B_x$ to $A_x,A_{\gamma x},A_{b x}$, in three specified colours. Its root is the site $0$.

Deleting the pair containing the first position deletes $d_m,a_m$. On the numerical circle this removes the first two sites after the root. On the data circle it removes the first site after the root and its partner wherever that partner occurs. Reversing the deletion inserts $d_m$ after the root and puts $a_m$ in any of the $2m-1$ gaps of the previous rooted data cycle. In the root gap their order is $d_m,a_m$. This is the pinned insertion at every step, so both $b$ and $\gamma^{-1}b$ are full cycles. Conversely, follow $b$ from $0$ and pair the positions occupied by $a_i,d_i$. The numerical circle identifies every pair and its index from the root. This recovers all $(2m-1)!!$ matchings, including the one matching at $m=0$.

Equivalently the words $v$ are the linear extensions of the relations $d_m<\cdots<d_1$ and $d_i<a_i$. The full matching can therefore be read from the final action even when the chronology of its construction has been discarded.

## Building the two material circles

Let $H(M)$ be the least tetrahedron count of a sphere containing a subdivided circle with the rooted positions in order and pairwise disjoint chord interiors realizing the matching. Let $P(M)$ be the analogous minimum for the cubic graph just defined. In both cases the graph is an embedded subdivided subcomplex. Knotting is free to vary. There is an absolute $K$ such that
$$
   H(M)\le P(M)\le K(H(M)+m+1).
$$

For the forward construction put the root in the gap preceding the first position. Keep the original circle as the data route. A second track follows the rim in the same direction. Just before each opening $d_i$, this track visits its partner $a_i$ by going out along its chord and returning on a parallel strand. The numerical route in the sector from one opening to the next thus reaches $a_i$ before $d_i$. At the physical location of a closing endpoint, the ordinary passage of the second rim track bypasses that endpoint. Its numerical visit comes from the chord excursion. The resulting numerical visits are exactly $0,a_m,d_m,\ldots,a_1,d_1$.

At each site use a small ball with two vertices $A_x,B_x$ joined by the identity edge. The incoming data and numerical passages end at $A_x$, and the outgoing passages start at $B_x$. Any transit strand bypasses this pair inside the ball. There are boundedly many feet and finitely many local connection types. Each can be fixed in a three-ball by disjoint polygonal arcs and a relative triangulation. On every old rim segment there are two longitudinal tracks, and on each chord there are two. In a regular neighbourhood of the original graph these are bounded-width edge tubes and vertex patches. At a high-valence vertex of the ambient mesh one can route the bounded number of passages in a collar of its meshed link at cost linear in the link size. For instance, draw one connecting path per separate collar level and use private foot disks for changing levels. Across the mesh the sum of vertex-link and edge-star sizes is linear in the number of tetrahedra. This bounds the size of the cubic host including its ambient triangulation.

For the reverse construction take the identity-and-data Hamilton circle. On it retain $B_{a_i}$ and $A_{d_i}$ for every $i$, and keep the numerical edge $B_{a_i}A_{d_i}$ as their chord. These chords already have disjoint interiors and distinct endpoints. Along the oriented circle they give the word $v$. All unselected circle sites, including the root site, can remain as subdivision vertices. Start the reading immediately after $0$. This gives the original matching in the supplied host. With registered ball tangles as inputs or outputs, opening the marked rim path and taking its regular neighbourhood gives the same comparison at linear cost. [Material sphere/ball conversion](local-adjacent-pair-normalization-and-permutation-fibres.md)

In particular, write $F_m(s)$ for the fraction of rooted matchings with $H(M)\le s$, and $Q_m(s)$ for the fraction of the iterated pinned actions with $P(M)\le s$. Then
$$
 Q_m(s)\le F_m(s)\le Q_m(K(s+m+1)).
$$
These fractions refer to the iterated family, a subset of the single-step fibre $b(0)=2$ for $m\ge1$. Inside the full three-return population at $L=2m+1$, the iterated family occupies exactly $(m+1)/(2^m m!)$, by dividing its double factorial count by $2(L-1)!/(L+1)$. Multiplying this exact weight by $F_m(s)$ lower-bounds the fraction of the full population with host size at most $K(s+m+1)$.

At degrees $2m+1\ge5$ coprime to three, a three-site marker gives distinct unbased named actions generating the symmetric group, hence distinct conjugacy classes of point stabilizers. The geometric estimates also cover the other degrees. When $2m+1\ge5$ is divisible by three, append one pinned pair in the root gap before tagging. That extension adds an adjacent matched pair at the start of the matching word and costs $O(H(M)+m+1)$ via the same construction. [Symmetric monodromy and recovery of the root](three-full-returns-at-nearly-the-original-schreier-degree.md#a-three-site-marker-for-full-symmetric-monodromy)

## A sector with one arbitrary permutation

If opening positions are forgotten, the remaining $a$-letters give a linear permutation $w=(w_1,\ldots,w_m)$. Every such word has a representative with all the openings first. At step $i\ge2$ these representatives arise by choosing the insertion gap of $a_i$ just after $d_1$ or after a previous $a_j$. This gives exactly $m!$ representatives at degree $2m+1$, a fraction $2^m/\binom{2m}{m}$ of the pinned family. In the original matching these are two consecutive banks with arbitrary pairing.

The exact multiplicity of $w$ in the whole family is the number of weakly increasing sequences $k_1,\ldots,k_m\le m$ with
$$
 k_j\ge \max_{h\le j}(m+1-w_h).
$$
Here $k_j$ is the number of openings preceding $a_{w_j}$. Each admissible sequence prescribes one interleaving. The minimum multiplicity is one, attained whenever $w_1=1$. The maximum is the Catalan number $\binom{2m}{m}/(m+1)$, attained by $w=(m,\ldots,1)$. Indeed the displayed lower bounds always exceed or equal $j$, and in the decreasing word they are exactly $j$. For this word the interleavings are precisely the paths with at least as many openings as closings at every prefix.

## What cost would prove the sphere bound

Generate the matching by a uniform choice in each successive pinned insertion. Every terminal matching then has the same probability. If a material implementation of the whole history has mean terminal size $o(m\log m)$, Markov's inequality puts at least half of the $(2m-1)!!$ outputs in hosts of that order. The connected marked-handlebody inverse then transfers their $m\log m-O(m)$ logarithmic count to unlabelled sphere triangulations, up to linear loss in $m$ and a logarithmic size term. [Unmarked counting estimate](three-full-returns-at-nearly-the-original-schreier-degree.md#the-fraction-needed-for-a-sphere-lower-bound)

In the matching model the insertion creates a new first endpoint and joins it to one chosen gap of the old data rim. A ball tangle with ordered rim permits a concrete additive implementation when a disjoint exterior access tube is supplied. Use bounded prepared ports at the two gap interiors. If a meshed corridor joins them, including its attachments and the relative refinement at both ports, carry one new strand along the corridor and install the two new endpoints. The increment is bounded by a constant times one plus the actual relative mesh cost. This construction needs an access estimate over repeated insertions. A bounded root window in the tetrahedron face-dual graph reaches at most exponentially many tetrahedra in path length, so ordinary face-dual routing to distinct bounded ports already has logarithmic mean distance. The two-sided host comparison proves that restricting to three full returns introduces no counting loss here. A sublogarithmic mean cost per insertion, or a sufficiently large family with comparably cheap terminal hosts, remains open.

## Finite verification

The verifier enumerates the matchings and independently constructs the pinned actions by insertion. All 146,599 matchings for one through seven pairs pass the full-return test and round trip. For seven pairs the 135,135 actions project onto all 5,040 permutations, with multiplicities ranging from 1 to 429. The program compares every multiplicity to a separate count of admissible interleavings. [Verifier](verify_matching_to_iterated_pinned_returns.py) · [Results](matching-to-iterated-pinned-returns-verification.json)

Independent row and column permutations give a complementary product rule for registered two-bank matchings. It has an additive shell cost, an exact inverse, and a weighted-count criterion for superexponential sphere growth. [Rectangular products and sparse switches](rectangular-permutation-products-in-sphere-tangles.md)
