# Four compatible binary states in one imprimitive action

Let $G$ be the directed graph of an alternating-path transporter on $p=2k+1$ darts. A dart $i$ goes from $[i]$ to $[\pi i]$, where brackets denote the containing orbit of the specified involution $a$. A binary state $m$ chooses the transition $i\mapsto m\pi i$, with $m$ a submatching of $a$. Give each vertex $v$ one generator $X_v$ and read the starting vertex along each circuit. Write $W(m)$ for this family of positive cycle words. The two transitions at a bivalent vertex differ by a swap. [Transporter and its directed graph](three-role-transporters-and-incomparable-permutation-states.md)

Take four specified states $m_1,m_2,m_3,m_4$. Suppose that, after one global reordering of the four states, none of their local bit patterns equals $0110$ or $1001$. There is a single native imprimitive table with **$24p$ tetrahedra** whose exact sphere criterion is

$$
 \left\langle (X_v)_{v\in G}\ \middle|\ W(m_1),W(m_2),W(m_3),W(m_4)\right\rangle=1.\tag{1}
$$

This first hypothesis holds when at least one of the three partitions of four state indices into two pairs is absent as a local equality pattern. The states may have full support and may be chosen separately for each transporter. In particular the four corners $1,b,c,bc$ for disjoint submatchings $b,c$ satisfy the hypothesis. They need only one table, including when neither of the middle states contains the other. The component criterion below also proves (1) for some quadruples exhibiting all three partitions.

## One triangle per original dart

For each original dart $e:x\to y$, keep $e$ and adjoin its own private vertex $z_e$ and the two darts $y\to z_e\to x$. The new graph $H$ has $3p$ darts and $(3p+1)/2$ vertices, with equal in- and out-degrees. On the doubled in/out vertex set, the bipartite incidence graph of the original darts was the alternating path: its two vertex classes are the cycles of $a$ and $\pi^{-1}a^{-1}\pi$. In the enlarged graph the outgoing half of $z_e$ is a leaf attached to the incoming half of $x$, and its incoming half is a leaf attached to the outgoing half of $y$. Consequently the new incidence graph is still a tree, including for original loops.

Let $P$ send each dart to the next one in its directed triangle. Its state words are $X_xX_yZ_e$, so eliminating every $Z_e$ gives $Z_e=X_y^{-1}X_x^{-1}$. Each reversed two-step path from $y$ to $x$ then reads $X_yZ_e=X_x^{-1}$. In a directed circuit entirely following reversed paths the result is the inverse of the corresponding word on forward darts.

For the first alternative state follow $m_1$ on the forward copy of $G$ and follow $m_2$ backwards on the subdivided reversed copy. For the second alternative follow $m_3$ forwards and $m_4$ backwards. Their two state permutations have the form $bP,cP$, because they differ from $P$ by permutations of the outgoing ports at their common target vertex. The alternative pairings at each $z_e$ are forced. The resulting two sets of directed circuits supply precisely the four families in (1) after using the triangle relations.

## Choosing the local cyclic orders

At an original bivalent vertex name the two forward outgoing ports $O_0,O_1$, and name the two outgoing reverse ports $I_0,I_1$ by their corresponding original incoming darts. Choose subscripts so that the old unswapped transition sent incoming dart $I_i$ to outgoing dart $O_i$. The triangular base pairing sends arrival along original input $I_i$ to reverse port $I_i$ and arrival along the subdivided reverse of $O_i$ to forward port $O_i$.

An alternative with forward bit $u$ and reverse bit $v$ changes the outgoing ports by

$$
 I_i\mapsto O_{i\oplus u},\qquad O_i\mapsto I_{i\oplus v}.
$$

For $u=v$ this is one of the two perfect matchings between the $I$ and $O$ ports. For $u\ne v$ it is a full alternating four-cycle, with the two choices inverse to one another. Either matching is noncrossing in the cyclic order of either alternating four-cycle: its edges are opposite sides of the alternating square. A full four-cycle can only be a geodesic prefix of itself. Hence the two alternative local permutations have a common cyclic order in which both are geodesic prefixes exactly when they are not opposite four-cycles. The two excluded bit patterns are precisely $0110,1001$. At the original degree-one vertex there are two expanded ports, with both alternatives given by the same swap.

Let $A$ be the product over all expanded vertices of the inverses of these chosen cyclic orders on outgoing darts. Then $b,c$ are independent geodesic prefixes of $A^{-1}$, and $|A|=3p-(3p+1)/2=(3p-1)/2$. Put $S=P^{-1}A^{-1}P$. The cycles of $A$ are the outgoing ports, and the cycles of $S$ are the incoming darts at a common vertex. Their incidence graph is exactly the tree proved above, so $\langle A,S\rangle$ is transitive. Apply the [four-role native construction](two-incomparable-states-in-one-four-role-sphere-table.md) to $(A,P,b,c)$ on $3p$ fibre letters. The three native families are the triangle cycles of $P$ and the two alternatives. Conjugating between $bP$ and $Pb$, and between $cP$ and $Pc$, preserves the name of every generator since it is the orbit of $A$. This proves (1).

## Independent lane choices on circuit components

Fix a pairing of the four states into $(1,2)$ and $(3,4)$. Write $P_j=m_j\pi$ for the dart successor. The components of the first pair are the orbits of $\langle P_1,P_2\rangle$ on darts. The second pair uses $\langle P_3,P_4\rangle$. On an entire component we may exchange which of its two states uses the forward copy and which uses the reverse copy. Each component is invariant under both successors, so the exchange preserves the entire unordered collection of dart-labelled circuits of the pair, with multiplicity.

This exchange gives two valid binary states. At a vertex where the two states agree, both prescribe the same transition. Where they disagree, both successors of one incoming dart belong to a common orbit. These successors are the two outgoing darts of the vertex, and the two incoming darts also belong to that orbit by invariance under the inverse successors. Consequently the exchange changes both transitions at the vertex together.

Let $e_j(v)$ be the switch bit of state $j$ at $v$. Form a bipartite multigraph whose two vertex classes are the component sets of the two pairs. Add one edge for each vertex $v$ where both pairs disagree. Its endpoints $C(v),D(v)$ are the components containing the two outgoing darts. Give the edge sign $e_1(v)\oplus e_3(v)$. Switching the forward member on components by bits $x_C,y_D$ makes the two local four-cycles coincide exactly when

$$
 x_{C(v)}\oplus y_{D(v)}=e_1(v)\oplus e_3(v).
$$

The system is solvable precisely when the XOR of the signs around every cycle is zero. Propagate one arbitrary initial bit in each connected component to find a solution. At all remaining vertices one of the two local port permutations is a matching and imposes no equation. Thus consistency for *any* pairing gives (1), with the same $24p$ cost and decoding bound.

For a strict example use zero-based darts, $a=(0\,1)(2\,3)(4\,5)$, and $\pi=[6,4,5,2,3,0,1]$ in image-list notation. Take the four states to be the full matching and the three individual transpositions. All three two-against-two equality patterns occur, so every global reordering fails. For the pairing of the full matching with $(4\,5)$ and of $(2\,3)$ with $(0\,1)$, the two constraining vertices lie in distinct components on the first side. Their edge signs can be satisfied independently. The verifier checks the resulting native table and independently compares the input and exchanged dart-circuit multisets.

## Packing a selected family of relators

Let $\mathcal F$ be a family of directed closed trails in $G$, each using each of its darts only once. Suppose that their starting-vertex words normally generate the free group on the $X_v$. Make two trails adjacent if they share a dart. A proper four-colouring of this conflict graph packs each colour into one binary state. Indeed, at each visited vertex the prescribed transitions of that colour have distinct inputs and distinct outputs, so they determine a partial bijection. At a bivalent vertex even one prescribed transition fixes its switch bit.

Use colours $1,2,3,4$ for the forward and reverse alternatives in the order above. At a bivalent vertex where all four colours prescribe a transition, require the four forced bits to avoid $0110$ and $1001$. At each other vertex some bit is free, and it can be filled to avoid the two complementary forbidden patterns. Vertices of degree one have a unique transition. Complete the four states this way. Their native relators include every word of $\mathcal F$, so (1) is trivial. A choice of colours for the unused state circuits is unnecessary. This criterion also allows a trail to visit a bivalent vertex twice using its two different incoming darts.

## Decoding cost

A marked reading of this table recovers the original transporter up to $\exp(O(p))$ choices, independently of the four states. Choose colours and shore in boundedly many ways. A valid four-role numbering is determined by one additive shift because $R,V$ act transitively, the numbering is invariant under $R$, and $V$ increments it. The four-role formulas recover $A$ and $P$ and therefore the directed graph of expanded darts. Marking each dart as forward, first reverse half or second reverse half costs at most $3^{3p}$. Retain the forward graph. Each original vertex has at most two choices for the original forward transition, so specifying all these choices costs at most $2^{(p+1)/2}$. Its outgoing ports recover $a$ intrinsically, with the unique two-cycle or fixed point at each vertex. The transition recovers $\pi$. The named alternating path of $a$ and $\pi^{-1}a\pi$ recovers the dart labels, as its colour-preserving automorphism fixes its distinguished end. No factorial dart labelling is required.

Consequently a family of more than $\exp(Cp)$ distinct transporters for every fixed $C$, with four successful states satisfying the indicated compatibility, would directly give the requested lower bound. The construction realizes the four states jointly. Their joint normal generation on such an inventory is a separate assertion.

[Verifier of local transitions, the incidence tree, actual native rows and triangle elimination](verify_folded_four_state_transporters.py)
