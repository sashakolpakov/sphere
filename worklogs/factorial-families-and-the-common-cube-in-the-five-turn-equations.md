# Factorial families and the common cube in the five-turn equations

The [five-turn equations](five-turn-equations-in-the-free-mother.md)
admit at least $(2m-1)!!/3^{20m-3}$ simultaneous classes on $60m-9$
sites satisfying the numerical equation, transitivity and the full
cycle equality. We can prescribe both a full cycle and an alternating
path on the indices of the triples. In this family the remaining
label relations have nullity at least $4m$ modulo three. We prove
the rank bound for all choices of which matching contains each pair.
For arbitrary permutations and rotations of the triples, at most
$C^r (7v)!$ classes on $3r$ sites have nullity at most $v$.
An alternative placement on two sets of triples leads to an action
of $\langle Q,X\mid Q^3=X^3\rangle$. There the rank loss bounds
the number of simultaneous classes directly.

## Two placements of each pair

Use $r$ indices and permutations $\pi,\sigma$ of them. On $3r$ names put
$$
 T=\prod_i (v_i\ u_i\ w_i),\quad X_i=(v_i\ u_{\sigma i}),\quad
 Y_i=T^{-1}X_i T=(w_i\ v_{\sigma i}).
$$
Take $F$ the product of $X_i$ for $i\in E$, $A$ the product of $Y_i$
for $i\notin E$. In the first order of the quintic test use
$U=A^{-1}, Z=F, R=A F^{-1}, V=F^{-1} W F$, so $G=1$.
The equation becomes
$$
 W T W^{-1}=M=F T A T^{-1} A^{-1} T^{-1} F^{-1} T
             =[F T A,T^{-1}].
$$
Numerically $M=(\prod_i X_i)(\prod_i Y_i)$ since the first pair of
factors $F, T A T^{-1}$ partitions the first matching and the last
pair $A^{-1},T^{-1} F^{-1}T$ partitions the second. Thus
$$
 M=\prod_i(v_i\ w_{\sigma^{-1}i}\ u_{\sigma i}).
$$
For phase one take
$$
 W v_i=w_{\sigma^{-1}\pi i},\qquad W u_i=u_{\sigma\pi i},
 \qquad W w_i=v_{\pi i}.
$$
Then $W T W^{-1}=M$ and $W$ has cycles the $X$-side nodes
indexed by cycles of $\beta=\pi\sigma^{-1}\pi$ via $v_i$, together
with $U$-side nodes indexed by cycles of $\alpha=\pi\sigma$ via
$u_{\sigma i}$. The slot $w_i$ lies on $[\pi i]_\beta$.
The numerical condition is just that the following graph on those
nodes be a tree.
$$
 i\in E:\quad [i]_\beta\longleftrightarrow [i]_\alpha,\qquad
 i\notin E:\quad [\pi i]_\beta\longleftrightarrow [\sigma i]_\beta.
$$
Indeed the $r$ selected transpositions of $F,A$ form a forest on
the slots, since each has an end of degree one ($u$ or $w$).
Consequently $|A F^{-1}|=r$, so the plane equality is exactly
$c(W)=r+1$. Connectivity is precisely transitivity.
If $\pi^3=1$ then $\beta=\pi\alpha^{-1}\pi^{-1}$, so
$\alpha,\beta$ can be taken near-perfect involutions with one fixed
point each. In that case $E$ must use all but possibly one of the
indices in each $\alpha$ pair, and every fixed index of $\alpha$.

Give $T$ labels $x_i$ at $v_i$, $y_i$ at $u_i$, $z_i$ at $w_i$.
With the indicated masks define
$$
 b_i=\begin{cases}
 x_i z_{\sigma^{-1}i}^{-1}& \sigma^{-1}i\in E,\\
 1&\sigma^{-1}i\notin E,
 \end{cases}\qquad
 d_i=\begin{cases}
 1&i\in E,\\
 x_{\sigma i}^{-1} z_i&i\notin E.
 \end{cases}
$$
Then $M$ has labels $b_i$ at $v_i$, $d_i$ at $u_{\sigma i}$,
and $b_i^{-1}d_i^{-1}$ at $w_{\sigma^{-1} i}$. In fact
$T^{-1} F^{-1}T$ puts inverse values at the two ends of $Y_i$
for $i\in E$, while $T A T^{-1}$ does the same at $X_i$
for $i\notin E$. This uses only the slots $v_{\sigma i},w_i$.
The exact equations are therefore
$$
 z_i=b_{\pi i},\quad x_i=b_{\pi i}^{-1}d_{\pi i}^{-1},
 \quad y_i=d_{\pi i}.
$$
The $y_i$ can simply be eliminated. Also
$d_i=z_i^{-1}(x_{\sigma i} z_i^{-1})^{-1} z_i$ on the second mask.
Thus with $a_i=x_i z_{\sigma^{-1}i}^{-1}$, $b_i$ is either $a_i$
or 1, $z_i=b_{\pi i}$, and $d_i$ is read directly from the $a$
letters. These substitutions are reversible.

## A linear rank loss for every mask

Set $a_i=x_i z_{\sigma^{-1}i}^{-1}$ and $m_i=[\sigma^{-1}i\in E]$.
For any conjugator $W$ one can rotate the target of each triple
independently. The three labels $(x_i,y_i,z_i)$ must equal the
corresponding rotation of
$(b_j,b_j^{-1}d_j^{-1},d_j)$, where $j=\pi i$. Over the field of
three elements this always gives
$$
                    x_i-z_i=b_{\pi i}-d_{\pi i}.
$$
The rotations preserve the difference since the three labels
sum to zero. In additive notation $b_i=m_i a_i$ and
$d_i=-(1-m_{\sigma i})a_{\sigma i}$. Substitution gives the
whole system on $r$ unknowns $a_i$ by equating them to
$x_i-z_{\sigma^{-1} i}$. The sum of these $r$ equations vanishes
identically, so no choice of phases can pass.

There is a larger loss for the displayed phase one. Write
$C=\sigma\pi$, $B=\pi\sigma^{-1}$ and put
$$
                   g_i=(1-m_i)a_i+b_{B i}.
$$
The $r$ equations become
$$
              g_{C i}-g_i=b_i+b_{\pi i}+b_{\pi^2 i}.             \tag{1}
$$
Indeed $a_i=-b_{\pi i}+(1-m_{Ci})a_{Ci}-b_{B i}$ and $BC=\pi^2$.
When $\pi^3=1$, annihilating both sides separately imposes at most
$r-c(C)$ equations on the left and one per genuine triple of $\pi$
on the right. Singletons give zero on the right in characteristic
three. Thus with $t$ genuine triples the full nullity is at least
$c(\alpha)-t$ because $C$ is conjugate to $\alpha$.

Apply the [simultaneous full cycle construction](two-full-cycles-for-a-matching-and-a-permutation-of-order-three.md)
on $r=20m-3$ indices with $\sigma=\pi^{-1}\alpha$. Take $E$ to be
all indices. The incidence tree condition holds since $\alpha,\beta$
are matchings forming one alternating path, and $c(\alpha)+c(\beta)=r+1$.
Up to $3^r$ choices of the $v$ positions of the $T$ triples, the record
recovers $\sigma$ by $F$ and $\pi$ by $Ww_i$. This gives the stated
numerical count. Here $t=6m-1$ and $c(\alpha)=10m-1$. Thus even after
arbitrary changes of $E$, at least $4m$ scalar dimensions survive
with these phases. Each extra relation or replacement of a single
row can lower this dimension by at most one.

## All permutations and all phases

Here the same dependence gives a uniform counting bound even when
every triple has an independently chosen phase. Only the numerical
condition $c(W)=r+1$ is needed. Define
$$
     J=\prod_i (u_{\sigma i}\ w_i),\qquad S=JW,\qquad
     s=o(J,W)=o(J,S).
$$
Since $JTJ=M$, the permutation $S$ commutes with $T$. On the triples
of $T$ it acts by $\pi$ with the chosen phase shifts. Write $t$
for the number of cycles of $\pi$ whose shifts sum to zero modulo
three. Each of these gives three cycles of $S$ and every other
cycle gives one. If $\nu$ denotes the nullity of the label equations
modulo three, then
$$
                  \nu\ge s-t\ge (1+c(\pi))/2.                   \tag{4}
$$

Indeed, consider functions $f$ on the $3r$ sites constant on
the joint orbits of $J,S$, and require zero sums on the
triples of $T$. There are at least $s-t$ independent choices.
Along a $\pi$ cycle the three entries of a triple just rotate
under $S$. When the net shift is nonzero they are all equal, and
the sum is automatically zero in characteristic three. A cycle
with zero shift imposes at most one equation.
With $\lambda_i=f(u_i)$ we have
$$
          (f(v_i),f(u_i),f(w_i))=
              (-\lambda_i-\lambda_{\sigma i},\lambda_i,\lambda_{\sigma i})
$$
by $J$ invariance and the triple sum. Thus $\lambda$ determines $f$.

Weight the equation $a_i=x_i-z_{\sigma^{-1}i}$ by $\lambda_i$.
In the sum of right sides the contribution of triple $i$ is
$\lambda_i x_i-\lambda_{\sigma i} z_i$. Put $j=\pi i$.
Using $S$ invariance this is
$\lambda_j b_j-\lambda_{\sigma j}d_j$ in every phase. For phase
zero this is immediate. For phases one and two respectively the
coefficients of $(b_j,-d_j)$ are
$$
   (-\lambda_i-\lambda_{\sigma i},\lambda_i),\qquad
   (\lambda_{\sigma i},-\lambda_i-\lambda_{\sigma i}),
$$
precisely $(\lambda_j,\lambda_{\sigma j})$ in each case.
The sum is $\sum_j\lambda_j a_j$ for every mask. These are row
dependencies of the reduced square system. This proves the first
inequality in (4). The rotation inequality
$c(J)+c(W)+c(JW)\le 3r+2s$ gives the second since
$c(J)=2r$ and $c(S)=c(\pi)+2t$.

The number of simultaneous classes with $\nu\le v$ is at most
$C_0^r (7v)!$ for a constant $C_0$. First encode $J,W$
by their bipartite incidence graph with cyclic orders. The graph
has $3r+1$ vertices, $3r$ edges and $s$ components. Record a rooted
ordered spanning forest with the omitted edge ends interspersed
at each vertex. This takes $O(r)$ bits by a parenthesis traversal
using a special leaf symbol for each omitted end. Pair the
$2(s-1)$ ends in at most $2^{s-1}(s-1)!$ ways.

Now $S$ is known. Since $T$ commutes with $S$, its action on
cycles of $S$ is a permutation of order dividing three with
exactly $t$ triples. Mark these $3t$ cycles and group them in
at most $(3t)!/(6^t t!)\le 27^t(t!)^2$ ways. Give orientations
and one cyclic offset per cycle of $S$, enough to determine $T$
and costing only exponentially many choices in $r$. Mark the
$v$ positions, recover $\sigma$ by the $J$ pairs and $\pi$
by $S$, and mark $E$. Finally
$s-1+2t\le 7v$ by $s-t\le v$ and $t\le 2v-1$.
Thus even allowing arbitrary permutations and phases here, an
input family with unbounded logarithmic rate cannot be made to
pass by changing only $O(r/\log(2r))$ rows per input.

## Two interlaced banks

Take $I=\{L_i,R_i\}$, with subscripts in a common set of size $n$.
The triple labels are $I$ and a second copy $\bar I$. Set
$$
 \sigma i=\bar i,\quad\sigma\bar i=S i,\qquad
 \pi i=\overline{D i},\quad \pi\bar i=B i \quad(i\in I).
$$
Take $E=I$ in the above mixed placement. Thus $F$ pairs $v_i,u_{\bar i}$
and $A$ pairs $w_{\bar i},v_{S i}$ for $i\in I$. Take
$$
 S=(\alpha,\beta),\qquad D L_i=R_{p i},\quad D R_i=L_{q i},\quad K=SD.
$$
Use phases 1,2,0 at $L,R,\bar I$ respectively, so
$$
\begin{array}{c|ccc}
 j&Wv_j&Wu_j&Ww_j\\\hline
 i\in L&w_{D i}&u_{K i}&v_{\overline{D i}}\\
 i\in R&u_{K i}&v_{\overline{D i}}&w_{D i}\\
 \bar i&v_{B i}&w_{\overline{S^{-1} B i}}&u_{\overline{B i}}
\end{array}
$$
Every $M$ label on a triple indexed by $I$ equals 1, so $T$ at
all barred slots has trivial labels. Write $x_i,z_i$ for labels at
$v_i,w_i$ on $I$. Then $M$ labels on the triple
$(v_{\bar i},w_i,u_{S i})$ are $z_i^{-1}, z_i x_{S i}, x_{S i}^{-1}$.
Thus all $u$ labels are determined, and
$$
\begin{aligned}
 x_i&=z_{D i} x_{K i},& z_i&=z_{D i}^{-1} && (i\in L),\\
 x_i&=x_{K i}^{-1},& z_i&=z_{D i} x_{K i} && (i\in R).
\end{aligned}
$$
The $W$ first return on $v_i$ is $BP$ with
$$
 P L_i=R_{p q p i},\qquad P R_i=L_{q\beta p\alpha q i}.
$$
On $u_{\bar i}$ the first return is $B S^{-1}B$. These two
families exhaust all $W$ cycles. The coefficient equality requires
$4n+1$ cycles, so even the maximum here misses it by one. To get $4n$ cycles take $B=P^{-1}$ and impose
$P^2=S^{-1}$. Before repair the remaining $2n$ edges on triples
of $I$ join $i$ to $S S^{-1} B i=B i$, after suppressing the
$u,w$ pairs, so the component count is $c(B)$.

## The common cube

In particular even attaining that maximum needs both first returns
to be identity. Change the names on $R$ so $p=1$ and write $Q=q$
in these names. Now $P L_i=R_{Qi}$ and $P R_i=L_{Q\beta\alpha Q i}$.
Hence $P^2=S^{-1}$ is equivalent to
$$
       \beta=Q\alpha Q^{-1},\qquad
       \alpha Q^2\alpha Q^{-1}\alpha Q^2=1.
$$
Putting $X=\alpha Q^2$ gives $X^2 Q^{-3} X=1$. Thus we have
exactly two permutations with
$$
                         X^3=Q^3=J.                              \tag{2}
$$
Conversely (2) determines all the data in these names.

Write $h_i=x_{L_i}$ and $y_i=z_{L_i}^{-1}$. The equations at $L$
determine $z_{R_i}=y_i$, while those at $R$ give
$x_{R_i}=h_{\alpha Q i}^{-1}$ and $h_{\alpha Q i}=y_{Q i}y_i$.
The remaining equation is $y_i=h_i h_{\alpha Q\beta i}$, or
$$
              y_i=y_{\alpha^{-1} i} y_{Q^{-1}\alpha^{-1} i}
                              y_{Q\beta i} y_{\beta i}.           \tag{3}
$$
This is reversible in every group.

Let $\bar X,\bar Q$ be the induced actions on the $k$ cycles of $J$.
Make an incidence graph of their cycles, with one edge per $J$ cycle.
Write $d$ for the number of components and
$$
                e=k-c(\bar X)-c(\bar Q)+d
$$
for its cycle rank. The binary nullity of (3) is at least $e$.
Indeed take a binary circulation and use its edge values as $y$,
constant along each $J$ cycle. On the quotient $\alpha=\bar X\bar Q$,
$\beta=\bar Q\bar X$. The right side of (3) becomes the four-term sum
$$
   y_{\bar Q^{-1}\bar X^{-1} i}+y_{\bar Q\bar X^{-1} i}
       +y_{\bar Q^{-1}\bar X i}+y_{\bar Q\bar X i}.
$$
At a triple the other two values sum to the third, while at a
singleton the value vanishes. Thus the sum reduces to
$y_{\bar X^{-1}i}+y_{\bar X i}=y_i$, as claimed.

At fixed $n,e$ there are at most $C^n e!$ simultaneous classes
of the maximum-cycle data. The incidence graph has degrees one and
three with the cyclic orders given by $\bar X,\bar Q$. Choose a
rooted ordered spanning forest, marking all omitted edge ends in
their local orders. Balanced parentheses and bounded local marks
cost at most exponentially many possibilities. The $2e$ ends can
be paired in at most $2^e e!$ ways. Give each edge the length
of its $J$ cycle in unary, a total of $n$. Both $X,Q$ commute with
$J$, so after choosing origins each arrow on cycles needs just a
cyclic offset. These cost at most $\prod_C |C|^2\le 4^n$ over
the cycles of $J$. This proves the estimate without assuming
transitivity or a bound on the orders upstairs.

Consequently any repair of this maximum-cycle family by adding or
replacing at most $O(n/\log(2n))$ scalar relations, with at most
exponentially many choices of repair per input, gives at most
exponentially many passing records. The circulation bound uses the
original letter set. Adding private letters does not help if
the old equations are retained, since the old kernel embeds by
setting the new letters to zero before imposing the extra rows.

[Checks of the matching placements, ranks and common cube](verify_five_turn_cubes.py).
