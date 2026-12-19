# Fixed sites on three-cycle common returns

Fix the [two actions on the common return](aligning-two-actions-on-the-same-return-in-the-cubic-mother.md),
using rightmost-first composition on $n$ names. We have $Y,Z$
on the first set of names, $J_0,V$ on the second and an alignment
$p$ with
$$
 W=Y^{-1}Z,\quad pW=V^{-1}p,\quad J=p^{-1}J_0p,\quad
 A=Z^{-1}YZ,\quad K=ZJ .
$$
Assume $Y,J_0$ are involutions, $\langle W,J\rangle$ is transitive,
every $Z$ cycle has length two or three and every $K$ cycle has
length at least twelve. Require
$$
 K^2=YKZ,\qquad
 T_K\colon x\mapsto (x_i+x_{Ki}+x_{Zi})_i
      \quad\text{invertible over }\mathbb F_2 .
$$
The binary condition is necessary for triviality of the native
group. We use
$$
 Z=WA,\quad JZJ=AJZ,\quad K^2=WJZ,\quad WJK=KZ .              \tag{1}
$$

**Theorem.** Fix $p$ outside a union $U$ of three-cycles of $W$.
Allow fixed points of $A,J$ in $U$, but no transposition of either
involution with both ends in $U$. Suppose that every cycle in $U$
with an $A$-fixed site also has a $J$-fixed site. Alternatively,
allow arbitrary $A$-fixed sites if $J$ has no fixed site in $U$.
Let $u_1$ count cycles in $U$ with a $J$-fixed site and let $u_0$
count the remaining ones. The number of alignments at these counts
is at most
$$
                  2^{O(n)}
                   \left\lfloor\frac{2u_0+u_1}{12}\right\rfloor ! .
$$
This is a conditional bound. In the case without any internal
fixed points see also the [bound using empty cycles](three-cycles-in-the-independent-common-return.md).

## The variable arrows

Partition by two bitmaps, $\operatorname{Fix}(J)$ in the first
action and $p(\operatorname{Fix}(A))$ in the second. Work within
one part. Let $L\subseteq U$ be the set of sites where $p$ varies
within the part. It is a union of $W$ cycles. Every hidden cycle
has at least one nonfixed $J$ site, since otherwise it would be
a whole orbit of $W,J$, contradicting transitivity and $n\ge12$.

In each alignment the support $S$ of variation of $J$ is exactly
the union of the $J$ pairs crossing between $L$ and its complement.
Indeed if $i\in L$ is not fixed by $J$, its partner lies outside
$U$. The formula $p(Ji)=J_0 p(i)$ forces the partner to vary.
Its own image under $J$ must vary too by involutivity. Fixed
points are marked. Whenever both ends are outside $L$, the
alignment is constant at both ends and the pair is constant.

No row $(i,Ki,Zi)$ contains exactly one occurrence in $S$, with
repetitions counted. Any two of the three actual $J$ arrows force
the third by $JZJi=AJZi$. To recover the first when the other
two agree, read the arrow from $AJZi$ backwards to $ZJi$, then
apply $Z^{-1}$. Call a row **full** if all three occurrences are
in $S$.

## Alternation even with fixed points

For a full row write $j=Ji$. The six crossing positions in the
[closed walk](erasing-common-returns-by-the-remaining-flow-rank.md#the-six-crossings)
are, on the first set of names,
$$
                        i,\ j,\ Zj,\ JZj,\ JZi,\ Zi .           \tag{2}
$$
The crossings alternate $p,p^{-1}$, with fixed steps
$J_0,Z,J_0,A,J_0,Z^{-1}$ respectively after them. Each of the
three $J_0$ steps joins one site of $L$ to a site outside $L$,
so exactly three positions of (2) belong to $L$.

They must alternate with the other three. Otherwise two
consecutive positions of $L$ straddle an $A,Z$ or $Z^{-1}$
step. For an $A$ step the site is fixed by $A$. For a forward
$Z$ step the source is fixed by $A$, since $Z=WA$ and $U$ is
$W$-invariant. For the reverse step the same holds at the
destination. In the second action the two crossings with their
intervening step can therefore be replaced by the identity,
$V^{-1}$ or $V$ respectively. This replacement is valid for
every alignment in the part at that same second-action name.
For the forward step check membership in $p(\operatorname{Fix}(A))$
at the start, and for the reverse step check it after applying
$V$. All other crossings except one are constant. Starting
immediately after the remaining crossing, the closed walk with
this replacement determines its two ends, contradicting variation.
This argument also applies to repeated occurrences.

## A skipped step forces a short orbit

Take $h=\mathbf1_L$ and $x_i=h_i+h_{Ji}=\mathbf1_S(i)$.
The entries of $T_Kx$ are one precisely at full rows. They
agree on $J$ pairs, and sum to zero around every $Z$ cycle,
since $x_{Ki}=h_{Ki}+h_{KZi}$ by (1).

For a full pair orient its edge between the $Z$ cycles from the
cycle of the end $i\in L$ to the cycle of $j=Ji$. By alternation
we have $Zi,j,JZj\notin L$ and $Zj=Ki,JZi\in L$. Thus the
source uses an exit from $L$ and the target an entrance. Each
$Z$ cycle has at most one of each. Even parity forces a disjoint
union of directed cycles, with a loop allowed at this stage.

Write $i_t$ for their successive chosen ends, indexed cyclically
on one such cycle. The next exit after $Ji_t\to Ki_t$ has source
$i_{t+1}=Ki_t$ or $i_{t+1}=ZKi_t$. Call the second case a skip.
On a skip the $Z$ triangle runs
$$
                Ji_t\ \to\ Ki_t\ \to\ i_{t+1}\ \to\ Ji_t .
$$
Both $Ki_t$ and $i_{t+1}$ lie in $L$. Hence $A$ fixes $Ki_t$,
and $i_{t+1}=WKi_t$. Also $K^2 i_t=WJZi_t\in L$ and
$J K^2 i_t=W^{-1}K i_{t+1}\in L$. Thus $J$ fixes $K^2 i_t$.
This already excludes a skip if $J$ has no fixed site in $U$.

In the other case, suppose a skip occurs just after an ordinary
step $Ki_{t-1}=i_t$. Write $c=Ki_t$. Then the three sites
$$
        c,\qquad Wc=i_{t+1},\qquad
        W^{-1}c=W^{-1}K^2 i_{t-1}=JZi_{t-1}
$$
are all in crossing $J$ pairs by fullness. The cycle has an
$A$-fixed site $c$ but no $J$-fixed site, which was excluded.
Thus one skip forces every step on the cycle to be a skip.

If all steps skip, then $K i_{t+1}=W K^2 i_t$ since $J$ fixes
$K^2 i_t$. Consequently
$$
     i_{t+2}=W^2 K^2 i_t=JZi_t=i_{t-1},
$$
using $W^3=1$ on $L$ and the preceding $Z$ triangle. But
$b_t=Zi_t=Ji_{t-1}$ satisfies $K b_t=b_{t-1}$. This gives
a $K$ cycle of length at most three, impossible. No skips occur.

Every directed cycle is now an actual $K$ cycle in $L$. For
each chosen end $i_t$ both $i_t$ and $W^{-1} i_t=JZi_{t-2}$
are nonfixed under $J$. On a three-cycle with a fixed site this
leaves at most one possible chosen end, since the fixed site
must be $W i_t$. Hence there are at most $3u_0+u_1$ chosen
ends. Each directed cycle uses at least twelve.

In fact $3u_0$ can be replaced by $2u_0$. As in the
[independent case](three-cycles-in-the-independent-common-return.md#local-restrictions-at-the-ends-of-runs),
suppose $x,Wx$ are both chosen ends. Then $Ax=Z^{-1}Wx=JK^{-1}Wx$
so $JAx\in L$. The $WJ$ cycle through $Zx$ starts with
$Zx\to K^2 x\to WJ K^2 x$. Its length is two or three by (1).
In length three the final step gives $JAx=WJ K^2 x$, outside
$L$ since $K^2x$ is itself a chosen end. Thus its length is
two and $Ax=JK^2x$, giving $Wx=K^3x$. If all three sites were
chosen ends this would give $K^9x=x$, impossible.

## Recovery

Join two cycles of $L$ whenever a row has exactly two occurrences
in $S$, using the end in $L$ of each of the two crossing pairs.
Include isolated vertices and allow loops. For any binary $h$
constant on the components and zero off $L$, put $x_i=h_i+h_{Ji}$.
This map is injective since each cycle of $L$ has a crossing pair.
Now $T_K x$ vanishes off the full rows. It still agrees on $J$
pairs and has even parity around every $Z$ cycle. Its entries
are therefore constant along each directed cycle. Invertibility
bounds the number of components by the number of directed cycles.

Supply one crossing of $p$ per component, using two subsets of
names and their bijection. The common values of $p,J$ are
available from the part itself. One crossing installs an entire
$W$ cycle and every $J$ pair from it, since its nonfixed partners
are outside $U$. Conversely one such pair gives the alignment
at its end in $L$ from the known alignment at the other end.
Propagation along the two-occurrence rows now uses the rule
that two known arrows force the third. Scanning all available
steps recovers every component with no extra order information.
The bitmaps cost $2^{O(n)}$ choices. The bijection on the
supplied names gives the stated factorial.
