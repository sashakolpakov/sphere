# Two incomparable states in one four-role sphere table

Given two independently specified local permutation states, there is one explicit imprimitive native table whose group contains both sets of relators, in addition to the original state. The construction costs $8p$ tetrahedra on fibres of size $p$. On binary local states the simultaneous test is stronger than the [single geodesic test](three-role-transporters-and-incomparable-permutation-states.md), but its successful inventory is still at most exponential in this specific transporter family.

## The four-role action

Compose maps from right to left. Let $a$ be a permutation of $p=2k+1$ letters with transposition length $k$. Choose $\pi$ and put $s=\pi^{-1}a^{-1}\pi$. Require $\langle a,s\rangle$ transitive. Each of $b,c$ can independently be any geodesic prefix of $a^{-1}$. This means $|b|+|b^{-1}a^{-1}|=|a|$, and similarly for $c$. The factors preserve each $a$-cycle, since a shortest transposition factorization builds its target cycles only by merging components inside them.

Let $V$ advance one role on four cyclically numbered roles, with identity fibre transports. Let $T$ retreat one role, with transports out of roles $0,1,2,3$ respectively given by $(1,\pi,1,\pi^{-1})$. Let $R$ preserve the four roles with transports

$$
 r_0=b^{-1},\qquad r_3=ba,\qquad r_2=\pi^{-1}c\pi,\qquad r_1=r_2^{-1}s .
$$

Thus $r_0r_3=a$ and $r_2r_1=s$. The sum of the four transposition lengths is $2k=p-1$ by the two separate prefix conditions. The incidence graph of the $R,V$ cycles is connected by transitivity of $\langle a,s\rangle$. It has $4p$ edges and $p+\sum_i c(r_i)=4p+1$ vertices. The black shore therefore meets the tree hypothesis of the native sphere criterion for the rows $(R,TV,1,T)$. [Four positive families](positive-cycle-presentations-on-tree-shore-maps.md)

Let $X_{[i]}$ denote the generator on the $a$-orbit of $i$, and let $W_X(u)$ read these generators along every cycle of $u$. The exact group is

$$
 \left\langle (X_{[i]})\ \middle|\ W_X(\pi),\ W_X(\pi b),\ W_X(\pi c)\right\rangle. \tag{1}
$$

Indeed, $TV$ is the identity fibre map on roles 1 and 3, so it kills their letters. Write $A,B$ for the letters on roles 0 and 2. The $T$-cycles give $B_j=A_{\pi j}^{-1}$. The $TR^{-1}$-cycles have fibre return $\pi s^{-1}\pi^{-1}a^{-1}=1$, each contributing $A_i A_{a^{-1}i}^{-1}$. The remaining $TV$ words give $W_X(\pi)$. On role zero $TVR^{-1}$ acts by $\pi b$. On role two it acts by $\pi^{-1}r_2^{-1}$ before substituting $B$. Reindexing and reversing the inverse-letter words gives $W_X(\pi r_2)=W_X(c\pi)=W_X(\pi c)$; the last reindexing by $c$ preserves $[i]$. This exhausts the native relators. In particular (1) is a single-table test for $S^3$.

For the alternating matching $a$ and its translated matching $s$ in the previous construction, the prefixes of $a^{-1}=a$ are just its submatchings. Any three specified states $m_0,m_1,m_2$ can replace $1,b,c$ in (1): use $\pi'=\pi m_0$, $s'=m_0 s m_0$, $b=m_0m_1$ and $c=m_0m_2$. The rebased pair remains transitive because $m_0$ commutes with $a$. If the rebase depends on the input, one bit per transposition records $m_0$. As before, the role numbering has at most four shifts, and the two products of red fibre maps recover $a,s'$ once the roles are fixed. The varying original transporter is then recovered using $m_0$ and the alternating path, up to the fixed number of colour and shore readings.

## A rank restriction specific to three binary states

Take three submatchings $m_i$ with trivial group in (1), allowing the rebase just described. Let $m$ be their coordinatewise majority. The minority sets $D_i=m_i\mathbin{\triangle}m$ are disjoint. Put one vertex at every cycle of $\pi m$ and one edge for each transposition of $a$, joining the cycles containing its two darts. This graph is connected because $\langle\pi m,a\rangle$ is transitive. To check this last assertion, a union of $a$-orbits is automatically fixed setwise by $m$. Consequently simultaneous invariance under $a,\pi m$ is the same as invariance under $a,\pi$.

Write $v=c(\pi m)$ and give the edges of $D_i$ colour $i$. Let $\kappa_i$ count components of the spanning subgraph of colour $i$, including isolated vertices. Let $h_i$ be the sum of the genera of its ribbon components, using the cyclic order from $\pi m$. Equivalently take

$$
      2h_i=|D_i|-v+2\kappa_i-c(\pi m_i).
$$

This follows by switching the $D_i$ transpositions in any order. At least $v-\kappa_i$ merges are needed to connect their vertices, and $h_i$ counts the extra merges. Starting with the $v$ cycle rows at $\pi m$, arm $i$ can increase the exponent-sum rank by at most the number of splits, namely $|D_i|-v+\kappa_i-h_i$. Adjoining the central state's rows is legitimate for this necessary test even when they are absent in (1).

If $u$ of the $k$ edges have no colour, they can still connect different monochromatic components. The simple estimate $\sum_i(v-\kappa_i)\ge v-1$ requires the **active** edges to connect the graph; without that assumption it need not hold. Instead write $K$ for the component count of the union of the three coloured subgraphs. Then

$$
 \sum_i(v-\kappa_i)\ge v-K,\qquad K-1\le u.
$$

The full-rank requirement $k+1$ bounds the available rank by

$$
 v+\sum_i(|D_i|-v+\kappa_i-h_i)\le k+K-u-\sum_i h_i\le k+1.
$$

Thus **both inequalities are equalities**. All monochromatic components are planar. The monochromatic components in each active connected component attach at common vertices with the incidence pattern of a tree, since their separate graph ranks add to the rank of their union. To see this explicitly, use the incidence graph between nonempty monochromatic components and their member vertices. It has the same connected pieces as the active graph, and its cycle rank is exactly $\sum_i(v-\kappa_i)-(v-K)$. Every uncoloured edge connects two previously disconnected active components in a tree, because $u=K-1$.

These restrictions give an exponential bound on the number of successful transporters. A rooted plane map of prescribed size has exponential inventory. Root the assembly at one vertex. Each incident monochromatic component is encoded as a rooted plane map at its parent vertex; orient the incidence tree away from the root. Each vertex belongs to at most three nonempty monochromatic components. Treat each uncoloured bridge as a separate one-edge plane piece. The multiple bridge ends at a vertex have a linear order after a root corner is chosen. Record the sequence of incident edge colours around each vertex, with an extra symbol for bridges. This restores the interleaving of at most three old cyclic lists and the ordered bridge ends. At most one alignment corner per nonempty colour at a vertex needs to be specified; the product of their sizes is exponential since their sum is at most twice the number of edges. The unique unpaired dart of $a$ and a root can be placed with at most a polynomial factor. The resulting description, including the majority bit on each edge and names of the three states, has $O(p)$ bits. It reconstructs the permutations $\pi m$ and $a$ up to dart naming, hence also $\pi$. As $s=\pi^{-1}a\pi$ recovers the other half of the prescribed alternating path, its naming ambiguity is bounded. An optional preliminary rebase costs at most another $k$ bits. Thus there are at most $\exp(O(p))$ underlying successful transporters, even for input-dependent choices of the three states.

Nonbinary $a$-orbits are also allowed in (1). At a four-dart cycle, the two independent noncrossing factors $(1\,2)(3\,4)$ and $(1\,4)(2\,3)$ illustrate a local difference. Each has distance two from the identity and from the other. Neither of their two transposition prefixes belongs to the other. A tree of three transposition edges connecting these three states would require a common transposition neighbour, which they do not have. Their minimal connecting tree therefore has four edges rather than the three transpositions in the long cycle. The binary majority argument does not give the same estimate there. This does not certify a superexponential nonbinary family.

[Exhaustive native word checks](verify_four_role_transporter_states.py)
