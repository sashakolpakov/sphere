# Eight sites per letter for the universal twisted square

The [commuting mother](higher-permutation-roots-in-the-commuting-mother.md)
$\Gamma=\langle a,A,b,B\mid [a,A]=[b,B]=1\rangle$ suffices for
**both** growth bounds with one fixed divisor. Use the
[partial version](completing-partial-permutations-in-the-higher-root-test.md)
with connected partial graph. Every $X$ cycle has length eight,
$d=4$, and $W=X^4$ is a matching. The active cycles of the other
generator have lengths one and two with powers zero and one.
There are exactly three active cycles per eight sites in total.

Write $E_n$ for the number of simultaneous conjugacy classes of
these partial actions on $8n$ sites passing the mixed permutation
and full group tests. For absolute constants,
$$
 S_N\le C^N\max_{360N\le n<420N} E_n,\qquad
 E_n\le C_1^n\sum_{j\le158n}S_{4j}.
$$
The right inequality is completion and transfer at cost
$19\cdot8n+2\cdot3n$. The specific actions below have power sum
$2n$, hence the upper limit there is $156n$.

Start with the [universal twisted square in the flag mother](universality-of-the-pure-twisted-square-in-the-flag-mother.md).
Write its coefficients as $Y,Z$, its unknown as $D$, and require
$$
 D^2=YDZ,\qquad \langle Y,Z\rangle\text{ transitive},\qquad
 c(Y)+c(Z)+c(Z^{-1}Y)=n+2.                                      \tag{1}
$$
Connected prefixes of the same full cycle $L$ have this equality.
Indeed $|Z^{-1}Y|\le2|L|-|Z|-|Y|$ in transposition length, and
the orbit inequality gives the reverse. We will preserve the test
$$
           G=\langle x_i\mid x_i x_{Di}=x_{Zi}\rangle=1.          \tag{2}
$$
All products of permutations act rightmost first. Products of labels
are written in traversal order.

## A transpose rule over arbitrary groups

Under (1), if (2) holds then
$$
          \langle l_i\mid l_i l_{D^{-1}i}=l_{Z^{-1}i}\rangle=1.   \tag{3}
$$
Make six slots for each name, $I_{i,k}$ and $O_{i,k}$ for
$k=0,1,2$. Let $\tau$ exchange $I,O$ at the same indices and
let $R$ advance $k$ by one at $I$ and decrease it by one at $O$.
The involution $J$ pairs
$$
 (O_{i,0},I_{Di,1}),\quad
 (O_{Di,1},O_{Zi,2}),\quad
 (I_{Zi,2},I_{i,0}).
$$
The cycles of $RJ$ have first returns $Z$ on $I_0$,
$ZD^{-1}$ on $O_1$ and $Z^{-1}Y$ on $I_1$, the last visiting
the other three slot types as well. Since $ZD^{-1}$ is conjugate
to $Y^{-1}$, there are $n+2$ cycles. Also $R,J$ are transitive
since $I_0,I_1$ give $Z,Z^{-1}Y$ and the remaining ends are
reached from these. Thus $c(R)+c(J)+c(RJ)=6n+2$.

Given a solution of (3) in any group, give the three slots
$I_{i,0},I_{Di,1},O_{Zi,2}$ value $l_i$ and their $\tau$ mates
the inverse. Write $v_s$ for these values. They invert under both
$\tau$ and $J$, and their products on the $R$ cycles are one by
(3). Therefore there are values $z_s$ constant on $RJ$ cycles with
$$
                         v_s=z_s^{-1}z_{Rs}.
$$
Indeed, direct an edge from $[s]$ to $[Rs]$ on $RJ$ cycles.
The $J$ pairs are its opposite directions. The graph is connected.
Normalize on a spanning tree by vertex changes. The remaining
$3n-(n+1)=2n-1$ edges form a tree on the $2n$ cycles of $R$.
A cut of that second graph is a binary sum of closed $R$ walks
in the first, so a nonempty cut cannot be supported on the
first tree. This proves connectivity of the remaining edges.
Removing leaves of the second tree forces all normalized labels
to be one.

Now set $u_s=z_s z_{R\tau s}^{-1}$. The inversion under $\tau$
gives $u_{Rs}=u_s$ since $R\tau R=\tau$. Also
$u_{\tau s}=u_s^{-1}$, and products around $J\tau$ telescope
since $z_{J\tau s}=z_{R\tau s}$. Thus $u_{I_{i,0}}$ solves
(2), so $u_s=1$. This forces $z$ constant on $(R\tau,RJ)$
orbits. There is only one such orbit. Indeed take arbitrary
binary $z$ constant on these orbits. Then
$v_s=z_{Rs}-z_s$ inverts under $J,\tau$ and sums to zero on $R$.
So it solves the additive system (3), whose matrix is the transpose
of the invertible binary matrix in (2). Hence $v=0$ and $z$ is
globally constant by transitivity. This proves the orbit assertion
and (3) over all groups.

## The action and its inverse

Write $V$ for the partial permutation on active sites to distinguish
it from the coefficient $Y$. For each $i$ use the $X$ cycle
$$
         (A_i\ C_i\ B_i\ F_i\ A'_i\ C'_i\ B'_i\ F'_i).
$$
Use the following cycles of $V$, leaving every other site inactive.
$$
\begin{array}{c|c}
\text{cycle}&\text{power}\\\hline
 (A_{Zi}\ C_i)&0\\
 (B_i\ C'_{Z^{-1}Di})&1\\
 (F_i)&1
\end{array}
$$
The $W$ pairs are the four roles with their primed copies.
An edge for a site $s$ goes from $X^{-1}s$ to $Vs$. On roles
the edges are
$$
 A_i\to A_{Zi},\qquad C_i\to C_{Z^{-1}Di},\qquad
 A_i\to B_{D^{-1}Zi},\qquad B_i\to F_i,\qquad F_i\to C_{Z^{-1}i}.
$$
Ignore unused ends in the rotation, since deleting them preserves
the number of circuits at a nonisolated vertex. Suppressing $B,F$
gives the two permutation lists on $A,C$ linked by
$K=Z^{-1}D^{-1}Z$ from $A$ to $C$. Starting at the link the other
ends have order incoming then outgoing at $A$ and outgoing then
incoming at $C$. Name $C$ by its linked $A$ index. Its permutation is
$$
              K^{-1} Z^{-1} D K=Z^{-1}Y Z.
$$
So the graph is connected. Following the edge involution then
rotating gives the two separate circuit lists and a third reading
one order against the other. Their total is
$c(Z)+c(Y)+c(Z^{-1}Y)=n+2$ on $2n$ vertices and $3n$ edges.
This proves the partial completion equality.

Marking the eight roles recovers $Z$ and $Z^{-1}D$ from the pairs,
hence $D$ and $Y$. In the universal square theorem the coefficients
are fixed and transitive. Each simultaneous class there contributes
at most $n$ solutions with those named coefficients, since the
image of one name determines an element of their common centralizer.
This and the role marks cost only exponentially many choices.

## The full quotient

Use the length-four reverse products $r$ of the higher-root test.
Within one $X$ cycle denote the letters in its displayed order by
$x,s,y,f,p,t,q,z$, suppressing $i$. The inactive equations give
$$
                p=(fys)^{-1},\qquad q=ys t^{-1},\qquad z=f.
$$
The singleton says $f=fysx$, or $xys=1$. Put $L=xfx^{-1}$
and $H=ts^{-1}$. By substitution,
$$
 r_A=L,\qquad r_B=f,\qquad r_C=sLs^{-1}H^{-1},\qquad r_{C'}=H .
$$
In a pair, one transport and the product imply the other transport.
The first type of pair gives $s_i=x_{Zi}^{-1}$ and $r_{C_i}=f_{Zi}$.
The other type, with $j=Z^{-1}Di$, gives
$$
                     y_i t_j=f_i,\qquad H_j=y_i^{-1} f_i y_i.
$$
Since $H_j=t_j s_j^{-1}$ these imply $s_j=y_i^{-1}$, equivalently
$y_i=x_{Di}$. Thus the singleton equations impose exactly
$x_i x_{Di}=x_{Zi}$. All remaining letters are determined by $x,L$.

More precisely, $r_{C_i}=f_{Zi}$ gives
$L_i=L_{Zi}s_i^{-1}H_i s_i$. With $k=D^{-1}Zi$ one has
$H_i=x_{Zk}^{-1}L_k x_{Zk}$ and $x_{Zi}x_{Zk}^{-1}=x_k^{-1}$.
The exact presentation is therefore
$$
            x_i x_{Di}=x_{Zi},\qquad
            L_i=L_{Zi}x_k^{-1} L_k x_k,\qquad k=D^{-1}Zi.        \tag{4}
$$
All substitutions are reversible. In particular setting $L=1$
gives (2) as a quotient. Conversely if (2) holds, all $x_i$ vanish,
and indexing the last equation by $Zi$ gives exactly (3). Hence the
full quotient is trivial if and only if (2) holds. This proves the
two counting inequalities.

[Free-word, rotation and recovery checks](verify_eight_sites.py).
