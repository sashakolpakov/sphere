# Four active sites per copy in the flag mother

Work in $\Gamma=A_4*_{C_3}S_3$ with the [three-block Schreier action](reading-the-twisted-square-error-around-its-cycles.md). Permutations compose rightmost first. We reduce the entire [five-site substitution](how-many-new-relations-can-a-coarser-prefix-supply.md#repeating-the-gain-with-arbitrary-permutations-on-copies) with a full copy cycle to the following count. No choice of a common full cycle is required in the test.

Choose an $m$-cycle $t$ and a permutation $T$ of $4m$ sites. Set
$$
 \Sigma=\prod_i(a_i\, b_i\, c_i\, d_i),\qquad
 J=\prod_i(b_i\,c_i),\qquad
 L=(t^{-2},t,t^2,t^{-1}),\qquad P=L\Sigma^{-1}.
$$
The four entries of $L$ act on the respective lists $a,b,c,d$. Label $i\to ti$ by a free letter $g_i$. Label powers by products in walking order, using inverse labels for inverse steps. Only the $L$ steps carry labels.

Write $c$ for cycle count and $|R|$ for transposition length. Require
$$
 \langle\Sigma,T\rangle\ \text{transitive},\qquad
 c(T)+c(\Sigma T^{-1})=3m+2,\qquad |TJ|=|T|+m.                \tag{1}
$$
Read one word around each cycle of $PT^{-1}$ and take these words as relators on the $m$ letters $g_i$. Count a pair if the presented group is trivial.

For the number $F_m$ of such $T$ at a fixed $t$ we have
$$
                         S_{30m}\ \ge\ F_m/(48m).             \tag{2}
$$
For fixed $T$ and varying full $t$ the analogous denominator is $192m$. More generally one can count simultaneous conjugacy classes under permutations of copies and divide by 48.

## Necessity and sufficiency

On five sites per copy take $Y=(0\,1)(2\,3)$, $Z=(0\,1\,3\,4)$ and $D$ given by $(0\,1\,4\,2)$ with outgoing powers of $t$ equal to $(0,-1,-2,1,2)$ in numerical order. Identify $(a,b,c,d)$ with residues $(0,3,2,4)$. On those sites $ZY^{-1}=\Sigma$, $DY^{-1}=P$, with the specified labels. Both permutations fix the remaining $m$ sites of residue 1. Also $D^2=YDZ$.

The pair $P,\Sigma$ has just one orbit on the active sites since it generates $L$, acting by $t$ on the $b$ list. The group $\langle D,Y,Z\rangle$ is transitive on all $5m$ sites. Thus in the [rank theorem](how-many-new-relations-can-a-coarser-prefix-supply.md) we have $d=m+1$ and $a=1$. For any passing coarsening $K$, put $\widetilde T=KY^{-1}$. Equality $d-b=a-l$ forces $l=1$ and $b=d$. In particular $\widetilde T$ must fix every site of residue 1. Write $T$ for its restriction.

Conversely extend $T$ by those fixed points and set $K=\widetilde T Y$. The $m$ transpositions $(0_i\,1_i)$ join isolated sites, so $Y\le K$ in transposition length precisely when the last condition of (1) holds. Under this condition $Y$ preserves every $K$-cycle as a set. Consequently $\langle K,Z\rangle$ has the orbits of $\langle Y,Z,\widetilde T\rangle$, which project exactly to those of $\langle\Sigma,T\rangle$ after deleting residue 1. Now
$$
 c(K)=c(T)-m,\quad c(Z)=2m,\quad c(ZK^{-1})=m+c(\Sigma T^{-1}).
$$
For the transitive pair, $c(K)+c(Z)+c(ZK^{-1})=5m+2$ is precisely the remaining condition of (1). This is equivalent to existence of a [common full cycle above both prefixes](a-full-clock-for-the-unrestricted-nine-comparison-count.md#construct-the-clock-using-transpositions). The five-site substitution gives the stated presentation, since the deleted fixed points have empty words.

Choose any such full cycle for the transfer. Each oriented colour reading recovers $Y,Z,D,K$ up to simultaneous conjugacy. In each $\langle Y,Z\rangle$ orbit the unique fixed point of $Z$ is 2, with $Y(2)=3$ distinguishing the other sites via $Z$. We recover all five lists, $t$ from $D$ on residue 3, and $T$ from $K$. The centralizer of fixed $t$ has size $m$. For fixed $T$ simultaneous copy renamings preserving it centralize the transitive pair $\Sigma,T$, so there are at most $4m$ of them. This proves the losses in (2).

## Two cyclic orders and words of length at most three

Take any full cycle $s$ on the copies and let $T_0$ act by $s$ on the $b$ list alone. Put $T=\alpha T_0$ and define
$$
       A=\Sigma T_0^{-1},\qquad H=P T_0^{-1}.
$$
Both are full. In cyclic order of $s^{-1}$ on $i$ their successive blocks are
$$
 \begin{array}{c|cccc}
 A & c_i & d_i & a_i & b_i\\
 H & a_{t^{-2}i} & d_{t^{-3}i} & c_{t^{-1}i} & b_i .
 \end{array}
$$
Consider all $T$ extending $T_0$ in transposition length. Every passing $T$ in this class satisfies
$$
    \alpha\le A,\qquad \alpha\le H,\qquad
    \text{each cycle of $\alpha$ contains at most one site from the union of the $b,c$ lists}.      \tag{3}
$$
Indeed $T_0J$ has a single cycle on those two lists and fixes the rest. Thus $|\alpha T_0 J|=|\alpha|+|T_0|+m$ is equivalent to the last condition, by joining cycles with a shortest transposition decomposition of $\alpha$. Conversely this condition implies both length equalities. Both $\langle\Sigma,T\rangle$ and $\langle P,T\rangle$ are transitive since $T$ extends $T_0$. Equation (1) gives $\alpha\le A$, and the necessary equality $c(P)+c(T)+c(PT^{-1})=4m+2$ from the rank theorem gives $\alpha\le H$. Here $c(P)=m$.

Under (3), take the following values on the sites.
$$
     f(b_i)=1,\quad f(c_i)=g_i,\quad f(a_i)=g_i g_{ti},\quad
     f(d_i)=g_i g_{ti}g_{t^2 i}.
$$
**The group has exactly the presentation on $g_i$ requiring $f$ to be constant on each $\alpha$-cycle.** In particular $|\alpha|\ge m$ is necessary, by abelianization.

To see this, starting at a $b$ site and reading $H$ through the arrival at $x$ gives $f(x)^{-1}$, by the displayed blocks. The $H$ word is freely trivial. Factor $\alpha^{-1}$ into a shortest product of transpositions. Right multiplication of $H$ by each successive factor splits a cycle, since $\alpha\le H$. The label of an arrow continues to depend only on its destination. At a split $(x\,y)$, the new words read the two complementary segments from just after one endpoint through the other. They imply the old word, and modulo all previously imposed identifications they are $f(x)f(y)^{-1}$ and its inverse up to cyclic order. Indeed after each identification the arrow from $z$ to $w$ still has value $f(z)f(w)^{-1}$ in that quotient. This proves the claim by induction. Every pair of sites in each $\alpha$-cycle is joined by the edges of the factorization. Finally, the $b$ order retained by $T$ after deleting all other sites is $s$, so counting the passing $(s,\alpha)$ for fixed $t$ counts distinct $T$.

## A twisted cube with two common prefixes

For permutations $y,z\le s$ on the copies, take any solution
$$
                         t^3=y t^2 z.                         \tag{4}
$$
Here $t$ can have **arbitrary cycle type**. Take $\alpha=\prod_i(d_i\,a_{zi})$. The first order in (3) on these sites alternates $d_i,a_i$ in order $s^{-1}$. In the other order the alternating lists are $a_{t^{-2}i},d_{t^{-3}i}$ and the matching takes the second list to the first by $t^2 z t^{-3}=y^{-1}$. Thus the two prefix conditions in (3) are exactly $z\le s$ and $y\le s$. Indeed in the first order the cut successor has $c(z)+c(s^{-1}z)$ cycles, and in the second it has $c(y)+c(s^{-1}y)$ cycles. The omitted singleton sites simply subdivide the cycles. The last condition of (3) is automatic.

Test (4) on the labelled $t$ with unlabelled $y,z$. The presentation above becomes
$$
             g_i g_{ti}g_{t^2 i}=g_{zi}g_{tzi}\quad\text{for every }i.       \tag{5}
$$
All sufficiency arguments still apply for arbitrary $t$, since transitivity and the common full cycle for $K,Z$ used only $\Sigma,T$ and the count argument can use the recovered $s$. Thus for $s$ fixed, the number of triples $(y,z,t)$ satisfying (4) with trivial group (5), divided by $48m$, bounds $S_{30m}$ from below. Both $z$ and $s$ are visible in $T$, and (4) determines $y$.

On any pass $t$ preserves each orbit of $\langle y,z\rangle$. Indeed assign one independent letter $w$ to each orbit and let $g_i=w_{[i]}^{-1}w_{[ti]}$. Equation (4) makes (5) telescope. This forces $[i]=[ti]$. For instance, if $y,z$ are involutions, put $p=t^2 z t^{-2}$, so $t=yp$ and $yty=t^{-1}$. Then $z=t^{-2}y t^3=y t^5$, hence $t^5=yz$. In each orbit of $y,z$ the permutation $yz$ has at most two cycles because $y$ inverts it. A fifth root within the orbit must preserve each cycle, since a fifth root permutes those cycles with order dividing five. It is then a rotation of each, uniquely determined when the fifth root exists. Thus in this case each pair admits at most one passing $t$.

[Check against the original three Schreier returns](verify_four_active_sites.py)
