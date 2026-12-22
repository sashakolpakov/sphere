# One more coefficient inside the three-letter twisted cube

Use rightmost-first products. Take a transitive triple $P,Q,R$ on $k$
names with
$$
 c(P)+c(Q)+c(R)+c(P Q R)=2k+2 .
$$
The permutation $E$ varies subject to
$$
 E^2 Q E=R^{-1} E P,\qquad
 J_E=\langle t_i\mid t_i\,t_{Q E i}\,t_{E Q E i}=t_{P i}\rangle=C_2 .
 \tag{1}
$$
The two sides have matching labels in path order, with a label $t_i$
on the arrow $i\to E i$ and identity labels on all coefficients.
The count for a fixed triple is at most
$$
 48\,(32\cdot 9k)\,(9k)\,2^{126k}\, S_{576k}.
$$
In fact the entire problem embeds in the [three-letter twisted cube](three-letter-square-root.md)
of the flag mother on $9k$ names, at **one fixed coefficient pair**.
The reverse embedding just sets $Q=1$.

## The layered permutations

Put $\alpha=E^{-1}$, $\beta=\alpha R\alpha^{-2}$, and
$\gamma=Q\alpha^{-1}$. Equation (1) on permutations says
$\beta\gamma=P$. Equivalently,
$$
 P=\beta\gamma,\qquad Q=\gamma\alpha,\qquad
 R=\alpha^{-1}\beta\alpha^2 .
$$
Use an inner set of $3k$ slots $0_i,1_i,2_i$. Let $u$ swap
$0_i,1_i$ and $v$ swap $1_i,2_i$, fixing the other slots. The
permutation $q$ acts by $\alpha^{-1},\beta^{-1},\gamma^{-1}$ in the
respective lists. Put $r=q u,\ s=q v$.

For each inner slot $j$ take three outer sites $A_j,B_j,C_j$ and set
$$
 \begin{array}{lll}
 h A_j=B_j, &h B_j=C_j,& h C_j=A_{qj},\\
 Z A_j=B_{rj},& Z B_j=A_{sj},& Z C_j=C_j.
 \end{array}
$$
Define $Y=h^3 Z^{-1}h^{-1}$. Its inverse acts by
$$
 Y^{-1} A_j=C_{q u q^{-1}j},\qquad Y^{-1} C_j=A_j,\qquad
 Y^{-1} B_j=B_{q v q^{-1}j}.
$$

## The coefficients do not depend on the unknown

Name the three inner lists by
$$
 \psi(0_i)=0_i,\qquad \psi(1_i)=1_{\beta^{-1}\alpha i},\qquad
 \psi(2_i)=2_i.
$$
In the new names each $A_j,B_j,C_j$ denotes, respectively, the old
$A_{\psi j}, B_{r\psi j}, C_{\psi j}$. Then $Z$ takes $A_j$ to
$B_j$ and $B_j$ to $A_{F j}$, fixing $C_j$, where
$F=\psi^{-1}s r\psi$ satisfies
$$
 F0_i=2_{P^{-1}i},\qquad F2_i=1_{Q^{-1}i},\qquad F1_i=0_{R^{-1}i}.
$$
The three old maps $q u q^{-1},u^{-1}v u,s r$ on the $A$ list
thus become $u$, the swap $w$ of $0_i,2_i$, and $F$ respectively.
In particular $Y^{-1} A_j=C_{u j}$, $Y^{-1} C_j=A_j$ and
$Y^{-1} B_j=B_{w j}$. Joint orbits on the $A$ list are generated
by $u,w,F$, as is seen by identifying the three outer lists along
$Z A_j=B_j$ and $Y^{-1} C_j=A_j$. They are transitive by $P,Q,R$.
The coefficients are therefore fixed and transitive. The arrow
$h C_{0_i}=A_{0_{E i}}$ in these same names recovers $E$.

The cycle counts are $c(Y)=4k$ and $c(Z)=3k+c(P Q R)$ by
following $F$ three steps. The difference $Y^{-1}Z$ goes from
$A$ to $B$, then $C$, then $A$, with return $u F w$. This
preserves each inner list and acts by $Q^{-1},R^{-1},P^{-1}$
in lists $0,1,2$. Hence $c(Y)+c(Z)+c(Y^{-1}Z)=9k+2$.

## The words in the old names

Use the rows $x_{Zi}=x_i x_{hi}x_{h^2 i}$. With
$a_j=x_{A_j}$ the $C$ rows force $x_{B_j}=a_j^{-1}$. Then
the $A$ rows give $x_{C_j}=a_{rj}^{-1}$. The $B$ rows give
$$
 a_{qj}=a_{rj} a_j a_{sj}.
$$
Write $b_j=a_{qj}$ so this is
$b_j=b_{u j} b_{q^{-1}j} b_{v j}$.
At $0_i$ and $2_i$ these equations become
$b_{0_{\alpha i}}=b_{1_i}^{-1}=b_{2_{\gamma i}}$.
Put $t_i=b_{1_i}^{-1}$. The remaining equation at $1_i$ is
$$
 t_{\beta i}=t_{\gamma^{-1} i}\,t_i\,t_{\alpha^{-1}i}.
$$
Substitute $i=\gamma j=Q E j$ to obtain (1). Each step was a
reversible substitution in an arbitrary group. This establishes
the asserted bound by applying the ordinary cube count.

The [permutation and word check](verify_cube_middle_coefficient.py)
tests the canonical coefficient pair, the return counts and the
two presentations, including noncommutative assignments.
