# Correlated triangle costs in the cubic mother

Fix coefficients $Y,Z$ in the [cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md),
use rightmost-first composition and count roots $K$ with
$$
                 K^2=YKZ,\qquad
     G_K=\langle x_i\mid x_i x_{Ki}=x_{Zi}\rangle=1 .
$$
Call a pair of coefficients plane if it is transitive and
$c(Y)+c(Z)+c(Y^{-1}Z)=n+2$, counting all cycles on its $n$ names.

For $K$ uniform in a fixed family, let $w_e$ be minus the binary
logarithm of the probability that arrow $e$ occurs, and let $h_T$
be the analogous cost for a [triangle](triangle-completions-in-the-cubic-mother.md)
$$
     T_i=(i\to Ki,\quad Ki\to K^2 i,\quad Zi\to KZi).
$$
Each arrow occurs once in each role. For a true incidence of $e$
in $T$, $h_T-w_e$ is the information of that completion conditional
on the specified arrow in that role. Summing over any perfect
matching of the true incidences gives the same quantity
$$
                     C(K)=\sum_T h_T-\sum_e w_e .
$$

**Result.** For each even $r\ge4$ there are fixed plane coefficients
on $n=6r(116r+58)$ names, with $Y$ involutive, admitting a family
of $r/2$ distinct passing roots. All the actions preserve a common
partition into blocks of size $r$. Every root in the family satisfies
$$
              C(K)\ \ge\ \frac{r^2}{2}\log_2(r/2)
                         =\Omega(n\log n).
$$
Thus even full passage and plane coefficients permit the same
global choice to be charged at linearly many different incidences.
An upper bound on the number of roots by a code which uses the
information from earlier completions is consistent with this
example. The example concerns the sum of marginal costs.

## Joining the permutations

Start with disjoint systems $K,Y,Z$. A port $s$ means a target of
$Z$. For disjoint pairs of ports let $\sigma$ be their product
of transpositions. Keep $K$ and put
$$
               Z'=\sigma Z,\qquad Y'=Y(K\sigma K^{-1})^{-1}.
$$
This preserves $YKZ$. For every port used, $Ks$ will be independent
of the choice of root. In the group equations, pairing $s,t$
exchanges the right sides of precisely the two rows with targets
$s,t$. We can therefore compute a piece with formal group elements
in place of its port right sides, and then substitute the actual
letters at its partners.

Write $W=Y^{-1}Z$. Mark the two points $Ks,Y^{-1}s$ of each port
on the $W$ cycles. Suppose the two marks of each port are on one
cycle, the marks are distinct and no two port pairs interlace in
a cycle. Joining two disjoint systems by one port pair preserves
plane equality and transitivity. Indeed one $Y$ cycle and one $Z$
cycle merge with their counterparts. The new $W$ is obtained by
left multiplication by
$$
                   (Ks\ Kt)(Y^{-1}s\ Y^{-1}t).
$$
The first exchange in traversal order joins two cycles, the
second splits the resulting cycle. On each original cycle the
cut is at the two marked points. Every unused port has both its
marks on one of the two remaining intervals, and its marks do
not change. Consequently all joins along a tree of pieces can
be made in succession.

## The finite pieces

Images below start at zero. Use the two roots $D_+,D_-$ of the
[eight-name pair](independent-solutions-of-one-connected-twisted-square.md),
with the following order of the choices.
$$
\begin{array}{c|rrrrrrrr}
Y_0&1&3&4&0&2&6&7&5\\
Z_0&2&1&0&3&5&4&6&7\\
D_+&1&2&4&7&3&6&0&5\\
D_-&1&5&7&0&2&6&4&3
\end{array}
$$
On seven levels take
$$
 k=(0,2,1,4,5,6,3),\quad z=(3,4,5,0,1,6,2),\quad
 y=k^2 z^{-1} k^{-1},\quad a=(-1,2,-1,-2,1,1,1).
$$
On names $8i+j$ take $K$ over $k$ with transport $D^{a_i}$
from level $i$, for $D=D_+$ or $D_-$. Use $Z$ over $z$ with
$Z_0$ at level 5 only and $Y$ over $y$ with $Y_0$ at level 3
only. All unspecified transports are identity.
The square follows from $a_i+a_{ki}-a_{zi}=[i=5]$,
$a_{z5}=1$, $kz5=3$ and $D^2=Y_0DZ_0$.

These pieces are transitive with cycle counts $(19,22,17)$.
Use the ports $s=10,t=31,b=12$. Their marks $(Kp,Y^{-1}p)$
for $p=s,t,b$ are $(19,42),(36,30),(23,44)$ for either choice.
They occur on a single cycle in order $19,36,44,23,30,42$.
We also use a left end piece obtained from $D_-$ by the internal
exchange $(s\ t)$ above. Its counts are $(18,21,19)$, it is
transitive and its only needed port $b$ has both marks on one
cycle. The last kind of piece has two names, $K=Z=(0\ 1)$,
$Y=1$ and port 0. Its port letter is always trivial, since row
0 is $x_0 x_1=x_1$. Row 1 determines $x_1$ from the external
right side. We use this piece to set other port right sides to
one.

Here is the group calculation on a 56-name piece. Write $P,N,H$
for the external right sides at $s,t,b$, and $S,T,B$ for the
local letters $x_s,x_t,x_b$. All words are multiplied in
traversal order. No commutativity is assumed.

| Piece | External right sides | Remaining relation | Output |
|---|---|---|---|
| Main, $D_+$ | $P,N,H$ | none | $S=HPN^{-1}P$, $T=NP^{-1}H^{-1}$, $B=HPN^{-1}$, $x_0=B$, $x_1=1$ |
| Ordinary side, $D_+$ | $P,1,1$ | none | $S=P^2$ |
| Reset side, $D_-$ | $P,1,1$ | $P^{-1}=1$ | $S=x_{23}^{-1}$ |
| Left end | only $H$ at $b$ | $H=1$ | $B=x_{27}^{-1}$ |

The first two rows eliminate all local letters. In each of the
last two rows just the indicated free letter remains. In all four
cases every eliminated letter is a word in the remaining letters
and the external inputs.

For reproducibility the following finite reduction gives the table.
Use the rows $[x_i,x_{Ki},R_{Zi}^{-1}]$ in increasing order of $i$,
where $R_p=x_p$ except at the specified targets. Omit identities
and keep a list of output words initially equal to the individual
letters. The [checker](verify_correlated_triangle_costs.py) performs
the calculation on these four fixed lists.

1. Of the rows containing a local letter exactly once, counting
   both signs together, take a shortest one, breaking ties by
   original row order. Take its first such occurrence.
2. For $u x^\epsilon v$ delete this row and replace $x$ everywhere
   by $(vu)^{-\epsilon}$. Freely reduce every word and cyclically
   reduce each surviving row, preserving order.
3. Stop when there is no eligible row. In table order the counts
   of deleted rows are $56,56,55,55$. The residual rows and
   reduced output words are those displayed.

Each substitution solves exactly one relation for one local
letter. This proves the calculation for every choice of external
group elements, including when other equations later identify them.

## The chain equations

Use $r$ main pieces indexed $1,\ldots,r$. Join $t_j$ to
$s_{j+1}$, the left end's $b$ to $s_1$, and a two-name end to
$t_r$. Join $b_j$ to port $s$ of its own side piece. Each side
piece has two further two-name ends joined at $t,b$. At one
position $m\in\{r/2+1,\ldots,r\}$ take the reset side and use
ordinary sides elsewhere. All the joins form a tree and use fixed
port images. This gives common plane coefficients on $116r+58$
names.

For the lift, put an extra factor $u$ on the left of the right
side in just one row, the row at the **old** $Z$ preimage of
the left end's $b$. The external input at this port is now
$uS_1$. Use $T_0$ for the letter of the left end at $b$,
$S_{r+1}=1$, and $H_j$ for the letter of side $j$ at $s$.
The table gives
$$
 \begin{gathered}
   S_1=u^{-1},\qquad B_j=T_j^{-1},\qquad
   S_j=T_j^{-1}T_{j-1},\qquad
   T_j=S_{j+1}T_{j-1}^{-1}H_j^{-1},\\
   H_j=T_j^{-2}\quad(j\ne m),\qquad T_m=1 .
 \end{gathered}
$$
Indeed $P=T_{j-1}$ and $N=S_{j+1}$ on the main piece.
For $j\ne m$ the last main-piece equation gives
$S_{j+1}=T_j H_j T_{j-1}=S_j$. Hence
$$
    S_j=\begin{cases}u^{-1}&j\le m,\\1&j>m,\end{cases}
       \qquad T_j=u^{\min(0,j-m)}\quad(0\le j\le r).
$$
The reset value is fixed by $H_m=T_m^{-1}S_{m+1}T_{m-1}^{-1}=u$.
These formulas satisfy the equations for every $u$, including
at the two ends. They fix the two free letters of the table.
Thus every local letter is a power of $u$ and the equations
impose no further condition on $u$.

## Passing in every cyclic degree

First take the infinite cyclic group generated by $u$.
Write $v_i$ for the exponent at letter $x_i$ and $e_i$ for the
indicator of the one row with the extra factor. With $K,Y,Z$
now the joined permutations we have
$$
                    v_i+v_{Ki}=e_i+v_{Zi}.
$$
On the product with $\mathbb Z/d$ lift the three permutations
by adding $v_i,0,e_i$ respectively at name $i$. The equation
gives the square. Exactly one cycle of $Z$ and one of $Y^{-1}Z$
has return one, all others have return zero. The new cycle sum
is therefore $d(116r+58)+2$, with transitivity from the full
cyclic return.

To verify the full group test let $G$ be the native group on
the lifted names and denote its generators by $g_{i,h}$.
Use the group of elements $(a,p)$ with $a\in G^{\mathbb Z/d}$
and $p\in\mathbb Z/d$, multiplying in traversal order by
$$
           (a,p)(b,q)=((a_h b_{h+p})_h,p+q).
$$
Take $u=(1,1)$, a pure shift, and $x_i=((g_{i,h})_h,v_i)$.
The lifted native equations say exactly
$x_i x_{Ki}=u^{e_i}x_{Zi}$. The chain calculation forces every
$x_i$ to be a power of the pure shift. Consequently all $g_{i,h}$
are trivial.

## What the record charges

Take $d=r$. In each of the first $r/2$ main pieces,
$x_0=B_j=u^{m-j}$ and $x_1=1$. The base arrow at 1 leads to 0.
Thus at each level the first arrow of row 1 is fixed, while
its second arrow determines $m$ from the shift. These rows
already contribute at least $r^2\log_2(r/2)/2$ bits, using
role one for the perfect matching throughout.

Finally use the [sixfold two-layer embedding](equal-involutions-in-a-two-layer-extension-of-the-mother.md#the-unequal-case-contains-the-full-mother-problem)
to make $Y$ involutive. We recall the substitution to check
both the entropy and the hypotheses. Write $D$ for the input
root, $Y_*,Z_*$ for its coefficients, $X=Z_*^{-1}$. In each of
two layers use names $x_i,y_i,z_i$ and put
$$
 \begin{gathered}
 t(x_i)=z_{Xi},\qquad t(y_i)=y_{Y_*i},\qquad t(z_i)=x_i,\\
 A=\prod_i(x_i\ y_{Di}),\qquad C=\prod_i(z_i\ y_{Di}).
 \end{gathered}
$$
The new $Z$ maps layer 0 to 1 identically and layer 1 to 0
by $t$. The new $K$ does the same with $A,Ct$. The square
holds with $Y$ swapping $y_i,z_i$ on layer 0 and $x_i,z_i$
on layer 1. Indeed $ACA$ and $CtAt^{-1}C$ give these respective
layer 1 and layer 0 actions by $D^2=Y_*D Z_*$. The swaps and the
$Z$ steps give transitivity. For input size $q$ the three cycle
counts are $4q$, $c(Y_*)+c(Z_*)$, $q+c(Y_*^{-1}Z_*)$.
The projection forgetting the cyclic level still gives a common
block system.

Denote the letters at the $Z$ preimages of $(0,j),(1,j)$ by
$u_j,v_j$. The rows are $u_jv_{Cj}=v_j$ and $v_j u_{tAj}=u_{tj}$.
They give inverse letters on the pairs of $C,A$ respectively,
and kill letters at their fixed points. With $a_i=v_{x_i}$ we
obtain
$$
 u_{x_i}=v_{z_i}=1,\qquad
 u_{z_i}=a_i,\qquad u_{y_{Di}}=v_{y_{Di}}=a_i^{-1}.
$$
The second row at $x_i$ reduces to $a_{Xi}a_{DXi}=a_i$.
Thus passage follows from passage of the input.

In the first row at $z_i$ the third arrow, at $v_{z_i}$, is
fixed. Its first arrow leads to $(0,y_{Di})$ and determines
$Di$. Take $i$ to be the lifted name 0 at each of the levels
and main pieces counted above. These triangles give the same
lower bound using role three throughout. The size is now the
stated $6r(116r+58)$.

The [finite verifier](verify_correlated_triangle_costs.py) also
checks the joins, the integer shifts, the cyclic lifts and the
two-layer embedding at $r=4,6$.
