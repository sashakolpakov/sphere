# Cyclic groups from the endpoints of register intervals

Fix $g\ge1$, $b\ge2$, and $n=gb$. Visit every regular block $b-1$ times in arbitrary order, then close the $g$ blocks in arbitrary order, then visit a separate closing block $k$. For every such partition there is an explicit list of positive cyclic words with at most $23(n+1)+3$ occurrences, with marked readout of the partition, presenting **exactly $C_b$**. The words retain only the two endpoint fragments of each register interval. Synchronized planarity is an additional test on this new list. Every passing list gives a sphere by a degree-$b$ cover, with exponentially bounded loss in forgetting the markings for fixed $b$.

## The word list

Use the packets of the [renewed register](completely-renewing-a-registered-cell-at-each-visit.md). Block $i$ starts with $D=u_i,\ R=r_i$. A nonterminal visit supplies fresh $H=(y),w,J=(x,q)$. Its next split at that block is $D'=x,\ R'=qy$. A terminal visit, including the visit to $k$, supplies $H$ empty and $w,J=(x)$ fresh. Keep the clock $T$ consisting of a fresh marker followed by the packets $(H,w,J)$ in reverse time order. Keep every firing word $B_t=(w_t,J_t,R_t)$.

Add the following rows, using independent fresh helper letters at each indicated equation.

* Keep $u_k r_k$. There is no initial pin on a regular core.
* At every visit impose $D_t=J_t$ with the two rows $D_t c,J_t c$.
* At every regular visit impose $R_t=H_t$, using the two rows $R_t h,H_t h$ when $H_t$ is nonempty, and the single row $R_t$ when it is empty. The closing block $k$ has no such equation.
* At each visit take the endpoint row $D_t H_{t-1}$. Set $H_0$ empty. The optional suffix choice below uses $R_tJ_{t-1}$ instead, with $J_0$ empty. The distinguished visit always uses the prefix choice.

The [two half-word equations](exposing-the-two-cell-equations-on-one-register-arm.md) occur literally in a native sphere construction. Here the endpoint rows are new candidate words. Planarity of the earlier words does not imply planarity after this change. The clock uses at most $4(n+1)+1$ letters, and the firing, first equation, second equation and endpoint contribute at most $5,5,5,4$ letters per visit, respectively. The closing pin contributes two.

## Exact nonabelian elimination

Eliminate the marker using its sole occurrence in $T$, then each $w_t$ using $B_t$, and eliminate each equation helper. For every regular block introduce $K_i=u_i r_i$ as a defining variable and replace $r_i$ by $u_i^{-1}K_i$. At every one of its visits the right half is $R_t=D_t^{-1}K_i$. Indeed the nonterminal equations eliminate
\[
                 q_t=x_t^{-1}D_t,\qquad y_t=D_t^{-1}K_i.
\]
The next right half is $q_ty_t=x_t^{-1}K_i$ and its left half is the fresh $x_t$. Thus the successive $D_t$ before imposing endpoint equations are independent names, one per visit. A terminal visit eliminates $x_t=D_t$ and imposes exactly $D_t=K_i$. No commutation has been used.

Write $a_t$ for the current label. At the first prefix visit $D_1=1$. At a subsequent regular prefix visit
\[
                D_t=K_{a_{t-1}}^{-1}D_{t-1}.
\]
This also holds when the preceding visit was terminal, since then $D_{t-1}=K_{a_{t-1}}$. Therefore the terminal constraint at time $s$ is precisely $K_{a_1}\cdots K_{a_s}=1$. The final $g$ regular visits are consecutive terminals. Cancelling consecutive prefix relations sets all $K_i$ except the first-closing label $\ell$ equal to one. Its remaining relation is $K_\ell^b=1$, since the prefix through that first closing contains exactly $b$ copies of $\ell$. The remaining group therefore has the one-generator presentation of $C_b$.

At the distinguished visit the preceding $H$ is empty. Its endpoint row sets $u_k=1$, its closing pin sets $r_k=1$, and its first half equation sets $x_k=1$. There is no further relation on any regular variable. All reductions were reversible eliminations or direct replacements of relators by equivalent ones. When the final order of labels is used to name the blocks, the input count is
\[
                 \frac{((b-1)g)!}{((b-1)!)^g}.
\]

## Mixed endpoint choices in the two-visit case

Number regular times $1,\ldots,2g$ and require the first $g$ visits to open all blocks. The closure permutation $p=(p_1,\ldots,p_g)$ uses the opening order as names. A prefix step gives the recurrence above. A suffix step gives $D_t=K_{a_t}D_{t-1}$, using $D_0=1$ for the first step. At an internal closing transition $p_{j-1}\to p_j$, a prefix therefore sets $K_{p_j}=1$ and a suffix sets $K_{p_{j-1}}=1$. Choose any root closing $p_r$. Use suffixes at transitions into closings $2,\ldots,r$ and prefixes at transitions into closings $r+1,\ldots,g$. This kills all $K$ except $z=K_{p_r}$. Conversely these are the only internal closing choices that pin $g-1$ distinct labels, by peeling the path on either side of its unique unpinned vertex.

Choose the endpoint signs at times $1,\ldots,g+1$ freely. Put $e=0$ and process these times in order. At a suffix add $\mathbf1_{a_t=p_r}$ to $e$. At a prefix at time $t>1$ subtract $\mathbf1_{a_{t-1}=p_r}$. After the internal closing pins the recursion gives $D_{g+1}=z^e$. Its terminal equation gives
\[
                    \langle z\mid z^{e-\mathbf1_{p_1=p_r}}=1\rangle .
\]
The absolute exponent is the exact finite cyclic order whenever nonzero; zero gives the infinite cyclic group. If the internal closing choices pin fewer than $g-1$ distinct labels, at least two generators remain before the single first-closing equation, so the abelianization has positive rank. The suffix rule therefore tests every choice of endpoints giving finite group in this two-phase family, with the distinguished endpoint fixed.

## Compatibility, the cover, and recovery of unmarked inputs

For a word list give every occurrence its own identity. A turn $x\to y$ gives an edge from the outgoing pole of $x$ to the incoming pole of $y$. Seek a planar embedding in which the rotations at the two poles of each variable are opposite under the bijection of that variable's occurrences. A synchronized-planarity solver decides this test, and the supplied rotations on positive answers can be verified by the Euler equality on each connected component. [Rotation criterion and native inverses](positive-presentations-and-binary-planar-rotations.md) · [Solver and input convention](synchronized-planarity-census-of-the-marked-heads.md)

One convenient uniform compiler uses the two noncrossing permutations from a compatible plane rotation. Concatenating component orders if necessary gives a common circular order. If the word list has $B$ occurrences, the one-bank construction then produces a connected orientable face pairing of $10B$ tetrahedra with the computed group. Its finite group forces the vertex links to have genus zero, so this is an actual closed 3-manifold. One ordered flag and the fixed colour choices give at most $48B$ readings of its numbered native input. [Common-order construction](realizing-selected-permutation-cycles-in-the-six-word-action.md) · [One-bank group computation, link-rank test and inverse](rewiring-one-bank-of-the-factorial-action.md)

For group $C_b$ lift this face pairing to the universal cover. It is a simply connected closed 3-manifold, hence $S^3$, with $10bB$ tetrahedra. From an unmarked upstairs table, one generator of the deck group determines the downstairs quotient table. An automorphism of a connected triangulated face pairing is determined by the image of one ordered tetrahedron; hence at most $24(10bB)$ generator choices need be tried. This recovers possible downstairs triangulations, including the face maps. From each downstairs reading a fixed alphabet marks the clock, its origin, the $w_t$ sites, the firing rows, and the outgoing pointer $q_t$ in every nonterminal firing. The clock orders the firings. A marked pointer appearing also in another firing links it to its next visit in the same block. These chains recover the partition even though the names of the blocks and the helper rows were forgotten. The closing singleton is discarded. Thus, for an absolute constant $c$, $M_B$ distinct accepted partitions of the same $b,B$ give
\[
                 S_{10bB}\ \ge\
             \frac{M_B}{24(10bB)\,(48B)\,c^B}.
\]
No estimate on the order of an automorphism group of an abstract presentation is used. The same argument uses the computed finite degree for a mixed-choice word list; one can pigeonhole that degree as well. [Universal-cover inverse](small-finite-groups-sphere-transfer.md)

## Finite checks

The [verifier](verify_cyclic_endpoint_register.py) builds the words directly, decodes their marked clock and firing rows, and checks the order independently by signed Tietze elimination on small inputs. With the compiled synchronized-planarity solver supplied via its optional `--solver` argument it also verifies every returned positive rotation using the occurrence permutations.

For $b=2$ and $g=2,3,4,5,6$ the all-prefix counts are respectively $2,4,8,16,32$ out of $g!$. In this tested range a permutation passes exactly when the labels below its first closing occur increasingly and the labels above it also occur increasingly. Exhausting the finite mixed endpoint choices gives $6/6$ at $g=3$ and $21/24$ at $g=4$. The three rejected words are $0213,0231,3120$. Each is the result of deleting one distinguished dummy from a passing five-label word and renumbering: respectively $20314,20341,14230$, in each case deleting the **first closing** and its matching opening. The verifier checks nonzero group order and a compatible plane rotation for each enlarged word. Thus the exact mixed-choice acceptance condition can change under a one-chord insertion. These counts do not establish an asymptotic density of synchronized realizations.

## Independent tracks sharing a global clock

Split the opening labels into $k$ consecutive tracks. In each track use its increasing closing order and choose its endpoint signs separately. A global clock can interleave the closing packets of these tracks in any order preserving their individual orders. Interpret $H_{t-1},J_{t-1}$ in the endpoint rows as coming from the previous visit **in the same track**, or as empty on its first visit. Keep the global $T$ and $B$ words. Deleting the clock relation with its private marker leaves precisely the free product of the individual track groups, with the distinguished closing block trivial. In particular, independently choosing order one in each track proves the complete word group trivial before testing rotations.

There is a counting restriction on this proposal. Consider a finite collection of local word lists on disjoint alphabets, each giving finite rational abelianization and with connected variable–relator incidence. Give their variables bounded degree in their own lists. Suppose each indexed local template of $s$ occurrences is describable in $O(s)$ bits, with an absolute constant. Add global cyclic words with occurrences in these alphabets. A private once-used marker, as in $T$, is also allowed. Count marked complete lists up to renaming of variables, row order and cyclic origins, using a bounded palette for roles.

**At most $\exp(O(B))$ distinct complete lists of $B$ occurrences can admit compatible planar rotations.** This holds regardless of the number of tracks and of the interleavings of the global words.

To see this, a local turn graph has the two poles $O_x,I_x$ for each variable. Give each of its connected components an independent additive potential. Map $x$ to the basis vector of the component of $O_x$ minus that of $I_x$. Every cyclic local word has zero sum because each turn is an edge from $O_x$ to the next $I_y$. Finite rational abelianization forces $O_x$ and $I_x$ to be in the same component for every $x$. Connected variable–relator incidence then forces the entire local turn graph to be connected.

Supply the full plane turn map with all global turns and the special marker roles flagged. This takes $O(B)$ bits, by the plane-tree and complementary-noncrossing-matching code for rooted plane maps; disconnected maps can be encoded one component at a time at the same bound. Removing the flagged turns exposes each local turn graph as one component, since the local alphabets are disjoint. Give that component its indexed local template. At each of its local poles also give the cyclic order of local occurrences inherited from the complete map. Bounded local degree makes the sum of these costs linear. The template now specifies a rotation map on its indexed occurrences. An isomorphism from this connected rotation map to the recovered component is determined by the image of one oriented root edge. This root costs $O(\log(2+s))$ bits. Thus the known template determines the pairing between all incoming and outgoing poles in the actual component.

Across the full map a paired pair of poles of degree $q$ needs at most $q$ cyclic offsets to specify its port bijection, since the orders must be opposite. The sum of all offset costs is $O(B)$. For the single private marker its two poles can be flagged in the global map. Following the resulting port bijections recovers all cyclic words, including their global interleaving, up to the stated unmarked identifications. Choosing one clock origin or finite-alphabet occurrence marks stays within the same bound.

The increasing two-visit templates satisfy the hypotheses uniformly in track width. Each block's packet and the half-word equations connect its two visits in variable–relator incidence. Between any successive openings in one track, either endpoint choice joins a name of the current block to a name of its predecessor, since both halves on a nonterminal opening are nonempty. The local template is specified by its width and one bit per endpoint; all its local degrees are bounded. One can also permit a bounded number of connected incidence components per known track template: finite abelianization keeps paired poles in the same turn component, and giving each component its whole parent template and component index increases the linear description by a bounded factor. A bounded number of private dummy visits splitting a track only a bounded number of times therefore fits this extension when the enlarged local templates still have linear descriptions.

The verifier exhausts the independent order-one sign choices for three width-one tracks (none of the six shuffles passes) and for two width-two tracks (only the fully concatenated closing order passes among six shuffles). The counting argument applies to every number of tracks. It leaves open couplings for which the local words on their own have positive rational first Betti number and hence need not determine these pole pairings.

For a single global clock one can even dispense with the local abelianization hypothesis. If $h$ global words have been added and the resulting abelianization has rank zero, the sum of the local rational first Betti numbers is at most $h$, by counting the rank loss from these $h$ equations. Subtract one from this allowance for each generator occurring only globally. Moreover, if one connected variable–relator incidence chart has $s$ turn components, its local group surjects onto $F_{s-1}$. Take one free potential per nonroot component and send $x$ to $p_{I_x}^{-1}p_{O_x}$, with potential one at the root. Each word telescopes, and products along paths of variable pole-pairs from the root generate all the potentials. Thus there are at most $h$ extra local turn components beyond one per track. For fixed $h$, the exceptional pieces can be assigned back to their parent templates using $O(h\log(2+B))$ bits: in a deterministic ordering keep one component per track as its representative, flag the extra components, and give their parent representatives and template component indices. Then root each piece and apply the same local isomorphism decoder. With one clock containing its own private marker the allowed excess is zero.
