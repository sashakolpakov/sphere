# All involutions as fixed ordinal pole bijections of one plane map

Fix the numerical cycle $\lambda=(1\,\cdots\,k)$. In the [single-negative-letter pole reduction](one-negative-letter-and-a-bijection-between-the-two-sets-of-poles.md), make three positive ports $U_j,V_j,W_j$ per letter $j$, in that column order. At the identity registration the linear row on the negative occurrence $j^{-1}$ reads the ports
$$
                       U_j,\quad V_{\lambda j},\quad W_{\lambda j}.
$$
Forget all pole mates but keep the specified signed rotations, marks and edges. This one connected plane record has size $n=2k$. Its fixed bijections are exactly the involutions of the $k$ positions, including fixed points.

Indeed for any candidate $H$, the walk from $M_i$ visits the left ports $U_i,V_{\lambda Hi},W_{H\lambda Hi}$ in that order. It ends at $N_{\lambda^{-1}H^2\lambda H i}$. All three stages visit all their slots bijectively. Thus the endpoint rule holds precisely when $H^2=1$.

Here is a direct face count. Denote arriving and departing darts by $L,R$ also on negative occurrences $D_i$. The permutation that steps across a row edge then takes the pole rotation has the following circuits:

* For each $i$, one singleton $(RD_i)$, and one cycle $(RU_i,LU_{\lambda i},LW_{\lambda i},RW_{\lambda i})$.
* One circuit on $LD_i$ in forward $\lambda$ order and one on $(RV_i,LV_i)$ in reverse $\lambda$ order.

The displayed circuits exhaust the $8k$ darts. The signed rotation graph is connected: the transition $V_j\to W_j$ joins the two poles of the same index, and $U_i\to V_{\lambda i}$ links consecutive indices. Its $2k$ vertices, $4k$ edges and $2k+2$ faces give genus zero. Without a marked origin at most $8k$ rooted readings can coincide in an unrooted registration. In particular already the fixed-point-free involutions for even $k$ give $\exp((1/2+o(1))k\log k)$ unrooted ordinal solutions.

For each fixed bijection the native group has the exact presentation
$$
 \langle x_i\mid x_i=x_i x_{\lambda H i}x_{H\lambda H i}\rangle
 =\langle x_j\mid x_jx_{Hj}=1\rangle.
$$
Each transposition therefore gives one free generator, and each fixed point gives a cyclic factor of order two, all in free product. The two relators indexed by the ends of a transposition are redundant with each other. This realizes a factorial number of literal fixed-bijection solutions in one bounded-degree ordinal record and locates the failure of the unique-lift test precisely at those generators. It also realizes any restriction of the input to a family of matchings selected by a permutation code; the same group calculation applies to every retained matching.

## Simultaneous connected support in the actual augmented rows

One can restrict these literal ordinal solutions to a superexponential family satisfying the [support-component test](a-free-quotient-for-changes-of-the-pole-bijection.md) for **every pair**, with the augmented-row graph read from the first bijection in that pair.

Let $G$ and $\mathcal A\subset S_q$ be the [bounded-degree graph and permutation code](connected-disagreements-of-a-superexponential-permutation-code.md) with connected pairwise disagreements and $|\mathcal A|\ge q^{(1/4-o(1))q}$. For the absolute constant $d=300\cdot399+1$ take $2dq$ letters $A_{i,r},B_{i,r}$, where $1\le i\le q$ and $1\le r\le d$. For $\pi\in\mathcal A$ take the fixed-point-free pole involution $H_\pi$ exchanging $A_{i,r}$ and $B_{\pi i,r}$.

The numerical cycle $\lambda$ lists all $A$ letters, then all $B$ letters. In the $B$ portion list each $B_{j,1},\ldots,B_{j,d}$ consecutively. For the $A$ portion choose a closed tour in each nontrivial component of $G$ traversing each edge once in each direction. Such a tour exists by following an Euler circuit in the directed graph of the two orientations. Label the departures at $i$ by distinct replicas of $i$, and insert the remaining replicas next to an occurrence of $i$, to reach $d$ per index. Use a separate consecutive list for an isolated index. Cut each circuit at one place and concatenate the resulting lists. Across consecutive entries in the $A$ portion every original edge still occurs at least once: the cut can remove at most one of its two traversals. The overall plane record uses $n=4dq$ in the pole criterion, and is common to the entire code.

Fix $P=H_\pi$. Each of its actual augmented rows contains $i,\lambda Pi,P\lambda Pi$. Hence its co-occurrence graph contains every pair $x,Px$ and, after contracting these pairs, an edge from the pair of $x$ to the pair of $\lambda x$: apply the row with $i=Px$ for the latter. Index the contracted pairs by $(j,r)$ using their $A$ letters. For $Q=H_\sigma$, the support of $P^{-1}Q$ consists of both ends of exactly those pairs $(j,r)$ with $j\in D=\{i:\pi i\ne\sigma i\}$, for every $r$.

The consecutive $B$ runs connect all $d$ replicas at each $j\in D$ using only pairs in the support. The $A$ tour connects these runs across every edge of $G[D]$. Thus the induced graph on the original support is connected whenever $\pi\ne\sigma$. All these solutions lie on one fixed plane map, have exactly three occurrences per row and per letter, and pass the pairwise component test using their own row lists. Their number up to unrooted renaming is still $\exp(\Omega(n\log n))$, since rooting costs only a linear factor. The native group computed above is $F_{dq}$ for each solution. Thus the endpoint, coverage, planarity and pairwise support tests together still allow factorial scale without unique lifts.
