# A full fibre cycle and a noncyclic lift in the positive sequence test

Use the [positive sequence test](positive-products-along-a-sequence-of-permutations.md).
Take $m$ base names and $d$ fibre labels $t\in\mathbb Z/d$,
with $\delta(t)=t+1$. Permutations act rightmost first. Write
$\bar P_j$ for the base sequence and $\bar\pi=\bar P_0$.
Take arbitrary fibre maps $\eta_i$ over the first permutation,
with $\bar\pi(0)=0$ and $\eta_0(0)=0$. Use a single additional
$\delta$ in one transition $P_{s+1}P_s^{-1}$, at the base
source $\bar P_s(\lambda)$. Thus
$$
   P_j(i,t)=(\bar P_j i,\delta^{[j>s,\ i=\lambda]}\eta_i t)
               \qquad (0\le j\le k).
$$
Here $\bar P_k=\bar g\bar\pi$. The required full cycle
$g=P_kP_0^{-1}$ advances by $\bar g$ and applies $\delta$ at
$\bar\pi(\lambda)$. Its fullness follows on taking $m$ steps.
The length sum for the increments is automatically $md-1$.
Without the extra step each base cycle gives $d$ cycles. On the
one affected base cycle all $d$ become one, so the length is
$d(m-1)+(d-1)$. The remaining permutation condition is that the
product of the $k$ fibre steps along each base row be $\delta$
on the row starting at $\bar\pi(\lambda)$ and the identity on
the others.

For fixed base data and location of the extra step the naming
by the full cycle starting at $(0,0)$ is independent of every
$\eta_i$. Indeed $g=P_kP_0^{-1}$ just described does not use them.
Consequently each $\eta_i$ can be read in the prescribed names
from $P_0$, with no loss in the count.

## A stabilizer test

Put $G=\langle\delta,\eta_i\rangle$ on the fibre. At a pass
the stabilizer $G_0$ is normally generated within itself by $\eta_0$.
Indeed set
$$
                  z_{i,t}=\delta^{-t}\eta_i^{-1}\delta^{\eta_i t}.
$$
These elements fix zero. They generate $G_0$ by rewriting any loop
at zero in the generators of $G$ using the path $\delta^t$ to each
$t$. A forward $\eta_i$ step gives the inverse of the displayed
generator, and $\delta$ steps have trivial rewrite. In every
lifted product the displayed assignments telescope, since the extra
$\delta$ steps have trivial rewrite and the whole permutation of
each row is the prescribed power of $\delta$. Thus imposing the
pin kills all these generators modulo the normal closure of
$\eta_0$. In particular if $\eta_0=1$ then every $\eta_i$ is
a power of $\delta$.

## A dihedral solution of every fibre size

Take $m=k=4$ and give permutations by image lists.
$$
 \bar\pi=(0,3,1,2),\qquad U=(1,0,2,3),\qquad
 \bar g=(1,2,3,0),\qquad
 (\bar P_0,\bar P_1,\bar P_2,\bar P_3)
       =(\bar\pi,U\bar\pi,\bar g\bar\pi,\bar g\bar\pi).
$$
The increments have lengths $1,2,0,0$. Take $s=\lambda=0$ and
$$
             \eta_0(t)=-t,\qquad
             \eta_1(t)=\eta_2(t)=\eta_3(t)=1-t.
$$
The three later steps all apply $y(t)=1-t$ independently of
the base input. Thus the product of all four steps acts on
the fibre by $\delta$ at input 0 and trivially elsewhere.
On the base the successive lists of four visited labels are
$(0,0,1,0),(1,3,2,2),(2,1,3,3),(3,2,0,1)$, with final outputs
$1,2,3,0$. The prescribed full order starting at $(0,0)$
has name $4t$ at $(0,t)$ and $4(t-1)+i$ modulo $4d$ at $(i,t)$
for $i>0$. For $d\ge3$ the generated fibre group is dihedral
of order $2d$, including two distinct noncommuting reflections.

Denote the letters on the four base names by $A_t,B_t,C_t,D_t$.
The pin is $A_0=1$. The positive relations are
$$
 \begin{array}{ll}
   A_t A_{-t} B_{t+1} A_{-t}=1 & (t\ne0),\\
   B_t D_{y t} C_t C_{y t}=1,\\
   C_t B_{y t} D_t D_{y t}=1,\\
   D_t C_{y t} A_t B_{y t}=1 .
 \end{array}
$$
The last relation at $t$ and the second at $y t$ give $C_t=A_t$.
The second at $y t$ then gives
$A_t B_{y t}D_t=A_{y t}^{-1}$, so the third gives $D_{y t}=A_{y t}$.
Consequently $B_t=A_{y t}^{-1}A_t^{-1}A_{y t}^{-1}$.
The first relation reduces to $A_t=A_{t+1}$ for $t\ne0$,
so the pin makes the group trivial.

In fact the fixed base and this location of the extra step force
the indicated fibre maps already by the permutation condition
and $\eta_0(0)=0$. Write $a,b,c,d'$ for those maps. The four
conditions, with later steps on the left, are
$$
  a b\delta a^2=1,\qquad c^2 d' b=1,\qquad
  (d')^2 b c=1,\qquad b\delta a c d'=1 .
$$
From the second and fourth one gets $c=\delta a$, and then the
third gives $d'=c$. It follows that $b=c^{-3}$. The first becomes
$a c^{-2}a=1$, so $c^2=a^2$ and $a\delta a^{-1}=\delta^{-1}$.
Since $a$ fixes zero this is exactly $a(t)=-t$.
Thus the example realizes noncyclic monodromy without a choice
of independent fibre permutations at fixed coefficients.

[Checks](verify_imprimitive_sections.py) include naming by the full product, recovery of the sections and direct substitution in the original words.
