# The dual cube equations for the first transport

In the [two-transport actions](two-cubic-transports-over-the-same-split-coefficients.md) of $\Gamma=A_4*_{C_3}S_3$, fix a rigid relative triple $s,B,U$ of [type $(1,1,1)$](triangular-orbits-of-the-second-cubic-transport.md) on each $\langle U,B\rangle$-orbit. Assume $s$ fixes every $U$ singleton. This includes the [factorial family](factorially-many-inequivalent-rigid-second-cubic-transports.md). Use right actions throughout. Write
$$
 X=B^{-1}sB,\quad r=sXs,\quad D=rs=sX,\quad A=D^{-1}B,\quad C=U^{-1}B,
 \qquad T=XsX,\quad H=XUX.
$$
All computations below are over $\mathbb F_3$. A character assigns additive labels to arrows. Write $x_i$ for the label of $A$ at $i$. For any outer coefficients $\ell,J$ satisfying the numerical hypotheses put $Y=A\ell$ and take the distinguished $Y$ singleton to be 0.

**Theorem.** Characters of the full word group correspond bijectively to vectors $x$ alone satisfying the following rules. First compute
$$
 F_i=x_i+x_{iJY}+x_{iJY^2}-[iJ=0]x_0,\qquad
 m_i=F_i-x_i+x_{iT}.
$$
Require
$$
 F_{iT}=-F_i,\qquad
 F_i+F_{iH}+F_{iH^2}=0,\qquad
 m_{iH}=m_i.                                                     \tag{1}
$$
Every such vector has a unique lift to the labels on all seven residues. In particular vanishing of the kernel is necessary for the group test.

One may add any disjoint sets preserved by $B$ on which $U=s=1$ numerically, including passive triples of type $(3,0,0)$. Use (1) on the original sites only. On each added set the first equation makes $U=1$ with labels since $r=s=1$ there. Thus $C=A=B$ with labels and $V=A^2$. Replace (1) there by $F_i=x_i+x_{iB}+x_{iB^2}$. The formula using $Y,J$ continues to hold everywhere, including if these permutations mix the two kinds of sites.

Before the equation involving $Y,J$, consider $F$ independent. On $13n$ sites from the thirteen-site substitution the choices are precisely $11n$ dimensions of $x$ and two independent parameters per chart on average. Indeed $x_i-x_{iT}$ must sum to zero on each $H$-triple. The triples come in $2n$ exchanged pairs, with one independent equation per pair. The anti-invariant $m$ is constant on each triple with opposite values on its partner. Thus (1) tests the outer coefficients against known subspaces, even when the pairs connect different charts.

## The first equation as a difference of three labels

Start from the [two labelled equations](the-exact-quotient-by-the-first-copy-transport.md). Until the end keep $F_i$ equal to the label of $AV$ at $i$, where $V=XC^2U^2X$ and $U=DAC^{-1}$ with labels. The numerical permutation of $AV$ is the identity. Use
$$
 R=Us,\qquad G=sCVsrC^{-2}s,\qquad GrG^{-1}=R .
$$
This forces $R^2=1$ with labels. Denote the labels of $U,U^3,C^3$ by $u_i,\mu_i,\gamma_i$. We have
$$
 u_{iUs}=-u_i,\qquad \mu_{is}=-\mu_i,\qquad
 \mu_{iU}=\mu_i,\qquad \gamma_{iC}=\gamma_i.
$$
By $C^2U^2=C^{-1}C^3U^{-1}U^3$,
$$
              F_i=x_i-x_{iT}+\gamma_{iXU}+\mu_{iX}.                 \tag{2}
$$
Indeed $A X B^{-1} X$ contributes the difference of $x$ labels since numerically $A X B^{-1}=X$ and $XD=T$.

Put $K=AV$ with its labels and $L=XUsX$. From $G=R(D^{-1}KD)C^{-2}s$ we get
$$
       R=(D^{-1}KD) C^{-2} X C^2 (D^{-1}KD)^{-1}.
$$
Compare labels starting at $j=iXU$. The two outside factors contribute $F_{iL}-F_{iTL}$ since $jR=iTXU$. The middle is $C^{-3}(CXC^{-1})C^3$. Relative to $R$, the contribution of $CXC^{-1}=U^{-1}BXB^{-1}U$ is $x_{iT}-x_i-\mu_{iX}$. Combining with (2) gives
$$
               F_i-F_{iL}+F_{iTL}=\gamma_{iTXU}.                   \tag{3}
$$
Given $R^2=1$ this comparison is reversible.

## Why the cube labels vanish

Write $f_j=F_{jX}$. Equations (2) and (3) give
$$
 f_j+f_{js}=\gamma_{jU}+\gamma_{jsU},\qquad
 f_j-f_{jUs}+f_{jU^{-1}}=\gamma_{jU^{-1}s}.
$$
Eliminating $f_{jUs}$ shows
$$
 f_j+f_{jU}+f_{jU^2}
     =\gamma_{jU^{-1}s}+\gamma_{jU^{-1}}+\gamma_{js}.
$$
In particular $\gamma_t-\gamma_{tU^{-1}s}$ is constant on each $U$-triple. To see this put $t=jU^{-1}$ and subtract $\sum_{a=0}^2\gamma_{jU^a s}$ from both sides.

Here is the useful duality. Let $\lambda$ vary through the relative labels on $U$ satisfying the reflection and cube of $U$. Thus $\lambda_{jUs}=-\lambda_j$ and the labels sum to zero on each triple. With $B$ fixed and pure, the map to the labels of $C^3$, one coordinate per $C$-triple $O$, is
$$
                \lambda\longmapsto
              \left(-\sum_{i\in O}\lambda_{iU^{-1}}\right)_O .
$$
There is no constraint at a fixed point of $C$ in characteristic three. Relative rigidity gives injectivity. The dimensions agree since each reversed $U$-triple gives one variable, each exchanged pair gives two, and the two permutations have equal numbers of triples. So the map is onto.

Now $\gamma$ vanishes at every $C$ singleton and gives one value per $C$-triple. Pairing it with the displayed map gives $-\sum_j\gamma_{jU}\lambda_j$. Twice the sum without the minus sign is
$$
               \sum_j(\gamma_{jU}-\gamma_{js})\lambda_j=0,
$$
using the reflection and the constancy just proved. Consequently **every full character already satisfies the labelled cube of $C$** using just the first equation.

## Reconstructing the eliminated labels

With $\gamma=0$, (2) gives $m_i=\mu_{iX}$ and anti-invariance of $F$. Equation (3) now gives the triple sum in (1). The second labelled equation states $x_{jY}+x_{jY^2}-[j=0]x_0=v_{jJ^{-1}A}$ for the labels $v$ of $V$. At $j=iJ$ this says exactly that $F$ has the value in the theorem.

Conversely take $x,F$ satisfying (1) and prescribe $\mu_j=m_{jX}$. The latter is constant on $U$-orbits and changes sign under $s$. Choose $u$ with these triple sums and $u_{jUs}=-u_j$. On a pair of exchanged triples, put the desired sum on one arrow of the first triple and zero on its other arrows, then reflect. On reversed triples and singletons the desired sum is zero and all labels there can start at zero. Put $C=U^{-1}DA$ with the resulting labels. Adjust $u$ by the unique relative vector $\lambda$ killing the resulting labels on $C^3$, using the isomorphism above. This leaves $\mu$ unchanged. Equation (2) recovers the prescribed $F$, and (3) follows from (1). This proves existence and uniqueness.

The characteristic matters. Before imposing the shortened row one can label every arrow of $A,C$ by the same element $g$ of an arbitrary group. Then $U$ has trivial labels, $V$ has constant label $g^2$, and $G$ has constant label $g$. The first equation holds even when $g^3\ne1$.

[Direct comparison with the two original word equations](verify_dual_cube_equations.py)
