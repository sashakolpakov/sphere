# Two incidence matrices force a tree in an odd-window construction

Compose permutations rightmost first. On $n$ names choose $T,W$ and
a fixed-point-free involution $K$. Choose a subset $I$ containing
**at most one site per cycle of $T$**. Use three slots $A_i,B_i,C_i$
per name, plus one singleton $r_i$ for $i\in I$. Take
$$
\begin{aligned}
 J&=\prod_i (A_i\ B_{K i}\ C_i),\\
 D A_i&=B_i,\qquad D C_i=C_{W i},\qquad
 D B_i=A_{T i}\quad(i\notin I),\\
 D B_i&=r_i,\qquad D r_i=A_{T i}\quad(i\in I).
\end{aligned}
$$
This includes rewiring the entire $C$ list by an arbitrary permutation
independent of $T,K$. We ask for passes of the
[singleton odd window test](singletons-in-the-odd-window-test.md).
In fact we only require joint transitivity of $D,J$, the equality
$$
 c(D^{-1}J)+c(DJ)+c(D^2)=3n+|I|+2,                                 \tag{1}
$$
and trivial **abelianization** of the group (3) in that test.

There are at most $C^n$ simultaneous classes of such inputs.
The two permutation pairs
$$
                 (T,K),\qquad (\bar T,P)=(KTK,WK)                   \tag{2}
$$
are plane on each component. Even though their components can differ,
their incidence graph on the cycles of $T$ is a tree. The proof uses
integral rank and an orthogonal permutation on the original $n$ names.

## Components and cycle counts

Use $Q=KPK$, so $W^2=PQ$. Let $\mathcal A$ be the orbit partition of
$(T,K)$ and $\mathcal B$ that of $(T,P,Q)$, with $a,b$ parts. Write
$t=cT$, and let $b_0$ count the joint orbits of $\bar T,P$. Both
$\mathcal A$ and $\mathcal B$ partition the $T$ cycles into parts.
The bipartite multigraph on those parts has one edge per $T$ cycle.
It is connected because $T,K,W$ are transitive by the construction.

Set $L=D^{-1}J$ and $M=DJ$. Delete all singletons by bypassing them,
using a subscript 0. Then $L_0,M_0$ restrict to $K,TK$ on the $A$
list. On the other lists the steps are
$$
\begin{array}{ll}
 L_0 B_i=C_{Q^{-1}i},& L_0 C_i=B_{T^{-1}i},\\
 M_0 B_i=C_{Pi},& M_0 C_i=B_i .
\end{array}
$$
The two orbit systems are exactly $\mathcal A,\mathcal B$. The cycle
inequalities in these two sets read
$$
\begin{aligned}
       t+cK+c(TK)&\le n+2a,\\
       t+c(PQ)+c(P\bar T)+cP&\le 2n+2b .
\end{aligned}                                                      \tag{3}
$$
Here the products $M_0 L_0^{-1}$ are the restrictions of $D_0^2$,
and $QT$ is conjugate to $P\bar T$.

Every insertion $r_i$ subdivides an $L$ arrow out of $C_{T i}$ and
an $M$ arrow out of $A_{K i}$. Joint transitivity of $L,M$ follows
from abelian rank as in the [odd window proof](odd-positive-windows-and-a-square-root-in-the-mother.md#two-consequences-of-rank).
Indeed expanding a singleton into $(r_i\,x\,y)$ only replaces its
role in $L$ by $y$, fixes $r_i,x$ there, and subdivides the outgoing
$M$ step there through $y,x$. This leaves the joint orbit count
unchanged. Consequently the $T$ cycles with a cut in $I$ connect
$\mathcal A$ to $\mathcal B$ in the bipartite graph, and
$|I|\ge a+b-1$.

Each cut changes one distinct $D_0$ cycle from even to odd, so
$c(D^2)=c(D_0^2)-|I|$. Adding (3) and using (1) forces equality
in both inequalities and $|I|=a+b-1$. The cut edges form a spanning
tree. The second equality in (3) and the cycle inequality for
$(\bar T,P)$ give, in transposition length,
$$
                          |PQ|\le 2(b_0-b).                         \tag{4}
$$

## A unimodular matrix of edge differences

For the rest of the proof a permutation in a matrix formula acts on
entries by $(P v)_i=v_{P i}$. Products in cycle counts still refer to
the original permutations. Let $F$ be the matrix of indicator columns
of the $T$ cycles, and let $X$ be obtained from $(K-I_n)F$ by deleting
the columns for the cut cycles. Thus $X$ has
$$
                        s=t-a-b+1
$$
columns. We claim
$$
                   \Lambda=X^\top(I_n-P)X
                   \quad\text{is unimodular}.                      \tag{5}
$$

Work over any prime field. In additive notation use $u_i,v_i,y_i$
for the letters at $A_i,B_i,C_i$. The singleton letters vanish.
The triple equations become
$$
\begin{aligned}
 y_i&=v_i-v_{K i},& y_{W i}&=v_{K i}+u_i,\\
 u_{T i}&=u_{K i}-y_i\quad (i\notin I),&
 0&=u_{K i}-y_i\quad(i\in I).
\end{aligned}                                                      \tag{6}
$$
Suppose a vector $h$ is in the kernel of $\Lambda$. Extend it by
zero on the cut cycles, writing the extension $\widehat h$.
Set
$$
 y=Xh,\qquad
 \epsilon_i=y_{Pi}-y_{P K i}-2y_i
           =\big((K-I_n)(I_n-P)y\big)_i .
$$
The equalities use $Ky=-y$. In particular $K\epsilon=-\epsilon$.
The sums of $\epsilon$ around uncut $T$ cycles vanish by (5).
They vanish in aggregate on each $\mathcal A$ part by antisymmetry.
They also vanish in aggregate on each $\mathcal B$ part because
$P$ preserves the part of $i$ and the part of $K i$ separately,
using $K P=Q K$ on sites. Thus the remaining individual sums vanish
by leaf removal in the tree of cuts.

Choose $f$ constant on $TK$ cycles with
$f_{Ti}-f_i=\epsilon_i$. To justify existence, $f_{Ti}=f_{K i}$,
so the difference map takes values in the antisymmetric arrays
with zero sums around $T$. The latter space has dimension
$cK-t+a$ by the incidence rank on the $T$ vertices with edges $K$.
The image has dimension $c(TK)-a$, which is equal by (3).

We may add a constant to $f$ separately on each $\mathcal A$ part.
We may also add a constant to $\widehat h$ on each $\mathcal B$
part, recomputing $y=(K-I_n)F\widehat h$ after this change.
The latter adjustment adds a $P$-invariant array to $y$ and hence
does not affect $\epsilon$. Take $u=F\widehat h+f$ using these
adjustments, chosen to make $u_{T i}=0$ for $i\in I$. They exist
since each equation prescribes the sum of the two new constants
at the ends of one tree edge.

Now $u_{T i}=u_{K i}-y_i$ and $u_{T i}-u_i=\epsilon_i$ everywhere.
These give
$$
       u_i-u_{K i}=y_i+y_{P K i}-y_{P i}.
$$
So $v_{K i}=y_{W i}-u_i$ defines the remaining variables and
satisfies (6) since $W=P K$ on sites. By the assumed rank, $y=0$.
Thus after adjustment $\widehat h$ is constant on every $\mathcal A$
part. Originally it was therefore a sum of constants on the two
parts incident to each $T$ cycle. Its original zeros on the tree
force it to vanish everywhere. This proves nonsingularity modulo
every prime and hence (5).

## Both copies of the displacement space

Write $A=I_n-P$ as a matrix and $E=\operatorname{im}(A X)$ over
the rationals. This space has dimension $s$ by (5). The matrix
$$
       P_* = I_n-A X\Lambda^{-\top}X^\top A^\top
$$
is an integral orthogonal permutation. Indeed
$A^\top A=A+A^\top$, so $(A X)^\top(A X)=\Lambda+\Lambda^\top$
and multiplication gives $P_*P_*^\top=I_n$. It is integral by
(5) and fixes the all-ones vector. Also
$$
     P_* X=P X,\qquad \operatorname{rank}(I_n-P_*)=s .
$$

Let $Z$ have the indicator columns of the classes of identical rows
of $X$, and write $X=ZU$. Since $K X=-X$, the involution $K$
permutes these classes by an involution $K_0$ with
$K Z=Z K_0$ and $K_0 U=-U$. The two permutations $P_*,P$ agree
on $X$, so they agree on $Z$. Consequently
$$
    \operatorname{rank}(Z^\top A)
       =\operatorname{rank}(A Z)
       =\operatorname{rank}((I_n-P_*) Z)\le s.
$$
The first equality uses $A^\top=-P^\top A$. Since
$U^\top Z^\top A X=\Lambda$, equality holds. In particular
$$
                 E_0=Z^\top E=Z^\top\operatorname{im} A
$$
has dimension $s$ and $U^\top$ restricts to an isomorphism on $E_0$.
Its inverse there is the integral matrix
$Z^\top A X\Lambda^{-1}$.

If $E_0$ meets $K_0 E_0$ nontrivially, take a primitive integral
vector $v$ in the intersection. Then $v+K_0 v$ lies in $E_0$
and is killed by $U^\top$, so $K_0 v=-v$. The vector $U^\top v$
is even in every entry by pairing opposite rows of $U$. Its
integral inverse would make $v$ even, impossible. Thus the
intersection is zero. Projecting by $Z^\top$ now gives
$$
                       E\cap K\operatorname{im} A=0.               \tag{7}
$$

Put $V=\operatorname{im} A$, $V'=KV=\operatorname{im}(I_n-Q)$
and $r=\dim(V+V')-\dim V$. By (7), $r\ge s$.
The rank of $P^\top-Q$ is at least $2r$. Modulo $V'$ its
image has dimension $r$, since $P^\top-I_n$ has image $V$.
On $V^\perp$ its image lies in $V'$ and has dimension $r$,
since its kernel there is $(V+V')^\perp$. This proves
$$
                         |PQ|\ge 2s .                              \tag{8}
$$
Indeed the rank is the transposition length of a product of $P,Q$,
which is independent of their order.

## The tree and count

The second pair in (2) becomes $(T,Q)$ by conjugating with $K$.
The bipartite graph on $\mathcal A$ and the $(T,Q)$ components,
with one edge per $T$ cycle, is connected because $T,K,Q$ are
transitive. Thus $b_0\le t-a+1=b+s$. Together (4) and (8) force
equality. The graph is a tree, and equality in (4) means
$(T,Q)$ is plane on every component.

Record this tree by starting with a rooted component map of
$(T,K)$, marking one site per $T$ cycle. Each cycle leads to a
component map of $(T,Q)$ rooted at the marked site of its matching
cycle. A rooted component gives a deterministic order on its sites
by traversing its two generators, and hence on its other $T$ cycles.
Process these in order, switching maps at each step, always recording
the mark on each new cycle. This identifies every cycle in both
maps, since the common rotation is $T$. The tree property requires
no further identifications. The total map size is $2n$, so this
costs $O(n)$ bits by the rooted plane map code (tree, edge ends in
corners and noncrossing matching). It recovers $T,K,Q$, and hence
$P,W$. Record $I$ in $n$ bits. This proves the exponential bound.

[Finite checks of the matrices and tree identities](verify_odd_window_incidence_tree.py).
