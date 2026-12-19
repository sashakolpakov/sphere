# The dual words and the fixed involution of the four-cycle action

Use [the four-cycle rotations](two-four-cycle-rotations-in-the-cubic-mother.md) of the three-bank construction for $\Lambda=S_3*_{C_2}S_3$. Continue to write $i^+=\tau i$ and $i^-=\tau^{-1}i$, with $V$ an arbitrary permutation of the marks. Products act on the rightmost argument first. Put
$$
 X=VU,\qquad J=\prod_i (A_i\,a_i)(B_i\,b_i),\qquad
 K=U^{-1}\nu=\prod_i(A_i\,b_i\,a_{i^-}\,B_{i^+}).
$$
Multiplication gives $U^{-1}W=J$ **independently of $\tau$**. In particular
$$
                V=XU^{-1},\quad VW=XJ,\quad V\nu=XK.
$$

As in the original test require $(V,U),(V,W)$ connected at cycle equality and $c(V\nu)=c(V)$. Write $f=c(V)$ and $g=c(X)=c(XJ)=3n+2-f$. Two normalized presentations for the same group will give at most
$$
                    \min(f-1,g-1)\ \le\ \lfloor 3n/2\rfloor
$$
generators on every possible pass. When $f=2n+1$ the second count is $n$.

## The common equations

Use letters $u_j$ constant on cycles of $XK$ and $s_j$ constant on cycles of $X$, each normalized to one on one chosen cycle of its own kind. The following $3n$ equations present the exact group from the marked words.
$$
\begin{aligned}
 u_{A_i}s_{A_i}&=u_{B_i}s_{B_i}=u_{a_{i^-}}s_{a_{i^-}},\\
 u_{b_i}s_{a_{i^-}}&=u_{a_{i^{--}}}s_{b_{i^-}} .                 \tag{1}
\end{aligned}
$$
To see this, return to the expanded table $(F',C,D)$ in the original test. The word increments $u_{Cj}^{-1}u_j$ on the $C$ edges have trivial reversed products around $F'$ precisely when they are $s_{Cj}s_j^{-1}$ for potentials on $F'C$. This follows from [the rotation-system lemma](two-plane-charts-for-unrestricted-dihedral-returns.md#recovery-of-potentials-on-a-rotation-system) for the connected pair $(F'C,C)$. A normalized potential is unique and is read by a tree path, so adding it is an invertible presentation change. The following entries are the marks at the start of the paths containing the two ends of the indicated $C$ edge.
$$
\begin{array}{c|cc}
 \text{first end}&F\text{ marks for }u&F'C\text{ marks for }s\\\hline
 A_i/1&(A_i,B_i)&(A_i,B_i)\\
 A_i/2&(B_i,a_{i^-})&(B_i,a_{i^-})\\
 A_i/3&(b_i,a_{i^{--}})&(a_{i^-},b_{i^-})
\end{array}
$$
Substituting gives exactly (1), without abelianization.

## The dual presentation

Use the first column of mark pairs in the table to make a graph on the $XK$ cycles. If this graph is disconnected, assigning independent values to its components with all $s=1$ gives a free quotient of positive rank. Otherwise take just one $s$ per $X$ cycle, with one set to one. Read the following factors **forwards** on the $XJ$ cycles, omitting one cycle.
$$
\begin{array}{c|l}
 A_i & s_{A_i}s_{a_{i^-}}^{-1}s_{b_i}s_{a_i}^{-1}\\
 B_i & s_{B_i}s_{A_i}^{-1}\\
 a_i & s_{a_i}s_{B_{i^+}}^{-1}\\
 b_i & s_{a_{i^-}}s_{b_{i^-}}^{-1}
\end{array}                                                        \tag{2}
$$
These are $g-1$ relators on $g-1$ generators.

Indeed the connectivity test is exactly connectivity of $(F,C)$. Its product $FC=F'D$ has return $VW=XJ$ and every cycle meets the marks. Hence $f+10n+g=13n+2$ proves plane equality. Integrating $u_j^{-1}u_{Cj}=s_j s_{Cj}^{-1}$ on this chart gives the forward product test and recovers the normalized $u$ uniquely. From $A_i$ the nontrivial factors arise at $A_i/1,A_i/2,b_i/2$, in that order. From $B_i,a_i,b_i$ they arise at $B_i/1,a_i/1,A_i/3$ respectively, giving (2).

## A second test on four-cycles

A pass also requires $(X,K)$ to be connected and plane. Its cycle sum is already $g+n+f=4n+2$. For connectivity, take any function constant on the orbits of $(X,K)$. Use its values for $u$, their inverses for $s$, choosing the same root site for both. The first row of (1) holds automatically. In the second row $b_i,a_{i^-}$ belong to the same $K$ cycle, as do $a_{i^{--}},b_{i^-}$. Thus the assignment solves all equations. A nonconstant assignment would witness failure.

This gives a second counting bound at the ends of the range. For fixed $n,f$, the inventory up to common renaming of the indices is at most
$$
                        C^n \min\{(f-1)!,(g-1)!\}.                 \tag{3}
$$
For the first bound record the connected plane pair $(V,U)$. For a fixed $V$ count the choices of $W$ making another connected plane pair. The abstract pair $(V,W)$ has exponential inventory by the ordered tree count. The isomorphism between the two copies of $V$ costs at most $f!$ times the product of the cycle lengths, which is exponential apart from the factorial. Mark the four roles. Now $U$ gives $A_i\mapsto B_i$, and $W$ gives $B_i\mapsto A_{i^+}$, determining $\tau$. All other identifications follow. Absorb the factor $f$ into the exponential. For the second bound use $(X,U^{-1}),(X,K)$ in just the same count. The first pair is connected plane since $XU^{-1}=V$. The map $K$ sends $A_i$ to $b_i$ and $U$ sends $b_i$ to $A_{i^+}$, again recovering $\tau$.

## A shorter local system

One can also eliminate both types of potentials in (1) if $(X,K)$ is connected. Use $t_i,y_i$ as the values of $h_j=u_j s_j$ on $(A_i,B_i,a_{i^-})$ and $b_i$, respectively. Choose a single mark as the common root and normalize its $h$ to one. Set $H_i=h_{X a_{i^-}}$. Then the exact equations are
$$
 \begin{aligned}
 y_i &= H_i t_i^{-1} H_{i^+},\\
 1 &= t_i^{-1}h_{X b_i} H_{i^+}^{-1}h_{X B_{i^+}}
                       t_{i^+}^{-1}h_{X A_i}.                    \tag{4}
 \end{aligned}
$$
One second-line word can be omitted.

In fact $XK$ fixes the $u$ values and $X$ fixes the $s$ values. It follows that
$$
               h_{XK j}=u_j s_{Kj}.
$$
In particular $H_i=u_{b_i}s_{a_{i^-}}$. At index $i^+$ the last equation in (1) becomes
$H_{i^+}=u_{a_{i^-}}s_{b_i}=t_i H_i^{-1} y_i$, the first equation of (4).

For completeness the consistency condition on the $h$ variables is exactly that the forward products of $h_j^{-1}h_{XKj}$ around $K$ cycles equal one. To show sufficiency, form a bipartite graph with vertices the $X$ and $XK$ cycles, with rotations $X^{-1},XK$ and edges labelled $h_j$ directed from the second type to the first. The successive pairs of steps from an $X$ vertex read $h_j^{-1}h_{XKj}$ and continue at $Kj$. This is a connected plane rotation system because the product is $K$. Thus the cyclic products except one recover normalized vertex potentials, as in the rotation-system lemma, giving $h_j=u_j s_j$. For both normalizations use the edge with $h=1$. Expanding the consistency word starting at $A_i$ gives
$$
 t_i^{-1}h_{X b_i} y_i^{-1} H_i t_i^{-1}h_{X B_{i^+}}
                                  t_{i^+}^{-1}h_{X A_i}.
$$
Cancel by the first equality of (4) to obtain the second. If $X$ sends all $a$ marks to $b$ marks, all $H_i$ are $y$ letters, and the first equations eliminate all $t$ after normalizing a $y$. If it sends none to $b$, they instead eliminate all $y$ after normalizing a $t$. Both cases leave $n-1$ generators.

[Checks of the two presentations and ordered local equations](verify_dual_four_cycle_words.py)
