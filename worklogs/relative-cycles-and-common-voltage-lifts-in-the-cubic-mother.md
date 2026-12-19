# Relative cycles, orthogonal comparison and common cyclic lifts in the cubic mother

Use the [index-six subgroup of the cubic mother](the-intermediate-ranks-of-the-universal-two-square-subgroup.md).
Let $Q,K$ be roots for the same $Y,Z$ on $n$ names, with
permutations composed rightmost first. For $D=Q,K$ write
$$
 D^2=YDZ,\qquad G_D=\langle x_i\mid x_i x_{Di}=x_{Zi}\rangle,
 \qquad M_D=I+P_D-P_Z ,
$$
where $(P_D f)_i=f_{Di}$. Thus $P_D P_E=P_{ED}$. A full pass
means $G_D=1$, implying $\det M_D=\pm1$. We allow arbitrary
coefficient cycle types.

Set
$$
       \pi=Q^{-1}K,\qquad \beta=Q^{-1}\pi Q,\qquad
       \gamma=Z^{-1}\pi Z,\qquad
       c=c(\pi),\qquad o=\#\operatorname{Orb}\langle\pi,\beta\rangle .
$$
Here $c(\cdot)$ counts all cycles. Substituting $K=Q\pi$ in
the square gives $\beta\pi=\gamma$. In particular any two of
$\pi,\beta,\gamma$ have the same joint orbits as all three.

Two comparisons have the same parameter $e=c-o$.

* After identifying letters on each $\pi$-cycle, the native
  matrices are related by a rational orthogonal map $R$ with
  $\operatorname{rank}(I-R)=e$. There is an exact integer
  obstruction to $R$ preserving a vector's integrality.
* If both native matrices are unimodular, the relative returns on
  common cyclic lifts of degree $m$ form a direct summand
  isomorphic to $(\mathbb Z/m)^e$. For transitive plane
  coefficients, returns from transitive plane lifts already
  **generate** this summand. A pair on eight names below realizes
  two independent generators with both lifted groups trivial for
  every $m$.

## Comparing the three colours

Let $U$ have one indicator column per $\pi$-cycle, and put
$$
          A=U,\qquad B=P_Q U,\qquad C=P_Z U,\qquad B'=P_\pi B.
$$
The columns of $B,C$ indicate the corresponding $\beta,\gamma$
cycles. Write $a_i,b_i,c_i$ for the column labels in row $i$ of
$A,B,C$. The two lists of triples $(a_i,b_i,c_i)$ and
$(a_i,b_{\pi i},c_i)$ have the same two-coordinate counts.
Indeed $P_\pi A=A$ and $P_\gamma C=C$, while
$P_\gamma B=P_\pi P_\beta B=P_\pi B$. This argument allows
repeated triples. It gives equal Gram matrices for
$[A\ B\ C]$ and $[A\ B'\ C]$, hence also for
$$
                    M_Q U=A+B-C,\qquad M_K U=A+B'-C .
$$

Make a directed multigraph on the $c$ labels of $B$ with one
arc $b_i\to b_{\pi i}$ per site. Its incidence matrix with a
row per arc is $H=B-B'$. The components correspond to the $o$
joint orbits, since the vertices are the $\beta$-cycles and
the arcs take $\pi$ steps. The graph is balanced at every
vertex. Delete one root column per component from both $B,H$
to form $B_0,H_0$. The latter has a unimodular row minor of
size $e$, by choosing a spanning forest. Put
$$
             L=H_0^\top B_0,\qquad R=I-H_0 L^{-1} H_0^\top .       \tag{1}
$$
For $e=0$ use $R=I$ and the empty determinant one. Since $B$ and
$B'$ have the same column Gram matrix,
$$
                        H_0^\top H_0=L+L^\top .
$$
The right side is positive definite, so $L$ is nonsingular.
Direct multiplication using this identity gives $R^\top R=I$.
Also $R B_0=B_0-H_0$, while $R$ fixes the columns of $A,C$
because $H_0^\top A=H_0^\top C=0$. Each component's missing
$B$ column is recovered by subtraction from the component
indicator, which $R$ fixes. Consequently
$$
                R B=B',\qquad R M_Q U=M_K U .
$$
The rank of the change is exactly $e$, minimal even if one only
requires the last equality, since $(M_Q-M_K)U=H$. Among orthogonal
maps with that equality and rank of change $e$, the map is
unique. Indeed the image of $I-R$ must be the column span of $H$,
and an orthogonal map fixes the orthogonal complement of this
image. The projections of $M_Q U$ span the image since
$H_0^\top M_Q U=H_0^\top B$ contains $L$ as a column minor.
The required values on $M_Q U$ now fix the whole map.

The transpose $L^\top$ is the reduced outgoing Laplacian.
Its determinant counts choices of one outgoing arc at every
nonroot leading eventually to its component root. Expand by
multilinearity in the rows. A directed cycle gives dependent
rows, while a choice reaching the roots gives determinant one
by ordering vertices by distance to a root. Hence
$$
                  1\le\det L\le\prod_{J\text{ cycle of }\pi}|J|
                                 \le3^{n/3} .
$$
The middle bound uses the lengths of the conjugate $\beta$-cycles
as outdegrees. For $x\in\mathbb Z^n$, (1) gives the sharper test
$$
       Rx\in\mathbb Z^n\quad\Longleftrightarrow\quad
                       H_0^\top x\in L\mathbb Z^e .
$$
The unimodular minor of $H_0$ gives both the reverse inference
from $H_0v$ integral to $v$ integral and surjectivity of
$H_0^\top$ on the integer lattices. Thus the quotient of
$\mathbb Z^n$ by the integrality domain is exactly
$\mathbb Z^e/L\mathbb Z^e$. In particular the least common
denominator of $R$ is the exponent of this finite group.

## Common voltage lifts and every possible relative return

Assume from now on that $M_Q,M_K$ are unimodular. For voltages
$y,z$ on the coefficients, lift $Y,Z$ by
$$
     \widetilde Y(i,t)=(Yi,t+y_i),\qquad
     \widetilde Z(i,t)=(Zi,t+z_i).
$$
Use additive cyclic coordinates $t\in\mathbb Z/m$. The same
linear equations work over the integers or any abelian group.
There is exactly one lift of each root **by translations** with
these coefficients. Its increments $f$ for $Q$ and $g$ for $K$
satisfy
$$
      M_Q f=z+P_{QZ}y,\qquad M_K g=z+P_{KZ}y .                    \tag{2}
$$
For instance the left side of $\widetilde Q^2=\widetilde Y
\widetilde Q\widetilde Z$ adds $f_i+f_{Qi}$, the right side
$z_i+f_{Zi}+y_{QZi}$. Unimodularity allows both inverses in (2).

The relative permutation $\widetilde Q^{-1}\widetilde K$ adds
$g_i-f_{\pi i}$ above $i$. After a full $\pi$-cycle its increment
is the corresponding entry of
$$
                          S(y,z)=U^\top(g-f).                     \tag{3}
$$
A cycle $J$ with return $s_J$ produces $\gcd(m,s_J)$ cycles,
each of length $|J|m/\gcd(m,s_J)$.

There is an explicit integer test for the image of (3). Let $V$
be the $n$-by-$o$ matrix of joint orbit indicators. Define $N$ by
$$
                           UN=M_Q^\top V=M_K^\top V .
$$
Indeed if $t$ is constant on joint orbits, then $t_i,t_{Q^{-1}i}$
and $t_{Z^{-1}i}$ are each constant on $\pi$-cycles, by invariance
under $\pi,\beta,\gamma$ respectively. Also
$P_K^\top t=P_Q^\top P_\pi^\top t=P_Q^\top t$.
We claim
$$
                  \operatorname{im}S=\ker N^\top                 \tag{4}
$$
over $\mathbb Z$, with all nonzero Smith entries of $S$ equal to
one. In particular (4) also holds modulo **every** $m$, with
$m^e$ different return vectors and $m^{2n-e}$ coefficient
voltage assignments for each.

Work first over an arbitrary field. A column $h$ annihilates
the image if and only if
$$
  t=M_K^{-\top}Uh=M_Q^{-\top}Uh,\qquad
                P_{KZ}^\top t=P_{QZ}^\top t .
$$
This follows by taking the coefficients of $z,y$ separately in
$h^\top S$. The first equality forces $P_\pi^\top t=t$ by
$M_K^\top-M_Q^\top=P_Q^\top(P_\pi^\top-I)$. The second forces
$P_\gamma^\top t=t$, since $KZ=QZ\gamma$. Therefore $t$ lies
in the span of $V$ and $h$ in the span of $N$. Conversely every
column of $N$ gives such an annihilator. These columns are
independent since $V$ has disjoint nonempty column supports and
$M_Q^\top$ is invertible. This proves rank $e$ for $S$ and rank
$o$ for $N$ in every characteristic.

In particular both integer matrices have only unit nonzero
Smith entries, since every prime preserves their ranks. The
image of $S$ is a direct summand, and equality with the kernel
in (4) over $\mathbb Q$ therefore gives equality over $\mathbb Z$.
The sequence splits, proving the modular claim. If $\langle
Y,Z\rangle$ is transitive, simultaneous changes of origin on
the $n$ fibres preserve (3) and have orbits of size $m^{n-1}$.
Indeed the stabilizing changes are constants and each increment
changes by a difference of endpoint offsets. Thus the count
per return after these changes of origin is $m^{n+1-e}$,
before any further tests.

## Plane coefficients and the lifted native test

Suppose $\langle Y,Z\rangle$ is transitive and
$c(Y)+c(Z)+c(Y^{-1}Z)=n+2$. Take a unit voltage at one entry
of $z$ or $y$, with all other entries of both zero. Exactly
one cycle of that coefficient has return one. In $Y^{-1}Z$ the
increment at $i$ is $z_i-y_{Y^{-1}Zi}$, giving one nonzero cycle
return, also a generator of $\mathbb Z/m$ for $m>1$. Thus at
degree $m$ the sum of the three cycle counts is
$m(n+2)-2(m-1)=mn+2$. The coefficient action is transitive
because a return acts transitively on one fibre and all base
names are reachable. These single-entry lifts generate the image
in (4) by linearity. A sum of their voltages need not be plane.

When $m=p^j$ for a prime $p$, each lifted native matrix remains
invertible modulo $p$. The fibre translation operator $T$ has
$(T-I)^m=0$ over $\mathbb F_p$, and every lifted permutation
commutes with $T$. On the filtration by the images of
$(T-I)^i$, each fibre contributes one dimension per successive
quotient, since a full cyclic shift is the regular module
$\mathbb F_p[T]/((T-I)^m)$. The lifted matrices there act as the
respective base matrices. This proves invertibility by induction
on the filtration. A full group test still requires its own proof.

## Two independent returns with both lifted groups trivial

Take the [eight-site pair](independent-solutions-of-one-connected-twisted-square.md),
with names starting at zero and arrays listing images,
$$
\begin{aligned}
 Y&=(1,3,4,0,2,6,7,5),& Z&=(2,1,0,3,5,4,6,7),\\
 Q&=(1,5,7,0,2,6,4,3),& K&=(1,2,4,7,3,6,0,5).
\end{aligned}
$$
The coefficient counts are $3,6,1$ and the joint action is
transitive. The relative cycles in order are
$(0),(1\,4\,7),(2\,6\,3),(5)$, with joint orbits
$\{0,2,3,6\}$ and $\{1,4,5,7\}$. Hence $e=2$.
Set $y=0$ throughout.

For $z=e_1$ the two solutions of (2) and their return vector are
$$
 f=(0,1,1,0,0,1,-1,-1),\qquad g=(0,1,1,1,-1,0,-1,0),
 \qquad S=(0,0,1,-1).
$$
Here and below $e_j$ means a unit at the indicated zero-based
name. For either root $D$ with voltage $u$, write its lifted row as
$$
           x_i(t)x_{Di}(t+u_i)=x_{Zi}(t+z_i).                   \tag{5}
$$
For $Q$, rows $3,6,7$ kill $x_0,x_4,x_3$ on all levels. Rows
$4,0$ identify $x_2(t)=x_5(t)=x_1(t)$. Row 1 reads
$x_1(t)x_5(t+1)=x_1(t+1)$ and kills them. Rows $2,5$ finish.
For $K$, rows $3,6,7$ kill $x_7,x_0,x_5$. Row 0 identifies
$x_1(t)=x_2(t)$ and row 1 gives
$x_1(t)x_2(t+1)=x_1(t+1)$, killing both. Rows $2,4,5$ finish.

For $z=e_3$ the data are
$$
 f=(1,-1,0,0,0,0,0,1),\qquad g=(0,0,0,0,0,0,0,1),
 \qquad S=(-1,1,0,0).
$$
For $Q$ use rows $1,6,7,3,4,2,0,5$ in order. They kill
$x_5,x_4,x_3,x_0,x_2,x_7,x_1,x_6$, respectively. For $K$ use
$1,6,7,2,4,3,0,5$ to kill
$x_2,x_0,x_5,x_4,x_3,x_7,x_1,x_6$. Each kill works simultaneously
at every level by (5), since shifts of the level are bijections.

The two return vectors have a unit two-row minor, so they generate
the full rank-two summand at every degree. Each vector comes
from its **own** common coefficient lift and each of those two
lifts admits both roots. The count $m^e$ concerns relative
returns as the coefficients vary. Equations (2) fix the
translation lifts uniquely once the coefficient voltages are set.

[Checks of the orthogonal map, return lattice, plane lifts and native words](verify_relative_cycle_lifts.py)
