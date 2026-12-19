# One permutation and its square on four ordered ports

Here is a lower-bound problem in the three-block Schreier calculation for $\Gamma=A_4*_{C_3}S_3$. It replaces the long return words of the [five-residue system](how-many-new-relations-can-a-coarser-prefix-supply.md#repeating-the-gain-with-arbitrary-permutations-on-copies) by a matching, a cycle count and one equation per index. Use ordinary left permutations. Write $o(R,Q)$ for the number of joint orbits.

Use ports $0_i,2_i,3_i,4_i$ for $1\le i\le m$ and put
$$
 S=\prod_i(0_i\,3_i\,2_i\,4_i),\qquad T=\psi^{-1} S .
$$
Choose a **fixed** permutation $\psi$ subject to the following two tests.

1. The pair $S,\psi$ is transitive and $c(T)+c(\psi)=3m+2$.
2. In the graph on $T$ cycles with an edge $3_i$ to $2_i$ for every $i$, the edges form a forest. Loops and double edges count as cycles.

For any permutation $t$ of the indices, form the matching
$$
          B=\prod_i(4_i\,3_{ti})(0_i\,2_{t^2i}).
$$
Require
$$
             c(\psi)+c(B\psi)=2m+2o(B,\psi).                    \tag{1}
$$
Use a letter $p_j$ per cycle of $\psi$ (the subscript $j$ denotes any port on it). Set one letter per $B,\psi$ orbit to one. Put
$$
       a_i=p_{0_i}p_{4_i}^{-1},\qquad
       b_i=p_{3_i}p_{4_i}^{-1},\qquad
       f_i=p_{3_i}p_{2_i}^{-1}.
$$

**Theorem.** If $r$ permutations $t$ pass (1) and
$$
             \langle p\mid a_i b_{ti} f_{t^2i}=1\ (1\le i\le m)\rangle=1,   \tag{2}
$$
with those pins, then
$$
                              240m S_{30m}\ge r.
$$
The two tests are necessary and sufficient in this construction, and at (1) the presentation in (2) retains the whole group. In particular, for an arbitrary fixed-point-free involution $t$, a pair $j=ti$ supplies $a_i b_j f_i=a_j b_i f_j=1$, or $b_j=a_i^{-1}f_i^{-1}$ and $b_i=a_j^{-1}f_j^{-1}$.

## Recovering the coefficients

Add the unused ports $1_i$, fixed by $T,\psi,S$. On each copy put $Y=(0\,1)(2\,3)$, $Z=(0\,1\,3\,4)$ and set $K=TY$ on all names. Thus $S=ZY^{-1}$ and $\psi=ZK^{-1}$. The forest test is exactly $Y\le K$ in transposition length. Indeed the pairs $(0_i\,1_i)$ merely attach leaves to the graph of the second test. Its forest condition on $T$ cycles says multiplying by the transpositions of $Y$ only merges cycles, so $|K|=|T|+|Y|$.

The pair $K,Z$ is transitive. Its orbits are unions of $K$ cycles and thus of $Y$ cycles by the prefix condition. They contain whole copies by $Y,Z$ and are preserved by $\psi=ZK^{-1}$. The first test therefore connects them all. Including the unused ports, $c(K)=c(T)-2m$, $c(Z)=2m$. The first test gives $c(K)+c(Z)+c(\psi)=5m+2$. Choose a common full cycle above $K,Z$ by [cycle joining](seven-block-lifts-of-the-twisted-square.md#the-block-action-and-its-first-returns), fixing its order once for all $t$.

Use $D$ with residue action $(0\,1\,4\,2)$ and transports $t^{q_j}$ at sources $j=0,1,2,3,4$, where $q=(0,-1,-2,1,2)$. Then $D^2=YDZ$ and $DZ^{-1}$ is $B$ with the $1_i$ fixed. In particular $C=DK^{-1}=B\psi$. Condition (1) is the cycle equality for $B,C$ after deleting those isolated fixed ports, necessary by the [coarsening rank bound](how-many-new-relations-can-a-coarser-prefix-supply.md#how-the-new-cycles-join-two-orbit-partitions).

## Eliminating the two arrow labels

The [free substitution](how-many-new-relations-can-a-coarser-prefix-supply.md#repeating-the-gain-with-arbitrary-permutations-on-copies) uses an arbitrary label $g_i$ on the arrow $i\to ti$. The incoming $D$ labels $x_j$ are
$$
 x_{3_{ti}}=g_i,\quad x_{4_i}=g_i^{-1},\qquad
 x_{2_{t^2i}}=g_i g_{ti},\quad x_{0_i}=(g_i g_{ti})^{-1},\qquad
 x_{1_i}=1 .
$$
The remaining equations take the ordered products of $x_j$ around the $C$ cycles. Equivalently take one variable on each oriented $B$ edge, with $x_{Bj}=x_j^{-1}$, and impose the product equations and $x_{2_{t^2i}}=x_{3_{ti}}x_{3_{t^2i}}$.

At (1), the product equations alone are equivalent to
$$
                           x_j=p_{Bj}^{-1}p_j.
$$
The formula makes the words telescope because $BC=\psi$. Conversely integrate from the pinned cycle along a spanning tree of the graph on $\psi$ cycles with edge pairs $B$.
Do this in each component. The unused edges form a tree on the $C$ circuits. Indeed the graph on circuits with one edge per $B$ pair is connected in that component since $\langle B,C\rangle=\langle B,\psi\rangle$. A cut there would give an even subgraph on the $\psi$ vertices by summing closed walks modulo two, so deleting the spanning tree edges leaves it connected. The edge count is exactly that of a tree by (1). Solving the product equations at leaves recovers every remaining $x_j$ uniquely. Substitution in the two-step label equation gives precisely (2).

Distinct $t$ give different $D$ via the $3$ ports. The [unmarked comparison](reading-the-twisted-square-error-around-its-cycles.md#forgetting-the-names) at $5m$ gives the bound.

## A specialization where the two powers cancel in the count

Take $\psi$ given by
$$
 4_i\mapsto 0_i\mapsto 4_{\alpha i},\qquad
 3_i\mapsto 2_i\mapsto 3_{\beta i}
$$
for a transitive pair $\alpha,\beta$ with $c(\alpha)+c(\beta)+c(\alpha\beta)=m+2$. Then $T$ fixes $3,4$ pointwise and alternates the other ports with $c(\alpha\beta)$ cycles. Thus the forest and coefficient conditions hold.

The words (2) reduce to $b_{ti}=1$, since $a_i=f_i=1$. This identifies every potential by transitivity of $\alpha,\beta$, so at (1) every $t$ passes. In particular the planar matching test alone counts this whole stock. The matching graph is connected. From an $\alpha$ vertex indexed by $i$ one can use the $0_i$ edge and then the $3_{t^2i}$ edge to reach the $\alpha$ vertex at $ti$. Thus it connects the two types at each index, and transitivity gives the assertion.

The two alternating circuits of port **types** in $B\psi$ give
$$
         c(B\psi)=c(t^{-1}\beta t^2)+c(t^{-1}\alpha)
                    =c(\beta t)+c(t^{-1}\alpha).
$$
Consequently (1) holds exactly when
$$
                   |\beta t|+|t^{-1}\alpha|=|\beta\alpha|.
$$
The exact count is $\prod_{J\in\operatorname{Cyc}(\beta\alpha)}\operatorname{Cat}_{|J|}$, by choosing $\beta t$ on this shortest path. In particular this family has at most $4^m$ successful $t$. Here the adjacent paired ports make both the potential test and the second power disappear. In the general equations they remain coupled.

[Direct checks of (1), the free words, potentials and exact prefix count](verify_paired_square_ports.py)
