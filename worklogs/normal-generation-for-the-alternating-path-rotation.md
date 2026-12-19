# Normal generation for the alternating-path rotation

In the [one-layer four-cycle action of the cubic mother](two-four-cycle-rotations-in-the-cubic-mother.md#one-matching-in-a-full-cyclic-order), the word test holds for **every** matching satisfying the alternating-path hypothesis. The remaining cycle-count test selects precisely the noncrossing matchings. For a fixed numerical cycle $\tau$ on $n=2m+1$ indices and fixed endpoint $f$, this gives exactly $\operatorname{Cat}(m)$ passing matchings.

Let $\pi$ be an involution whose unique fixed point is $f$. Write $i^+=\tau i$, $i^-=\tau^{-1}i$ and $J_0=\tau\pi\tau^{-1}$. Assume first that $\pi,J_0$ form one alternating path. Conjugation by $\tau^{-1}$ identifies this with the original hypothesis for $\tau^{-1}\pi\tau,\pi$. Allow the single-vertex path when $n=1$.

## Cycles before and after the join

On the four roles $A,B,a,b$ the unjoined permutation $V_0$ has restrictions $\tau\pi\tau^{-1},\pi,\tau^{-1}\pi\tau,\pi$. Put $V=(A_{f^+}\ a_f)V_0$. The indicated marks are on separate $V_0$ cycles, so $c(V)=4c(\pi)-1=2n+1$.

The $V_0U$ cycles, one per index $i$, are
$$
               (A_i,\ B_{\pi i},\ a_{i^-},\ b_{\pi i^-}).
$$
For $V_0W$ interchange the roles $B,b$ in this list. The two arrival marks of the join occupy opposite positions in the cycle at $i=f^+$ in both lists. Thus $c(VU)=c(VW)=n+1$. For connectivity, contract each four-cycle of $U$ to its $A_i$ index. The $V_0$ arrows between these indices realize precisely $\pi,J_0$, and exchanging the two arrivals inside the single $U$ block of $f^+$ leaves this graph unchanged. The same holds for $W$. Hence $(V,U),(V,W)$ are connected and their cycle sums are $4n+2$.

Put $v_i=[i]_{\tau\pi}$. Then $v_{\tau\pi i}=v_i$ and $v_{\pi i}=v_{i^+}$. Use $u$ for letters on $V\nu$ cycles and $s$ for letters on $VU$ cycles. Before the join, the $V_0\nu$ restrictions are $\tau\pi,(\tau\pi)^{-1},\tau^{-2}(\tau\pi)\tau^2,(\tau\pi)^{-1}$. All $u$ letters on the joined system therefore have the forms
$$
    u_{A_i}=A(v_i),\qquad u_{B_i}=B(v_i),\qquad
    u_{a_i}=C(v_{\tau^2 i}),\qquad u_{b_i}=D(v_i),
$$
with a single identification $A(v_{f^+})=C(v_{\tau^2 f})$. In particular $c(V\nu)=4c(\tau\pi)-1$.

On the unsplit $VU$ blocks the names are
$$
  s_{A_i}=x_i,\qquad s_{B_i}=x_{\pi i},\qquad
  s_{a_{i^-}}=x_i,\qquad s_{b_i}=x_{\tau\pi i}.
$$
The two digons at $i=f^+$ store a separate $y$ in the second digon, so the only exceptions are $s_{a_f}=s_{b_f}=y$. Normalize $A(v_f)=x_f=1$.

## Eliminating the letters

Use [equation (1) of the common presentation](the-dual-words-and-the-fixed-involution-of-the-four-cycle-action.md#the-common-equations). Its equivalence to the complete marked word system only uses the connected plane pair $(F'C,C)$, which follows here from $(V,U)$. Thus this calculation also applies when $c(V\nu)\ne c(V)$. We are testing the word group alone until the final cycle count.

The equality of the first and third entries of the first line gives
$$
                         A(v_i)=C(v_{i^+})
$$
by right cancellation of $x_i$ whenever $i\ne f^+$. At the omitted index the same equality already holds by the $V\nu$ identification. Applying it at $\pi i$ also gives $A(v_{i^+})=C(v_i)$. The pairs $v_i,v_{i^+}$ connect all vertices because $\tau$ is full. The fixed point $f$ gives $v_f=v_{f^+}$ and identifies $A(v_f)$ with $C(v_f)$. Propagating along these pairs now gives $A=C=1$ everywhere. At $i=f^+$ the first line consequently restores $y=x_{f^+}$, so all four uniform formulas for $s$ now hold.

The first and second entries on that line give $x_i=B(v_i)x_{\pi i}$. Applying $\pi$ again shows that $B(v_{i^+})=B(v_i)^{-1}$. At $i=f$ this equation of words gives the pin $B(v_f)=1$ by cancellation of $x_f$. Connectivity then gives $B=1$ and $x_{\pi i}=x_i$.

The second line of the common presentation reduces to
$$
                       D(v_i)x_i=x_{J_0 i}.
$$
Here $v_{J_0 i}=v_{i^-}$, so $D(v_i),D(v_{i^-})$ are inverses. The fixed point $f^+$ of $J_0$ gives $D(v_{f^+})=1$. The pairs $v_i,v_{i^-}$ again connect all vertices. Thus $D=1$, and $x$ is constant on both the $\pi$ and $J_0$ edges. The alternating path and $x_f=1$ kill every $x$. These cancellations take place in the presented group and establish triviality without abelianization.

## Exactly which matchings pass

The remaining condition $c(V\nu)=c(V)$ says $c(\tau\pi)=m+1$. Starting from the full $\tau$, multiplication by the $m$ disjoint transpositions of $\pi$ can reach this maximum precisely when all of them split cycles. Two crossing pairs can be applied first and then give a split followed by a join. For a noncrossing system the first pair separates the remaining pairs into its two arcs and induction gives a split at every step. This proves the equivalence.

Every such noncrossing $\pi$ satisfies the alternating-path hypothesis. Put $s=\tau\pi$. On the $m+1$ cycles of $s$ the $m$ nonfixed $\pi$ edges form a connected tree since $\langle s,\pi\rangle$ contains $\tau$. The fixed dart $f$ is at its root. In the graph of $\pi$ and $s^{-1}\pi s$, the path endpoints $f,s^{-1}f$ project to the same root. Each component therefore projects to a closed walk in the tree. Every tree edge has exactly two traversals available across all components, one from each matching. A closed walk crosses a tree cut evenly, so the component containing the $\pi$ edge at any nonfixed $i$ must also contain the translated edge at $s^{-1}i$. In particular $i,s^{-1}i$ lie in the same component. These links connect every $s$ cycle, including the root cycle with just its link at $f$ omitted. Connectivity of the tree puts all darts in one component. Since $\tau=s\pi$, conjugation by $\pi$ identifies this pair of matchings with $\pi,\tau^{-1}\pi\tau$.

Cutting the numerical order at $f$ leaves $2m$ sites, giving the stated Catalan count. The restriction of $V$ to the $B$ marks still recovers $\pi$. With $\tau,f$ fixed, common renaming of the indices gives no further identifications since a power of $\tau$ fixing $f$ is the identity. In particular, the crossing members of the alternating-path family already have trivial word group. They fail the numerical cycle count.
