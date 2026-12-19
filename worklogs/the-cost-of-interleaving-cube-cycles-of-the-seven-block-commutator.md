# The cost of interleaving cube cycles of the seven-block commutator

Consider the [three-return specialization](three-cyclic-rotations-over-the-long-seven-block-return.md) of the flag mother $\Gamma=A_4*_{C_3}S_3$. Use the hypotheses of that note, in particular a perfect matching $P$, the two banks for $h=(a,b)$ and $s^3=1$. Write $\kappa$ for cycle count to reserve $c$ for a permutation. On $m$ names the numerical tests are
$$
  ab\text{ full},\qquad \kappa(a)+\kappa(b)=m+1,\qquad
  c=s^{-1}b,\quad s a s^{-1}=c^2 a c.
$$
Put $U=c^{-1}ac$ and $Q=bUb^{-1}U^{-1}=c^3$. The return group is
$$
 G=\langle x_i\mid x_i=x_{ai} x_{asi} x_{a c^{-1}s i} x_{c^{-2}s i}\rangle.
$$
Let $t$ count the cycles of $c$ obtained by interleaving three cycles of $Q$, so $\kappa(Q)=\kappa(c)+2t$.

**Theorem.** If $\langle b,c\rangle$ is transitive then
$$
                           t\le 3 b_1(G).
$$
Here $b_1$ is the rational abelian rank. Finiteness forces that transitivity. Consequently every finite case has **no interleavings at all**, and there are at most $C^m$ finite cases up to simultaneous relabelling. In fact a single ordered bipartite tree on $m$ edges determines each such case. This includes every candidate with exact group $C_3$ in this specialization, allowing arbitrary cycle lengths of $b$.

## The rank of the incidence graph

First, $s=b c^{-1}$ and
$$
                        c^{-2}s=a(s^{-1}bs)a^{-1}.
$$
The second equality follows by rearranging $s a s^{-1}=c^2 a c$. Give $x_{ai}$ one common generator of order three per $(b,c)$ orbit. In each relation the last letter on the right then agrees with the left and the first three multiply to one. This maps $G$ onto the free product of the indicated order-three groups, proving the transitivity assertion for finite $G$.

Assume transitivity from now on. Write
$$
       A=\operatorname{Orb}(b,Q),\qquad B=\operatorname{Orb}(U,Q).
$$
The two products $b(Ub^{-1}U^{-1})$ and $(bUb^{-1})U^{-1}$ both give $Q$. Their cycle inequalities yield
$$
   2\kappa(b)+\kappa(Q)\le m+2|A|,\qquad
   2\kappa(U)+\kappa(Q)\le m+2|B|.
$$
Since $\kappa(U)=\kappa(a)$, addition gives $|A|+|B|\ge \kappa(Q)+1$.

Use one black vertex per class in $A$ and one white vertex per interleaved triple. At each white vertex use three edges to the black classes of its three $Q$ cycles. Keep multiple edges. The graph is connected: before the white vertices are added the black classes are the orbits of $b,Q$, and adding the $c$ arrows joins precisely the indicated triples. Its cycle rank is
$$
          d=2t+1-|A|\le |B|-\kappa(c)\le b_1(G).                \tag{1}
$$

For the last inequality impose $x_{ai}=x_i=x_{Qi}$. This leaves $|B|$ variables since conjugation by $c^{-1}$ preserves $Q$ and sends $a$ to $U$. The remaining relations after cancelling $x_i$ have form $x_j x_{c^{-1}j}x_{c^{-2}j}=1$, $j=si$. They agree up to cyclic shift on each $c$ cycle by $x_{c^3j}=x_j$, giving at most $\kappa(c)$ abelian conditions.

## Why three steps are enough

We show that every white vertex belongs to a simple cycle of length at most six, with one possible exceptional graph. Multiple edges already give a cycle of length two. Take a white vertex $w$ with three distinct black neighbours. A step of $s=b c^{-1}$ on names projects on $A$ either to a stationary step or to a directed transition around a white triple in its prescribed $c^{-1}$ order. The $b$ part does not change black class. Every transition at $w$ belongs to a closed walk of three steps because $s^3=1$.

If such a walk uses $w$ just once, its other steps give a route back between distinct neighbours avoiding $w$, of length at most four in the bipartite graph. Taking a shortest route gives a cycle through $w$ of length at most six. If the walk uses $w$ twice, take those transitions consecutively in cyclic order. They follow two successive sides of the directed triangle of distinct black classes, so their endpoints are distinct. If the third step avoids $w$ it gives the same short-cycle conclusion.

Thus in the absence of those cycles, **every** walk using $w$ goes around $w$ three steps in succession. In particular $b$ preserves each of the three $Q$ cycles of $w$ as a set. Indeed after $c^{-1}$ moves a name into a cycle $J$ of that triple, $b$ must leave it in $J$ for the next step to use $w$ again. Only $J$ of the three belongs to that black class, and every member of $J$ occurs as an arrival.
Each $J$ is consequently a whole black class and has no other white neighbour. Connectivity makes this single three-edge star the entire graph.

Outside that exception choose a maximal independent list of binary cycles among the simple cycles of length at most six. Its size is at most $d$, and its union contains every white vertex since every short cycle lies in its span. Each member contains at most three white vertices. This gives $t\le3d$.

In the exceptional star $t=1$. The three black classes are permuted cyclically by $c$, preserved by $b$ and permuted by $s$ in the opposite direction. On them choose rational values $z_1,z_2,z_3$ with sum zero, writing $z(i)$ for the value on the class of $i$. Set $x_{ai}=z(i)$ in additive notation. The last term still agrees with the left since $s^{-1}bs$ fixes every class setwise. The first three terms use the three distinct classes once apiece. Hence $b_1(G)\ge2$, completing the proof in every case.

## Counting

For finite $G$, $t=0$. All cycles of $c$ then have length prime to three, so $c$ is the unique cube root of $Q$ that preserves each of its cycles. In fact $c$ is a power of $Q$. Hence $b,U$ generate a transitive action, since they generate $Q,c,a$ as well. Their cycle incidence graph is connected with $m$ edges and $m+1$ vertices. Recording the cyclic orders at its two types of vertices as a rooted ordered tree costs exponentially many choices. They recover $b,U$ and therefore $c,a,s$.

More generally, for transitive $b,c$ and $b_1(G)\le h$ the [interleaving count](three-cyclic-rotations-over-the-long-seven-block-return.md#registering-the-cube-cycles-of-a-commutator) now gives $C^m(1+h)^{O(h)}$ simultaneous classes.

[Checks of the two ranks, short cycles and rational characters](verify_cube_interleaving_rank.py)
