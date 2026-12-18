# Four-site involution blocks and two binary operations in the flag mother

The growth problem in $\Gamma=A_4*_{C_3}S_3$ is equivalent to the
following count of directed cubic graphs with ordered ports. All
the joint orbits of the two first returns can have **size four**,
both returns involutions and every switch between rows present.
The [commuting bound](counting-nearly-commuting-first-returns-in-the-flag-mother.md)
makes it important that these four-site orbits are paths.

Take $n$ vertices of type $A$ and $n$ of type $B$. Each vertex has
a single port and two ordered ports numbered $0,1$. At $A$ the
single port is incoming, at $B$ it is outgoing. Take any bijection
$F$ from the $3n$ outgoing to the $3n$ incoming ports, with connected
underlying graph. There is one letter per wire. Write $s$ for the
single port's letter at a vertex and $a,b$ for the two ordered
letters. The equations are
$$
                A:\ s=ab,\qquad B:\ a=b=s.                     \tag{1}
$$
Require the group with these relations to be trivial.

For $i,j\in\{0,1\}$ continue through every $A$ from its input to
output $i$ and through every $B$ from input $j$ to its output. The
unused outputs at $A$ start paths and the unused inputs at $B$ end
them. Let $P_{ij}$ be their bijection from $A$ to $B$, and $C_{ij}$
the number of closed circuits left over. Require
$$
       \sum_{i,j} C_{ij}
       +c(P_{11}^{-1}P_{10}P_{00}^{-1}P_{01})=n+2.             \tag{2}
$$

Denote the number of answers modulo independent renaming on the
two vertex sets by $f_n$. With $r_n$ the number in the
[Nielsen test](a-single-permutation-and-a-nielsen-automorphism-in-the-flag-mother.md),
we have
$$
                  r_n\le f_n\le 2 r_{8n}\le96 S_{240n}.                 \tag{3}
$$
Thus unbounded $\log(f_n)/n$ is equivalent to unbounded sphere
rate. No other permutation needs to be chosen. The four path
bijections are derived from the same directed graph.

## Involutions and the free group

Give each $A$ the four sites $0,1,2,3$ and each $B$ the four sites
$4,5,6,7$. On the corresponding sites set
$$
   t=(0\,1)(2\,3)(5\,6),\qquad
   v=(0\,3)(5\,4)(7\,6),\qquad
   Y=tvt=(1\,2)(6\,4)(5\,7).
$$
The $t$ pairs name outgoing ports, the $v$ pairs incoming ports,
in the displayed orders. At $A$ the outgoing pairs are ports
$0,1$ respectively. At $B$ the incoming pairs are ports $0,1$
respectively. Map the ordered site pair of each outgoing port
to that of the incoming port given by $F$, respecting order.
This partial permutation $Z_0$ leaves only a bijection $\eta$
from the sites $4,7$ to the sites $1,2$ to be supplied. Every
completion $Z$ has $ZtZ^{-1}=v$.

Take the alternating Nielsen permutation
$$
               \rho'(u_h)=w_{Zh},\qquad
               \rho'(w_h)=u_{tZ^{-1}h}.
$$
Its two first returns are precisely $t,v$. The joint orbits of
$t,v$ are the alternating paths $1,0,3,2$ and $4,5,6,7$.
The wires connect these paths, so the connectedness requirement
holds. In particular these orbits are for the two returns, without
any assertion that the full flag group preserves the partition.

Eliminating $u_h=w_{Zt h}$ gives $w_{Zh}=w_{Zt h}w_h$.
Consequently the $w$ letters on a $t$ pair are inverses and a
$t$ fixed site gives one. Pass to the opposite group, reversing
each word. For first entry $h$ of a $t$ pair one then has
$$
                         w_h=w_{Zh}w_{Zt h}^{-1}.
$$
The other equation is its inverse. At $A$ the incoming pair
$(0,3)$ evaluates to the ordered product of the two outgoing
letters. At $B$ both $(5,4)$ and $(7,6)$ evaluate to its outgoing
letter. This gives exactly (1), independently of $\eta$.

The mixed cycles of $\rho'$ number $5n$. Writing
$A'(u_h)=w_h,\ A'(w_h)=u_{vt h}$, the $w$ restriction of
$A'\rho'^{-1}$ is $Z^{-1}$ and the $u$ restriction is $vtZt$,
conjugate to $YZ$. Thus the desired count is
$$
                      c(Z)+c(YZ)=3n+2.                          \tag{4}
$$

## Eliminating the endpoint bijection

Both $Z_0$ and $YZ_0$ have paths from $1,2$ to $4,7$ and possibly
some internal cycles. Let $P,Q$ be their respective endpoint maps,
including site type. The internal cycles of the first permutation
number $C_{00}+C_{11}$ and those of the second $C_{01}+C_{10}$.
Indeed a first entry of a wire pair arriving at $(0,3)$ continues
to port $0$, a second entry to port $1$. Under $Z_0$ the first
entry continues at $B$ only for port $0$, the second only for
port $1$. Under $YZ_0$ the required $B$ port is switched. The
entry type stays unchanged whenever the path continues.

Let $J$ interchange $1,2$ at each $A$. The endpoint table is
$$
\begin{array}{c|cc}
       &P&QJ\\ \hline
   1 &4\text{ via } P_{11} &7\text{ via } P_{01}\\
   2 &7\text{ via } P_{00} &4\text{ via } P_{10}.
\end{array}
$$
The two closing permutations on $4,7$ are $P\eta,QJ\eta$.
Their cycle sum is at most $2n+c(P^{-1}QJ)$ by transposition
distance, attained by $\eta=P^{-1}$. The last cycle count is
the one in (2), by first return to site type $1$. This proves
that (2) is exactly (4) at this canonical closure.

In the presence of the group test, no closure can exceed (4).
Indeed the [orbit calculation for the matching equation](a-twisted-square-in-the-three-block-mother-action.md#lifting-the-equation)
applied to $D=tZ$ shows that $t$ preserves the $\langle Y,Z\rangle$
orbits. Here $D^2=YDZ$ and the signed pair equations are exactly
the ones derived above.
 Since $v=ZtZ^{-1}$, connectivity then
gives transitivity under $Y,Z$. The cycle inequality for the two
permutations gives $c(Y)+c(Z)+c(YZ)\le8n+2$, with $c(Y)=5n$.

From $\rho'$ read $Z$ and both returns. A path's type is determined
by which involution fixes its endpoints. Once a path is oriented,
all its ordered pairs are known. Reversing it reverses every
pair order in that path. Since the wires preserve pair orders
and the graph is connected, there are at most two simultaneous
orientations. This proves the upper side of (3).

## Substitution for an unrestricted input

Start with any passing Nielsen permutation $\rho$ on two rows of
$n$ names. Use the [five-role permutation](a-single-permutation-and-a-nielsen-automorphism-in-the-flag-mother.md#reading-the-group-and-the-numerical-equality)
$Z_5$ on roles $0,1,2,3,4$ with $Y_5=(1\,2)(3\,4)$. It sends
the pair named $\rho(e)$ to the pair named $e$, preserving order.
Source pairs are $(0,1),(2,3)$ and target pairs $(0,3),(2,4)$.
The remaining arrow at $4$ goes to $1$ with the prescribed
transport. One has $c(Z_5)+c(Y_5Z_5)=2n+2$.

Use one $A$ and one $B$ per old index. Transport each arrow of
$Z_5$ by the following source and target injections in role order:
$$
           S=(0,1,5,6,4),\qquad R=(0,1,5,3,4).
$$
Add the internal arrows
$$
                       2\to7,\quad 3\to6,\quad 7\to2 .
$$
These give a completion $Z$ of a port bijection $F$ as above.
The internal wire goes from port 1 of $A$ to port 1 of $B$,
so (1) identifies the second $A$ factor with the outgoing $B$
letter. The external wires then give exactly
$\rho(u_i)=u_i w_i,\ \rho(w_i)=w_i$. Their underlying graph is
connected since the internal wires identify the two vertices of
each index and the external wires implement $\rho$. Conversely,
port 1 out of each $A$ now identifies its associated $B$, and the
remaining wires give $\rho$ up to a simultaneous renaming.

For $Z$ take first return on the five $S$ positions. After an
external arrow the only delayed arrival is $3\to6$, so the
induced permutation is $Z_5$. The unused circuit $(2\,7)$ adds
one cycle per index. For $YZ$, start at the five $R$ arrivals,
apply $Y$, then as many internal $YZ$ steps as needed to reach
$S$. The resulting list is
$$
                      (0,5,1,4,6)=S\circ Y_5.
$$
All three internal sites are used on these paths. Hence $YZ$
returns as $Y_5 Z_5$ without extra cycles. This proves (4).
The maximizing closure gives the same count, so (2) holds and
the injection in (3) follows.

[Checks on ports, groups, first returns and closures](verify_four_site_switches.py)
