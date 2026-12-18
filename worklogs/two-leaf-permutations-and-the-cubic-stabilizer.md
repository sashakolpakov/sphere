# Two leaf permutations in the cubic coset action

Use the [corona coordinates](perfect-matchings-and-the-cubic-commutator-mother.md) and the [two planar first returns](counting-leaf-registrations-in-the-cubic-mother.md). The old tree has $m\ge1$ edges and $r,s$ stars on its two shores, so $r+s=m+1$. Its completion has $p=2m+1$ slots. Write $a_v$ for the added $U$-fixed leaf at the old $V$-star $v$, and $b_i$ for the added $V$-fixed leaf at the old $U$-star $i$. Write $A,B$ for these two sets, $H$ for the complement of $A$ and $K$ for the $m$ old slots. Take $F=T_H$, $G=(VT)_H$ and $D=GF^{-1}$. With $q_v$ the unique point of $T(A)$ in the $V$-star $v$, define $\beta$ by $T(a_v)=q_{\beta v}$. The second corona gives a unique $h_i$ in every large $U$-star with $T(h_i)=b_{\alpha i}$, defining $\alpha$ on the $r$ stars.

**Theorem.** For a fixed first tree, the number of passing named $T$, including actions with only finite filled abelianization, is bounded by
$$
                   C^p \left\lfloor\frac{r+s}{2}\right\rfloor ! .
$$
One can also retain the earlier $C^p\min(r!,s!)^2$ bound. More precisely, for given cycle types put $k_\gamma=c(\gamma)$, $|\gamma|=\#\operatorname{sites}(\gamma)-k_\gamma$ and $M(\gamma)=\prod_\ell m_\ell(\gamma)!$ for the cycle multiplicities. The bound before exchanging shores is
$$
                  C^p M(\alpha)\min\{M(\beta),\,|\beta|!\}.
$$
The proof controls the relative labeling of the two planar maps and the reconstruction of the fixed black stars from compressed cycles.

### Two lists of intervals at the old stars

At star $v$ write its oriented $V$-cycle as $(a_v,x_{v,1},\ldots,x_{v,d_v})$. If $q_v=x_{v,j}$ split its old list after position $j$. If $q_v=a_v$ take the prefix empty. For each cycle of $\beta$, the permutation $D$ on $K$ gives the cyclic concatenation of its prefixes in **reverse** $\beta$ order, and of its suffixes in **forward** $\beta$ order. Omit empty lists and discard a wholly empty cycle. In addition $D$ fixes every $b_i$ since $F(h_i)=G(h_i)=b_{\alpha i}$.

To check the endpoints, first suppose both pieces are nonempty everywhere. For an old arrival point of $T$ outside $A$ and $V^{-1}A$, the compressed $D$ arrow is the old $V$ arrow unless the point is a $q_v$. The arrow of $T$ ending at $a_v$ has $F$-return $q_{\beta v}$ and $G$-return $V a_v$, connecting the last prefix point to the first at the preceding star. The arrow ending at $V^{-1}a_v$ gives the new $D$ arrow from that last suffix point to $Vq_{\beta v}$. When a prefix is empty, following $T$ through successive $a_v$ skips it. When a suffix is empty, following $VT$ through successive $a_v$ skips it. If an entire interval type is absent, there is no associated $D$-cycle on $K$.

Let $J$ be the set of components of $\langle U|_H,D\rangle$, and $t=|J|$. Each member contains old slots, and its members are read from the incidence graph on the $r$ old $U$-stars and the $D$-cycles on $K$, with one edge per old slot. This follows by erasing each singleton leaf $b_i$ from its $U$-star. If $k_2$ is the number of $\beta$-cycles with both concatenations nonempty, this graph has $k_\beta+k_2$ vertices on the second side. Its cycle rank is
$$
                          g=m-r-k_\beta-k_2+t.
$$
For each of those $k_2$ cycles, join the two components of its two concatenations by one edge, allowing loops. This graph on $J$ is connected. Any two old slots at one old $V$-star can be joined along its one or two concatenations using that connecting edge if needed. The old $U,V$ tree is connected. Hence the number $b$ of edges outside a spanning tree satisfies
$$
                   b=k_2-t+1,\qquad b+g=s-k_\beta=|\beta|.
$$

### Counting the two registrations

The planar chart of $F,UF$ can be recorded as a directed map on $U$-stars, with dart $h$ directed from the star of $h$ to that of $Fh$. Its face cycles on the two sides are $F,UF$ up to direction. The cyclic order of outgoing darts at a star is its $U$-rotation up to the fixed convention. The same description holds for $G,UG$. Mark the $h_i$ in each map. Their directed edges trace precisely $\alpha$ on the star vertices of both maps. Include the marks in the ordinary rooted planar codes, at exponential cost. To register the two maps one now pairs the equal-length $\alpha$-cycles. There are at most $M(\alpha)$ choices and their cyclic offsets cost at most $\prod_{C\in\operatorname{cyc}(\alpha)}|C|\le 2^r$. Once the stars agree their slots are cyclically ordered. The relative phases at all stars cost at most the product of their degrees, hence an exponential. We have recovered $U|_H,F,G$ on common names up to simultaneous relabeling, including the marked target slots $B$.

There is also an independent encoding on every $j\in J$. As shown in the first-return proof, finite filled abelianization implies $F$ preserves $j$: the potential map on black orbits sends a generator $y_h$ to $w_{[h]}^{-1}w_{[Fh]}$ and kills all four words. Thus both planar maps and all common $\alpha$-circuits stay inside $j$. Encoding them independently has the same bound $C^pM(\alpha)$ over all $j$ since the products of the within-component multiplicity factorials are bounded by the global product.

On the recovered $D$-cycles over $K$, mark the prefixes and suffixes, the cut positions and the empty intervals. For a concatenation of $d$ named sites and $\ell$ possibly empty pieces this requires at most $d\binom{d+\ell}{\ell}$ choices of start and lengths. The sum of all $d$ is $m$, and the sum of the indicated $\ell$ is at most $2s$. Also mark whether the other strand exists. To join a nonempty prefix strand to a nonempty suffix strand, match them only when their indicated $\ell$ agree, then align their interval lists in opposite cyclic orders. Across all lengths there are at most $M(\beta)$ choices of such pairs, and the product of cyclic alignment costs is exponential. A strand whose opposite is wholly empty recovers its $V$-stars without a pairing. Each aligned pair of intervals, in prefix and suffix order, yields one old $V$-star, and inserting one $a_v$ before its prefix restores its rotation and the marked slot $q_v$. Strand order supplies $\beta$.

For the alternative cost $b!$, root the connected graph on $J$ and use a spanning tree. Mark the strand ports used by tree edges as parent or child at their components. Use a deterministic local order of child ports and store the component models in the resulting plane-tree order. The parent and child ports are then paired without further permutation choices. Tree shapes, incoming root ports, all local marks and lengths cost $C^p$, since all sizes sum to $O(p)$. There are $b$ remaining two-strand pairs. Their still-unattached prefixes and suffixes can be paired in at most $b!$ ways. Validating lengths and types only reduces this count. Since $b\le|\beta|$, this proves both asserted costs.

Once $U,V$ have been recovered, transitivity of the old fixed named tree leaves at most $p$ ways to identify its sites. The usual one bit per $h$ distinguishes $Th=Fh$ from $Th=V^{-1}Gh$, and $\beta,q$ give $T$ on $A$. This completes the first bound. Reversing the four positive words exchanges the roles of the shores, sending $(U,V,T)$ to $(V^{-1},U^{-1},T^{-1})$ with the two leaf permutations now $\beta^{-1},\alpha^{-1}$. The two upper bounds include $C^p k_\alpha! (s-k_\beta)!$ and $C^p k_\beta! (r-k_\alpha)!$. At least one sum of their factorial arguments is at most $\lfloor(r+s)/2\rfloor$. The numbers of possible cycle types cost at most exponentially in $p$.

### A second exact quotient and a cactus presentation

After setting to one all letters of $A$ the exact remaining presentation has the four positive systems $F,UF,G,UG$ on $H$. Reverse the cyclic words, invert the generators, and relabel by $F$. This gives the permutations
$$
       F^{-1},\quad D^{-1}F^{-1},\quad U^{-1}F^{-1},\quad D^{-1}U^{-1}F^{-1}.
$$
Now $D$ fixes $B$ pointwise. Setting the $B$ letters to one gives precisely the four positive systems
$$
       L,\quad D^{-1}|_K L,\quad M,\quad D^{-1}|_K M,
       \qquad L=(F^{-1})_K,\quad M=(U^{-1}F^{-1})_K .
$$
Cycles containing only deleted letters give empty relators. Both deletions take actual quotients of the original group. If the universally sufficient original action was padded by fixing every pendant slot, these deletions recover its original core up to the same reversal and relabeling. Thus a recurrence that reapplies the padding has an identity branch.

The first quotient has another exact presentation. In the planar $F,UF$ map fix a star potential $x_i=1$ at one vertex per component. A dart $h$ from star $i$ to $j$ has generator $y_h=x_i^{-1}x_j$. This is the group of a connected planar chart with all vertices identified; a spanning tree after face reduction leaves the free group of vertex potentials. Use separate potentials $d_i$ for the $G,UG$ chart with one per-component normalization. Matching the two readings of each slot yields the full quotient:
$$
        x_i^{-1}x_j=d_i^{-1}d_k,\qquad
        i=[h]_U,\quad j=[Fh]_U,\quad k=[Gh]_U.
$$
With $a_i=d_i x_i^{-1}$ this is $d_k=a_i x_j$ and $d_i=a_i x_i$. The marked leaf rows $j=k=\alpha i$ force $a_i=a_{\alpha i}$.

In particular, if $T$ fixes $A$ pointwise, their singleton returns already kill these erased generators, so the calculation gives the native group. Now $D$ on $K$ is the old $V$ rotation, because $q_v=a_v$ and $\beta=1$. The graph of the directed pairs $j\to k$ on the $U$-stars is a cactus with one polygon for every old $V$-star and the $b_i$ loops. Indeed it is obtained by replacing the $V$-vertices of the old incidence tree with their cyclic lists of adjacent $U$-vertices. Loops of length one and digons are allowed. After the marked leaf equations, each other dart gives
$$
                  x_k x_j^{-1}=a_{[k]_\alpha}^{-1}a_{[i]_\alpha}.
$$
A spanning tree eliminates the $x_i$ up to one root. What remains are the voltage products around the old $V$-stars in $c(\alpha)$ distinct $a$-letters, together with the original component normalizations on $x,d$. If $\alpha$ is full then both planar charts are connected, all $a_i$ coincide and the connected old tree makes all $x_i$ coincide. The two root normalizations kill the group. Conversely, planarity was already necessary for any passing action. Registration by the common full $\alpha$-circuit leaves at most exponentially many choices here.

The [checker](verify_cubic_leaf_strands.py) constructs both kinds of empty interval, checks the exact concatenations and verifies the rank identity.
