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
