# Cuts and flows of the two cubic actions

Use the [two actions on the same return](aligning-two-actions-on-the-same-return-in-the-cubic-mother.md)
in the involution case. Products act rightmost first. On a finite
set of $n$ names take
$$
        K^2=YKZ,\qquad Y^2=1,\qquad W=Y^{-1}Z,\qquad J=K^{-1}Z .
$$
Assume $\langle Y,Z\rangle$ transitive with $c(Y)+c(Z)+c(W)=n+2$.
Here $c$ counts all cycles. Put
$$
  A=W^{-1}YW,\qquad S=JZ,\qquad
  (P_V f)_i=f_{Vi},\qquad T=I+P_K-P_Z .
$$
We assume $T$ nonsingular over the rationals. A pass,
$\langle x_i\mid x_i x_{Ki}=x_{Zi}\rangle=1$, makes $T$ unimodular
by abelianization.

There are three graphs with a common edge set. The first two have
the $W$ cycles as vertices. The third has the $Z$ cycles as vertices.
One integer matrix transports cuts and flows between them. On the
face graphs of the first two actions this gives a bound in both
directions on the cost of breaking the graphs into small parts.
It applies to the [symmetric coefficient problem](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md)
with at most eleven exceptional darts.

## The three incidences

We have $J=K^{-2}Y^{-1}K^2$, so $J$ is an involution and $K=ZJ$.
The square gives
$$
     SJ=AS,\qquad WJ=K Z K^{-1},\qquad WA=Z .
$$
For instance substituting $K=YWJ$ gives $WJYWJ=YWJYW$,
equivalently $JZJ=AJZ$. Orient the $m$ transpositions of $J$
arbitrarily as $i\to j=Ji$, omitting its fixed points. Let $U$
have the columns $e_i-e_j$ for these pairs. Set
$$
                      Q=I_m-U^{\mathsf T}P_Z U .
$$
Since $UU^{\mathsf T}=I-P_J$, we have $T=I-UU^{\mathsf T}P_Z$,
$TU=UQ$ and $\det T=\det Q$ by block elimination.

Write a function on cycles as a function on names, constant on
those cycles. Define signed incidences with one row per oriented pair
by
$$
 \begin{array}{lll}
 (B_J f)_{ij}=f_i-f_j, & (B_A f)_{ij}=f_{Si}-f_{Sj}
                        & (f\text{ on } W\text{ cycles}),\\
 (D a)_{ij}=a_i-a_j     && (a\text{ on } Z\text{ cycles}).
 \end{array}
$$
Thus the second edge is the $A$ pair $Si\to Sj$. All three graphs
are connected. For $B_A$ use $WA=Z$, and for $D$ use
$\langle J,Z\rangle=\langle K,Z\rangle$. For $B_J$ the first
identity below gives the rank of $B_A$, proving connectivity.

The two face incidences have the **same** column labels as $D$.
Define
$$
 (C_J a)_{ij}=a_{K^{-1}i}-a_{K^{-1}j},\qquad
 (C_A a)_{ij}=a_{Si}-a_{Sj}.
$$
These are the signed face boundaries for rotations $WJ$ and $WA$.
Indeed for an involution $H$ and $b$ constant on $WH$ cycles,
$b_i-b_{Hi}=b_i-b_{Wi}$, so the boundary sums to zero around
each $W$ cycle. For $J$ take $b_i=a_{K^{-1}i}$ and for $A$
take $b=a$.

## Exact transport

The following identities hold over the integers.
$$
 E:=Q B_J=Q^{\mathsf T}B_A,\qquad
 Q^{\mathsf T}D=C_J,\qquad QD=C_A .                         \tag{1}
$$
For the first put $g_i=f_i-f_{Zi}=f_i-f_{Ai}$. Then
$(B_A f)_{ij}=g_{Si}$. The $i$ coordinate of
$T(I-P_J)f$ is
$$
                g_i-g_{Ji}+g_{JZi}.
$$
It is the $ij$ coordinate of $QB_J f$ by $TU=UQ$. It is also
the $ij$ coordinate of $Q^{\mathsf T}B_A f$, since
$S^{-1}=Z^{-1}J$ gives $(UB_A f)_{Z^{-1}i}=g_{Ji}$.
For the other identities use $(UDa)_i=a_i-a_{Ji}$. Subtracting
the two entries at $Zi,Zj$ from the corresponding difference
at $i,j$ leaves $a_{JZi}-a_{JZj}$. Using $Z^{-1}$ instead gives
$a_{JZ^{-1}i}-a_{JZ^{-1}j}$, as $JZ^{-1}=K^{-1}$.

The cut space is the column space of a signed incidence, and
the flow space is the kernel of its transpose. With
$u=c(W)$ and $v=c(Z)$, the cycle equality gives $m=u+v-2$.
Thus $C_J,C_A$ span the flow spaces of $B_J,B_A$ respectively,
by the boundary calculation and their rank $v-1$. Also
$D^{\mathsf T}E=C_J^{\mathsf T}B_J=0$, and $E$ has rank
$u-1$. Hence $E$ spans the flow space of $D$.

In particular for $M=Q^{-\mathsf T}Q$,
$$
                  MB_J=B_A,\qquad M^{-\mathsf T} C_J=C_A .
$$
This matches each labelled cut and each labelled face boundary.
Everything here also holds over a field where $T$ is invertible.
When $T$ is unimodular the statements on spaces hold for the
full integer lattices. Indeed deleting one vertex column in a
connected incidence leaves a unit tree minor. Its image is
therefore saturated, and multiplication by a unimodular matrix
preserves saturation.

## A bound on cuts and on small supports

Regard $C_A,C_J,D$ as multigraphs on the $v$ names of $Z$
cycles. Use $H$ for the union of $C_A,C_J$ with multiplicities.
For a partition $\mathcal P$ of these vertices let
$b_G(\mathcal P)$ count edges of $G$ crossing between parts.
Let $s_G(k)$ be the minimum of this cost over partitions into
parts of size at most $k$. Write $d$ for the total number of names
in $Z$ cycles of length greater than three.

**Partition bound.** For every $k\ge1$,
$$
               s_D(4k)-d\ \le\ s_H(k)\ \le\ 6s_D(k).            \tag{2}
$$
For the upper bound, each row and column of $Q$ has absolute sum
at most three. Its diagonal contribution uses the pair itself,
and the other two raw contributions use the $Z$ successors of
its ends. Fixed points contribute zero and multiplicities can
cancel. The same bounds apply to its transpose. By (1) an edge
of either face graph crossing between parts uses a crossing edge
of $D$ in its row. Each crossing edge of $D$ is used at most
three times for each graph. In fact each face edge has a path of
length at most three in $D$ with this same congestion bound, by
taking a path in the signed sum with its two specified endpoints.

For the lower bound colour vertices by their parts. Delete in $D$
each edge incident with an exceptional cycle of length greater
than three, costing at most $d$. Delete also the edge indexed by
$ij$ whenever either of the two face edges at $ij$ is bichromatic.
For each remaining edge the colours of
$$
            JZi,\ JZj\qquad\text{agree, as do those of}\qquad
            JZ^{-1}i,\ JZ^{-1}j .
$$
At either end of the edge, the set of colours of its closed
neighbourhood in the **original** graph $D$ is the set on one
of the two lists of four names, allowing repetitions,
$$
                i,\ j,\ JZi,\ JZ^{-1}i
        \qquad\text{or}\qquad
                j,\ i,\ JZj,\ JZ^{-1}j .
$$
This uses the length bound three, with a fixed dart of $J$
repeating its own colour. The sets agree across every remaining
edge. Thus a remaining component uses at most four colours, so
has size at most $4k$. This proves (2).

For instance if $D$ has edge expansion $h$ on sets of size at
most $v/2$, every common partition with $k\le v/8$ costs at
least $hv/2-d$ in the two face graphs together. This follows
by summing the boundaries of the parts in $D$ and dividing by
two. For the symmetric reduction $d\le 7+4=11$.

There is also a local spectral estimate when $d=0$. For a graph
incidence $G$ let $\lambda_G(k)$ be the minimum of
$\|Gf\|_2^2/\|f\|_2^2$ over nonzero real functions supported on
at most $k$ vertices, using the stacked incidences for $H$. Then
$$
             \lambda_D(4k)\le\lambda_H(k)\le18\lambda_D(k).
$$
For the first inequality replace $f$ by $|f|$ and take $g$
equal to its maximum on each closed $D$ neighbourhood. We have
$\|g\|_2\ge\|f\|_2$ and $|\operatorname{supp}g|\le4k$.
The same four-name lists show that the difference of the maxima
across $ij$ is bounded in absolute value by the larger absolute
difference on the two corresponding face edges. Squaring and
summing gives $\|Dg\|_2^2\le\|Hf\|_2^2$. For the upper bound
use (1) and $\|Q\|_2\le3$.

If $Z^3=1$, let $L$ be diagonal with the lengths of the $Z$
cycles. Averaging on these cycles is the projection $P$ with
$P_Z+P_Z^{\mathsf T}=3P-I$. Since $U^{\mathsf T}PU=DL^{-1}D^{\mathsf T}$,
$$
          C_J+C_A=D(4I-3L^{-1}D^{\mathsf T}D).
$$
This last formula uses only lengths one and three. The
neighbourhood bounds also allow length two.

## An expanding eigenvalue on a full pass

The transport need not have spectrum on the unit circle.
Here are image lists starting at zero.
$$
\begin{array}{c|ccccc}
J&2&3&0&1&4\\
Z&1&4&3&2&0\\
K&3&2&1&4&0\\
Y&1&0&4&3&2\\
W&0&2&3&4&1
\end{array}
$$
Row 4 kills $x_4$, row 1 gives $x_1x_2=1$, row 2 kills $x_3$,
and rows 3, 1, 0 finish. Orienting the pairs $0\to2,1\to3$
gives
$$
 Q=\begin{pmatrix}1&-2\\-1&1\end{pmatrix},\qquad
 M=\begin{pmatrix}0&1\\-1&3\end{pmatrix}.
$$
Its eigenvalues are $(3\pm\sqrt5)/2$. The partition estimates
compare the two face graphs jointly with $D$. They give no
unconditional bound on the expansion of $D$.

[Exact checks of the matrices, cuts and neighbourhood estimates](verify_two_cubic_flows.py)
