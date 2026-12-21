# Two hub rotations in the four-return mother

Compose permutations rightmost first. Write $c(F)$ for cycle count,
$|F|=n-c(F)$ for transposition length on $n\ge1$ names. A plane pair
in difference convention acts transitively and satisfies
$c(F)+c(G)+c(G^{-1}F)=n+2$.

Choose $F,G,\tau,\gamma$ on the same names. Put
$$
 p=G^{-1}\gamma,\qquad q=\tau F,\qquad u=\tau\gamma,
 \qquad v=G^{-1}F,\qquad L=\gamma^{-1}\tau .
$$
Require both $(F,G)$ and $(F,L^{-1}GL)$ to be plane pairs, and require
$$
 p u^{-1}q v^{-1}=1,\qquad |p|+|u|+|q|+|v|=2n-2.                 \tag{1}
$$
The product identity is automatic. Use the following group test
over every group, with two lists $A,B$ and the abbreviation $D$.
$$
 D_i=A_i B_i^{-1},\qquad D_{\gamma i}=A_{Gi} A_i^{-1},\qquad
 D_{\tau i}=B_i B_{F^{-1}i}^{-1}.                               \tag{2}
$$
Require $A,B$ to be equal constant lists. Equivalently pin one value
and require triviality, since common right translation preserves (2).

The number of passing simultaneous classes is at most
$48\cdot 12^{12n} S_{24n}$ with $S_N$ the unmarked sphere count.
We give the transfer and a bound on the remaining registration
ambiguity. The [partial permutation specialization](arbitrary-paths-in-the-quartic-hub-test.md)
reduces (2) to positive words of length at most four.

## The square test without polygon restrictions

Use the [four-return square test](two-hamilton-cycles-in-the-four-return-mother.md#from-first-returns-to-the-three-tests)
with permutations $U,X,Y$ on $2m$ sites. Here $X,Y$ are fixed-point-free
involutions. Require
$$
 c(U)+c(UX)+c(UY)+c(UYX)=2m+4 .
$$
Write $x_i=x_{Xi}$ with one value pinned. Use one row per $Y$ pair
$$
                         x_i x_{Ui}^{-1}x_{Yi}x_{UYi}^{-1}=1.
$$
Triviality suffices for transfer by the four matchings $(1,U,UY,X)$
even when neither alternating polygon is prescribed.

Indeed in the binary test before pinning the kernel has dimension one.
Every function constant on the orbits of $(U,X)$ or of $(UY,X)$
solves the rows, so both pairs are transitive. There is just one
row dependency since there are $m$ rows on $m$ variables. Summing over
the $Y$ pairs in each $(U,Y)$ orbit gives a dependency, hence
transitivity. The same argument applies to $UX,XYX$ by starting
the new row at $Xi$. Thus the pairs $(U,UY),(UX,UYX)$ are also
transitive. Each of the four comparisons bounds its two cycle counts
by $m+2$, since the relative permutation is conjugate to a matching.
The total forces equality in all four. Now the square substitution
in the cited proof integrates the $x$ on the compatible $(U,UY)$
cycles, giving exactly the
[free-involution test](one-free-involution-in-the-flag-mother.md).
The [six-word transfer](a-single-imprimitive-target-for-sphere-triangulations.md#counting-on-one-block-with-six-words)
and [48 readings](fixed-closed-manifold-groups-in-the-six-return-count.md#uniform-recovery-cost)
therefore apply at size $4m$. The four named matchings determine
$U,X,Y$ up to simultaneous renaming.

## Construct the two layers

Take $6n$ labels $d_i,e_i,p_i,f_i,r_i,h_i$, with $p_i$ a role
distinct from the permutation $p$. Set
$$
 \begin{aligned}
 Q&=(d_F)(e_{G^{-1}})\prod_i(p_i\ f_i\ r_i\ h_i),\\
 P&=\prod_i(d_i\ p_i)(e_i\ r_i),\\
 R&=\prod_i(p_i\ h_{\tau i})(r_i\ f_{\gamma i}).
 \end{aligned}
$$
The first two factors of $Q$ apply the indicated permutations on
their roles. On two copies $E,O$ of all labels take
$U=(P,Q^{-1})$, $X$ exchanging copies identically, and
$Y$ pairing $E_j$ to $O_{QRj}$. Here $m=6n$.

Since $UY$ sends $E_j$ to $O_{Rj}$ and $O_j$ to $E_{PRQ^{-1}j}$,
the counts for $U,UX,UY,UYX$ are
$$
 c(P)+c(Q),\quad c(PQ),\quad c(PRQ^{-1}R),\quad
 c(PRQ^{-1})+c(R).
$$
Inversion and cycling give $c(PRQ^{-1}R)=c(RPRQ)$ and
$c(PRQ^{-1})=c(PQR)$. Every cycle of $PQ$ meets the $d$ labels,
with first return $G^{-1}F$. For $RPRQ$ the analogous return is
$L^{-1}G^{-1}LF$. In fact $RPR$ pairs $d_i$ with $h_{\tau i}$
and $e_i$ with $f_{\gamma i}$, so the roles encountered before
returning to $d$ are $h,p,e,f,r$. Both counts are $n+2-c(F)-c(G)$.
In $PQR$ suppress the $d,e$ steps. The $p$ labels follow $F\tau$,
the $r$ labels follow $G^{-1}\gamma$, and the remaining $f,h$
alternate with return $\tau^{-1}\gamma^{-1}$ on $f$.
Thus $c(PQR)=c(q)+c(p)+c(u)=n+c(F)+c(G)$ by (1) and the
first plane equality. Together with $c(P)=c(R)=4n$ and
$c(Q)=c(F)+c(G)+n$ this gives the required sum $12n+4$.

## Eliminate the square rows and recover the input

Give the same label $x_j$ on $E_j,O_j$ and put $t_j=x_{Pj}$.
Writing $w_j=t_{Pj}t_j^{-1}$, the square relations
$$
                       x_i x_{Pi}^{-1}=x_{Ri}x_{QRi}^{-1}
$$
are exactly $t_{PQj}=w_{Rj}^{-1}t_{Pj}$ at $j=Ri$.
With $A_i=t_{e_i}$ and $B_i=t_{d_i}$ the rows at $d,e,p,r$ force
$$
 t_{p_i}=B_{F^{-1}i},\qquad t_{r_i}=A_{Gi},\qquad
 t_{f_i}=B_i,\qquad t_{h_i}=A_i .
$$
For example $R$ fixes $d_i$, giving $t_{p_{Fi}}=t_{d_i}$.
At $p_i$ its image $h_{\tau i}$ is fixed by $P$, giving
$t_{f_i}=t_{d_i}$. At $f_{\gamma i},h_{\tau i}$ the remaining
rows in order are
$$
 A_i A_{Gi}^{-1} A_{\gamma i}B_{\gamma i}^{-1}=1,\qquad
 B_i B_{F^{-1}i}^{-1} B_{\tau i}A_{\tau i}^{-1}=1 .
$$
These give exactly (2) and every elimination reverses uniquely.

Colour the $12n$ sites by layer and role. Then $X$ registers
the layers, $U$ supplies $P,Q$, and $Y$ supplies $R$. The four
roles in a station are registered by $Q$, and $P$ attaches the two
hub labels to each station. This reads $F,G,\tau,\gamma$ up to
a common renaming, with at most $12^{12n}$ choices of colouring.

## The last transitivity condition and registration ambiguity

The four factors in (1) are jointly transitive on any binary pass.
Indeed let $x$ be any list constant on their joint orbits. Write
$$
 h_i=x_{F^{-1}i}=x_{G^{-1}i}=x_{\tau i}=x_{\gamma^{-1}i}.
$$
These equalities follow from $v,q,u$ invariance. Add the two
families of additive rows of (2), written as $A_{Gi}-A_i-D_{\gamma i}$
and $B_i-B_{F^{-1}i}-D_{\tau i}$, with weights $x_i$ and $-h_i$.
The result vanishes since
$$
 x_{G^{-1}i}-x_i=h_i-h_{Fi}
      =x_{\gamma^{-1}i}-h_{\tau^{-1}i}=h_i-x_i.
$$
There are $2n$ variables and $2n$ rows with just the common constants
in the kernel. Thus there is room for only one independent such
dependency.

Consequently the quadruple in (1) has at most exponential inventory
up to renaming. Take a star at every slot, joining it to the four
cycle vertices for the factors $p,u^{-1},q,v^{-1}$. At the star
use the cyclic order reading the factors from right to left,
and at each cycle vertex use its indicated rotation. The system
is connected, with $4n$ edges, $3n+2$ vertices and $n$ circuits
by the product identity. This is the plane equality. A spanning
tree and a noncrossing pairing of the remaining ends encode it
with linearly many bits, including a finite colouring for the factors.

Separately $(F,G)$ has exponential inventory by its plane equality.
The two records agree on $v$. A bijection on cycles of each length
and a cyclic offset on each cycle determine their registration.
Then $\gamma=Gp$ and $\tau=qF^{-1}$ are known. If $a_j$ counts
the $j$-cycles of $v$, the number at this profile is at most
$C^n\prod_j a_j!$ for some absolute $C$, since the offsets cost
at most $\prod_j j^{a_j}\le 2^n$.

[Permutation, dependency, recovery and free-word checks](verify_two_hub_rotations.py)
