# One mixed square per matching in the path chart

Use the [short alternating paths](short-alternating-paths-in-the-universal-matching.md)
in the matching problem for the flag mother. Fix $Y^2=1$ and $Z$
jointly transitive on $n\ge1$ names. Let $\mathcal B$ consist of
involutions solving $BYB=ZBZ^{-1}$. Products act rightmost first.
For any involution $D$ define
$$
       x=YD,\qquad k_D(B)=(DYB)^2=[x,YB],
       \qquad [u,v]=u^{-1}v^{-1}uv .
$$
The estimates on fibres below do **not** require the reference $D$
to be a root.

## Paths

If every component of the two matchings $Y,D$ is a path, including
isolated names, every fibre of $k_D$ on $\mathcal B$ has size at most
the **shortest** path length counted in names. If the value of $B$
at any one chosen name is given, the reading is injective. In
particular this holds when the fixed set of $B$ is marked and
nonempty.

To prove it, equality of readings for $B,C$ says that
$(YB)^{-1}x(YB)=(YC)^{-1}x(YC)$. Thus $YMY$ commutes with $x$,
where $M=CB$. Since $Y$ inverts $x$, $M$ commutes with $x$ too.
The root equations give
$$
                    BZMZ^{-1}B=M^{-1}YMY=:U_M.                 \tag{1}
$$
On a path $x$ has one cycle. Indeed $\langle Y,D\rangle$ consists of
powers of $x$ and their products with $Y$. Starting at an end fixed
by either generator, a word reaching any name can be made even by
appending that generator on the right. Consequently $Y$ preserves
every cycle of $x$.

The support $S$ of $M$ is a union of whole $x$-cycles, so $YS=S$.
Also $BS=S$ since $BMB=M^{-1}$. The right side of (1) is supported
inside $S$. The left side has support $BZS$, so $ZS=S$.
Transitivity gives either $M=1$ or $S$ is the whole set. The latter
case also makes $U_M$ fixed-point-free. In particular two matchings
in the same fibre agreeing at one name are equal.

Fix $B$ in the fibre. For all its members $C_i$ let $M_i=C_iB$
and $U_i=U_{M_i}$. Each $M_i$ permutes the $x$-cycles, and $Y$
fixes them setwise. Thus $U_i$ preserves each cycle individually.
It commutes with $x$, so acts on each by a rotation. In particular
the $U_i$ commute with one another, hence so do the $M_i$ by (1).
For distinct members we have
$$
           U_{C_i C_j}=U_{M_i M_j^{-1}}
                         = M_j U_i U_j^{-1} M_j^{-1}.
$$
This is fixed-point-free. The rotations for $U_i$ and $U_j$ therefore
differ on **every** cycle. The shortest cycle proves the bound.

## A cyclic remainder

In general let $t$ be the number of alternating cyclic components
of $Y,D$, counting a common transposition as a cycle of two edges.
Each has two $x$-cycles, exchanged by $Y$, by following two edges
at a time. Specify $B$ on one representative of each of these
$2t$ cycles and on one name anywhere. Within one fibre of these
data and the reading, $M$ fixes the $2t$ cycles pointwise. The
remaining cycles are paths, so $YS=S$ as before, and the single
agreement forces equality. This gives at most $n^{2t+1}$ roots
per reading, at most $n^{2t}$ for $t>0$ as the extra agreement
can then be dropped.

### Counting only the exchanged cycles

For a sharper estimate let $c_j$ count the length-$j$ cycles of $x$,
and let $t_j$ count the pairs of these cycles exchanged by $Y$.
Thus $\sum_j t_j=t$. If $t>0$ then the size of each fibre is at most
$$
 \prod_j\binom{c_j}{2t_j}(2t_j-1)!!\,j^{t_j}
                    \ \le\ 2^{O(n)} t!,                       \tag{2}
$$
using $(-1)!!=1$. In particular unpaired path cycles do not have
to supply rotations once there is a cyclic component.

In the same notation as above, for $C_i$ in one fibre put
$$
 V_i=U_i Y=M_i^{-1}Y M_i .
$$
Each $V_i$ inverts $x$ since $M_i$ commutes with $x$. Its action on
the cycles of $x$ has exactly $t_j$ exchanges of length $j$, by
conjugacy under a permutation commuting with $x$. Record only the
exchanged cycles of $V_i$, their pairing and the image of one name
for each pair. There are $j$ possible images within the other cycle.
This specifies $V_i$ on both cycles by inversion and involutivity.

Suppose two records agree and write $N=C_i C_k=M_i M_k^{-1}$.
The permutation
$$
            U_N=M_k V_i V_k M_k^{-1}
$$
fixes every point of the cyclic components of $Y,D$. Indeed $V_i V_k$
is the identity on their common exchanged cycles, which $M_k$
takes precisely to the cycles exchanged by $Y$. Thus at each such
point $a$ we have $N Y a=Y N a$. In particular $a$ and $Ya$ are
both fixed by $N$ or both moved. On each path the support of $N$
is already $Y$-invariant since $N$ commutes with $x$. As in (1),
$N$ must be the identity or fixed-point-free. The latter is
impossible because $U_N$ has a fixed point when $t>0$.
This proves the first bound. For the second use
$(2t_j-1)!!\le 2^{t_j} t_j!$, $\prod_j t_j!\le t!$ and
$\sum_j j c_j=n$.

## The count in the universal family

For a nonempty family of passing roots counted in the short-path
chart, **any** of its members is a suitable path reference. Its
own matching has a fixed point because the two matchings are conjugate,
and a path has an end fixed by one of them. Thus every other root
also has a fixed point. Fixing the location of one common fixed
point, or the whole support by a bitmap, gives individual recovery.
Without those extra data the constant 155 suffices.

More precisely, write $k_n$ for the largest number of different
mixed squares in one row at a passing reference among the short-path
families on $n$ names, using zero for an empty inventory. For the
maximum family size $h_n$ in that chart,
$$
                 k_n\le h_n\le155 k_n .
$$
This uses no entropy or rank bound. In particular $k_n\le48n S_{6n}$
for $n\ge3$ and $S_N\le C^N\max_{n\le13536N} k_n$ for an absolute
$C$ by the cited transfer. This reduction controls multiplicities.
It does not bound the number of distinct readings exponentially.

[Checks of supports, rotations and the cyclic remainder](verify_one_reading.py)
