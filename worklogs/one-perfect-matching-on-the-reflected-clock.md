# One perfect matching on the reflected clock

Here is an unrestricted count in the [four-block subgroup of the order-four mother](a-fixed-four-block-quotient-for-the-order-four-mother.md). Use path order throughout. On $n=24k$ numerical sites modulo $n$ fix
$$
                  p(i)=i+1,\qquad w(i)=-i,\qquad s(i)=-1-i .
$$
Thus $p=sw$. The **only variable** is a perfect matching $r$. Impose two restrictions before the group test.

1. The matching $r$ preserves the parity of the numbers.
2. Every component of the two matchings $r,s$ has exactly 24 sites.

In $C_2*C_2*C_2$ on $s,w,r$ fill the point stabilizer at the based first returns of
$$
                            w,\quad wr,\quad srswr.                  \tag{1}
$$
The first family just kills the two fixed loops. Write $A_k$ for the number of numerical $r$ giving trivial group. Then
$$
             \boxed{A_k\le384 S_{96k},\qquad S_N\le K^N A_{N+1}}     \tag{2}
$$
with an absolute $K$. The odd and even classes, identified by $s$, have $12k$ sites each. The two restrictions amount to two perfect matchings on these $12k$ sites whose union is a disjoint collection of alternating 12-cycles. Therefore the number of candidates is exactly
$$
                              \frac{(12k)!}{12^k k!}
$$
by the order-12 colour-preserving symmetry group of each cycle. The inputs in (2) count only successes. The number of candidates alone says nothing about the rate after (1).

## Going to the order-four mother

In the free index-four subgroup with generators $p,w,r$ the returns are
$$
                     p,\quad w,\quad r,\quad pw,\quad wr,\quad
                     w^{-1}p^{-1}rpr^{-1}.
$$
Change free basis to $s=pw,w,r$. The individual $s,w,r$ returns impose the involution relations on all sheets and kill the two fixed $w$ arrows. The last word becomes $srswr$ after imposing the squares. The $p$ return is redundant because the $s,w$ graph is one alternating path after the fixed arrows are killed. Indeed the full cycle $sw$ forces connectivity, and exactly two ends are unpaired. This proves the identity of filled groups with (1).

The [order-four comparison](two-rotations-on-a-cubic-graph-of-squares.md) on $4n$ sites costs at most 48 readings per unmarked sphere. The index-four quotient costs at most another four. The full order $p$ and one of the two fixed sites of $w$ then force all names. This gives $2\cdot4\cdot48=384$.

## Joining two sets of matching returns

Take any triple of perfect matchings $R,T,V$ on $M$ sites with returns
$$
                              TR,\qquad RV,\qquad TVR.              \tag{3}
$$
These are exactly the [three-matching words](three-perfect-matchings-over-the-three-point-flag-action.md) up to cyclic shifts and inversion. For instance take $C=R$, with the two other generators $T,V$. Write $H=TR$. Assume that $H,V$ generate a transitive action and that every $H$ cycle has even length.

There is a partial matching $U$ with two fixed sites such that $U,V$ form a single path, and each $U$ pair is internal to an $H$ cycle and noncrossing there. Begin with consecutive pairs on each cycle. While there is more than one alternating component with $V$, choose adjacent sites $i,j$ in an $H$ cycle belonging to different components. Transitivity guarantees a choice.

Replace the two incident pairs by $\{i,j\}$ and the pair of their old mates. This joins two alternating circuits, and preserves noncrossing because $i,j$ were consecutive. Finally open one pair of the resulting matching, fixing its two ends.

Use two copies of the sites and define
$$
           s=\text{exchange of copies},\qquad
           w=(V,U),\qquad r=(R,T).
$$
The $s,w$ graph is a single path by contraction of the $s$ edges. Its endpoints are in the second copy, and $sw$ is a full cycle. Starting at one fixed site of $w$, number the sites by $sw$. Since $w$ inverts $sw$, these are exactly the displayed numerical $p,w,s$ on $2M$ sites. The second copy is the even class. The alternating components of $r,s$ are twice the size of those of $R,T$.

Contract the $s$ edges. Keep the four matching names $R,T,V,U$ distinct. The two shores of each of the nontrivial words in (1) give the following four families, up to cyclic basing:
$$
                       VR,\quad UT,\quad TVR,\quad RUT.
$$
The last family reads $TRU$ up to cyclic shift. Its returns can be replaced exactly by the $TR$ returns together with the rule that each $U$ arrow equals the $TR$ arc between its ends. Indeed on each $H$ cycle the noncrossing pairs split the cyclic word into pieces. An innermost pair identifies that arrow with its uncut arc. Substitute into the adjacent piece and continue. The last piece supplies the full cycle, and all steps are reversible. The argument treats a $TR$ step as a two-letter path, even when its arrows are also used in other rows.

Finally the $UT$ returns are redundant. Each alternating $T,R$ polygon has its full boundary relation from $TR$, so all paths in it with the same endpoints agree. Every $U$ arrow now equals a path in that polygon. Eliminating $U$ leaves exactly (3). This is an isomorphism of the full groups for arbitrary input triples under the stated assumptions.

## Getting one connected rotation from every flag input

Use the [twelve-dart calculation](a-fixed-nearly-involutive-product-in-the-three-matching-mother.md) on a connected oriented $N$-tetrahedron input. The initial rotation $H_0$ has one triple for each parameter face, ordered by its oriented edge cycle. The matching $V_0$ changes face within a tetrahedron retaining the edge. The matching $R_0$ crosses a face pairing, reversing its triple order. The $H_0,V_0$ maps are the planar tetrahedral graphs, one per tetrahedron.

Choose any spanning tree of the face adjacency graph. Delete both triples of each tree pairing. The new rotation $H_1$ just keeps the undeleted triples, and $R_1$ keeps the remaining face pairings. For $V_1$ start with $V_0$ and, as long as the arrival is deleted, take the two steps $R_0,V_0$. Every such chain terminates because it crosses a nonbacktracking walk in the tree. There are no closed deleted chains for the same reason.

This leaves one connected planar rotation. To see this by successive mergers, add a fresh tetrahedron across a tree edge. At the chosen old trivalent vertex, substitute the triangle of the other three new vertices, with its three external ends in the old cyclic order. The reversal in the pairing gives that order, so the substitution retains the plane rotation and connectivity. In the end there are $4N-2(N-1)=2(N+1)$ triples.

Replace each dart by two consecutive slots. Let $H$ be the rotation on the resulting sixes, and let $V,R$ apply $V_1,R_1$ respectively while exchanging the slots. Set $T=HR$, an involution since $R$ reverses $H$. Every $R,T$ component consists of two matched sixes. The $H,V$ rotation just doubles each edge in parallel, retaining connectivity and planarity.

For clarity the group in (3) can be read directly. In generators $H,V,R$ the involution law on $T$ says $RHR=H^{-1}$. The $TR$ and $TVR$ returns are the $H$ and $H^{-1}V$ returns up to cyclic basing. They kill all loops of the connected $H,V$ map. Indeed after contraction of the rotations the face rows eliminate the remaining non-tree edges by leaves of a dual tree. In this gauge $RHR=H^{-1}$ identifies the six crossings of each paired face with one letter, and $R^2=1$ supplies the inverse crossing. The $RV$ returns trace the old edge words with all tree crossings omitted, since $V_1$ takes precisely the intervening chain through the tree. Doubling supplies two copies of the same words, because $RV$ preserves the slot. These are exactly the native dual Schreier relations after setting the tree edges to one. Thus a sphere input passes. We have $M=12(N+1)$, giving the stated clock size.

## Reading the input back

Use the odd sites and restrict $r,srs,w$ there to recover $R,T,V$ respectively. Recover $H=TR$. Independently record the rooted ordered spanning tree with its parameter face slots and the permutations across its edges. This costs only $C^N$ choices, since each node and edge needs a bounded alphabet besides the tree shape. It recovers $H_1,V_1$ without any of the unknown pairings.

Specify just the first slot over one chosen dart. Propagate first slots along $H^2$ for $H_1$ and $HV$ for $V_1$. These recover the first slots everywhere by connectivity. The second slots follow by $H$. Now $R$ carries each first slot to the second slot over its $R_1$ mate. This recovers the paired face and edge bijection, hence the full parameter permutation. The $M$ choices of the one initial image fit in $K^N$. This proves (2).

In the [two-system decomposition](a-tree-of-three-matching-stabilizers-after-one-cyclic-return.md), $D$ consists only of 24-site alternating cycles. The odd sites form one component of $L$, because $H,V$ are transitive there. Each even component consists of the two sixes over one matched face, since the $U$ pairs stay inside their individual sixes. The incidence tree consists of the central odd component with $k$ arms, each containing one $D$ node and one even component. Thus the unrestricted count survives even this prescribed shape. The two-matching [bound in terms of the old commutator](two-matchings-over-four-cyclic-blocks.md) alone does not bound the number of successful central registrations exponentially.

[Direct checks](verify_reflected_clock_mother.py) build four separate group presentations for each input, check the numerical path and component orders, and reconstruct every pairing using the tree and one image. The examples are the one-tetrahedron sphere, $L(5,2)$, the three-torus and $S^2\times S^1$. The group comparisons in the checker use abelianization and simplify the sphere presentations to zero generators. The group identity above uses the words themselves.

## A factorial sum with an exponential number of terms

For any pass, $\beta=rsr$ is a noncrossing matching on the numerical $p$ order by the [two prefix argument](a-tree-of-three-matching-stabilizers-after-one-cyclic-return.md). Thus there are at most $\operatorname{Cat}_{12k}$ choices of $\beta$. It pairs opposite parities, so $H=(s\beta)|_{\rm odd}$ determines $\beta$. The names in this restriction are the actual odd clock sites. The $2k$ cycles of $H$ have length six.

Conversely fix such a $\beta$. Take any pairing of the $2k$ sixes, and match each pair by any of its six cyclic reversals. This defines $R$ on the odd sites. On even sites use $s T s$ with $T=HR$ on the odd sites. The resulting $r$ has $rsr=\beta$, by checking $srsr=TR$ on the odd sites and using that $\beta$ is an involution exchanging the two parities. It meets both restrictions. Thus at fixed $\beta$ there are exactly $6^k(2k-1)!!$ choices before (1). In particular
$$
                      A_k\le\operatorname{Cat}_{12k}\,6^k(2k-1)!! .
$$
If $f_k$ is the largest passing fraction in any of these fixed-$\beta$ lists, the sphere question is exactly whether $k f_k^{1/k}$ is unbounded. Indeed the largest successful list bounds $A_k$ from below and its product with the Catalan factor bounds $A_k$ from above. The proof supplies no asymptotic lower bound on that fraction.

## Exact test on just the $k$ paired components

For each noncrossing $\beta$ list above, the group calculation has a shorter form. On the numerical sites take the alternating components of $s,\beta$. Each has twelve sites, and $r$ pairs them off. Assign one generator to each of the $k$ component pairs. Give every site on the first component its generator and every site on the second the inverse of that generator. Call the assigned letter $x_i$.

Take the graph of $r,w$ on the same sites. Ignore its one path. Around each alternating circuit traverse in one direction, writing $x_i$ at each departure along $r$. Impose the resulting cyclic word. **This presentation on $k$ generators gives the whole group of (1).** In particular the two tests on the original $24k$ sites reduce to one set of signed words of total length at most $12k$.

Indeed gauge all $s,w$ arrows to one using the alternating path. Start with independent $r$ labels $x_i$ subject to $x_{ir}=x_i^{-1}$. The long word in (1) is cyclically $rsrsw=\beta p$. The path $rsr$ has label $x_i x_{i\beta}^{-1}$ from $i$. These labels reverse on $\beta$ pairs. The $\beta p$ returns force all of them to one, by removing the innermost pairs of the noncrossing $\beta$ in the $p$ order. One may do this first with a formal symbol per $\beta$ pair, then substitute its actual two-letter label. Conversely those equalities suffice. Thus $x_i=x_{i\beta}$, and $s=r\beta r$ implies $x_{is}=x_i$. This gives exactly the claimed generator assignment. Finally the $wr$ return on a path retraces it, and the two orientations of a circuit give inverse words. This proves the presentation without any homology assumption.

## A fixed subgroup already maps onto the full wreath product

For the noncrossing lists one may work in
$$
 \Delta=\langle s,r,w\mid s^2=r^2=w^2=(sr)^{12}=1\rangle
       =D_{24}*C_2,\qquad K_0=\langle s,rsr,w\rangle=D_{12}*C_2
$$
where dihedral subscripts denote orders. Indeed the new relation already holds in the permutation action. Also all its based translates die in the filled stabilizer since each successive pair of $r$ labels along $(sr)^2$ consists of inverses. The displayed subgroup follows from the dihedral relations and the free product normal form.

Take the connected cubic table used above, or the single modified periodic table from the [fixed symmetric quotient](extending-one-symmetric-quotient-of-the-flag-mother.md). The latter has $k=q+13$ pairs. In both cases the cubic graph is simple, nonbipartite and remains connected on deleting any one vertex. For the first construction these properties follow from the triangle substitutions starting with $K_4$. For the second, each edge of the initial rank table belongs to a two-colour circuit, so there is no bridge. The insertion preserves this property and its first simultaneous triangle substitution removes the only parallel edges. A connected cubic graph without bridges has no cut vertex.

Double the darts into slots as before. In the construction of $U$ reserve the hexagon $X$ of one cubic vertex. Never switch at $X$. This is possible because if no outside switch joins two circuits, all slots at each outside vertex lie in one circuit. Connectivity off $X$ then puts all outside slots in a common circuit, and every slot at $X$ has an outside $V$ neighbour. Finally open the first consecutive pair at $X$.


This fixes one map on $K_0$ independent of all variable pairings. Indeed $s$ exchanges the copies, $w=(V,U)$ and $s(rsr)=(H,H^{-1})$. Its $\beta=rsr$ is noncrossing. On the two copies $\beta p$ reads $H^{-1}V$ and $HU$, with respectively $M/2+2-c(H)$ and $c(H)+M/2-1$ cycles by the plane rotation and the internal noncrossing pairs. Thus $c(\beta p)=M+1$, the noncrossing equality for a matching on $2M$ points. Equivalently the connected graph with the $\beta p$ cycles as vertices and $\beta$ pairs as edges is a tree, so a leaf removes a consecutive pair.

We claim that $K_0$ already maps onto
$$
                  (\mathfrak S_M\times\mathfrak S_M)\rtimes C_2,
                           \qquad M=12k .
$$
The copy-preserving subgroup projects onto a group containing $H,U,V$ in each coordinate. Number $X$ by $0,\ldots,5$ along $H$, with original doubled darts $(0,1),(2,3),(4,5)$ and the first of these opened. Then
$$
             D=(HU)^6=(0\ 3)(1\ 5)
$$
since on the other hexagons the five noncrossing matchings give $HU$ of order two or three. Put $g=VHV$. It sends $1,3,5$ to $0,2,4$ respectively and $0$ outside $X$ by simplicity of the graph. Therefore the commutator of $D$ and $g^{-1}Dg$ is a three-cycle on $0,3,4$.


The equivalence generated by all conjugate triples puts the whole of $X$ together by $H$-translation. Applying $V$ puts two consecutive slots of every neighbour together in the same new class, so that class is $H$-invariant and contains those entire hexagons. Iterating gives a single class for all vertices reached by even walks from $X$. This includes every vertex by connectedness and nonbipartiteness. Hence the triples generate $A_M$ as in the fixed symmetric quotient proof. The odd permutation $U$ completes $\mathfrak S_M$.

The two projections are independent. The signs of $w,sws$ are opposite in each coordinate since $V$ is even. If every element trivial in the second coordinate were even in the first, the first sign would factor through the second symmetric group, hence would be trivial or its sign, both impossible. So the kernel on the second coordinate contains an odd element on the first. Its projection is normal and hence the entire first symmetric group. This proves the claim after adjoining $s$.

In particular for the modified periodic table one fixed epimorphism on $K_0$ has $6^k(2k-1)!!$ extensions subject to the two numerical restrictions. No two have the same kernel, since they agree on a subgroup already mapping onto the whole target. The $q!$ special extensions give exactly the same $D_N$ passes as in the [flag-mother theorem](extending-one-symmetric-quotient-of-the-flag-mother.md).
