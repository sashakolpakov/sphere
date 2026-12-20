# Three coefficients and a full order in the free mother

In the [run-end reduction](recovering-the-order-from-run-ends-in-the-free-mother.md)
let $T$ meet each run and each path exactly once. Call this
the transversal case. Here are the exact allowed coefficients,
a presentation with positive words and a converse on two slots
per run. A separate compression below allows arbitrary $T$.

## The test on $b$ names

Take permutations $J,Z,Y$ on $b$ names, with
$\langle J,Z,Y\rangle$ transitive and
$$
              c(J)+c(Z)+c(Y)+c((J Z)^{-1}Y)=2b+2.              \tag{1}
$$
Fix an integer $\ell\ge1$. The only unknown is a **full**
permutation $U$. Products act rightmost first. Require
$$
                 Y U^\ell Z=U^\ell J^{-1}U .                  \tag{2}
$$
For $P_\ell(i)=p_i p_{Ui}\cdots p_{U^{\ell-1}i}$, test
triviality of the ordinary group
$$
             \big\langle p_i\ \big|\
                 p_i P_\ell(J^{-1}U i)=P_\ell(Z i)
                              \quad(1\le i\le b)\big\rangle .   \tag{3}
$$
The coefficient orbits are forced by this last test. Indeed
let $g_i$ be a free letter per joint orbit, using one on one
base orbit. Then $p_i=g_i^{-1}g_{Ui}$ solves (3) since both
sides telescope and (2) identifies the endpoints up to $Y$.
Following $U$ recovers the orbit letters.

For any prescribed $J,Z,Y$, the number of passing named $U$
is at most
$$
              A^{b+\ell}\sum_{j=1}^{68b+4\ell-2} S_{4j}        \tag{4}
$$
for an absolute $A$. Thus the full order may take advantage of
long products even with $\ell$ proportional to $b$. Conversely
an unbounded logarithmic rate in the transversal case requires
an unbounded rate for some fixed coefficient choices in this
test. The hypotheses and converse here apply to the transversal
case only.

## Compressing the two marked sets

Recall the data on $m$ sites. The full order is $P=E F$.
The $b$ run ends are $S$ and the $b$ start gaps are $T$.
The permutations $B,R$ act transitively with
$c(R)+c(B)+c(R^{-1}B)=m+2$, and $E=B B_0^{-1}$ where
$B_0=B\downarrow S$ is first return. The $E$ cycle ending
at $i\in S$ starts at $X_i=E i$. Use $D=E R^{-1}$. The paths
cut out of $D$ go from $X_i$ through $R\delta i$, where
$\delta=(R^{-1}E)\downarrow S$. The path ending at $R j$
has label $j$. There is no separate closed cycle on a pass.
Equivalently $D\downarrow X$ acts as $\delta$ on the $X_i$.

These facts give a useful reduction even without transversality.
Retain just $X\cup T$, using first returns $E',D'$ there.
Shared sites are retained once. Take $S'_i=E'^{-1}X_i$ as
new run ends. Write $g_X$ for a permutation acting on $X$
by $g$ on indices and fixing the other sites. Put
$$
       R'=D'^{-1}E',\qquad B'=(B_0)_X E',\qquad P'=F_X E'.      \tag{5}
$$
This uses at most $2b$ sites. None of the following calculations
requires $R$ to be an involution.

Here is why the cycle count and transitivity persist. Write $r$
for the number of joint orbits of $E,D$. The
[orbit tree and marked-link test](recovering-the-order-from-run-ends-in-the-free-mother.md#a-tree-and-a-quotient-before-solving-for-the-order)
give
$$
 c(E)+c(D)+c(D^{-1}E)=m+2r .
$$
In each old joint orbit, $E',D'$ still act transitively. Indeed
each $E$ cycle and each $D$ cycle meets $X$. In their bipartite
incidence graph each $E$ cycle attaches at $X_i$ to the $D$
cycle indexed by the $\delta$ cycle of $i$. The marks in $T$
connect these $\delta$ cycles by precisely the marked links.

For clarity, deleting sites from a pair with the displayed
plane equality preserves that equality if the orbits stay
connected and both cycle systems keep all their cycles.
Delete just the unmarked sites, one by one. Neither permutation
fixes a deleted site, since each of its cycles also contains a
retained site. The cycle count of the relative permutation
changes by at most one. Indeed reinserting a new site $x$ in
both permutations extends them by a fixed site, then multiplies
each on the left by a transposition with $x$. In the relative
product the first such transposition joins the new fixed site
and the other changes the cycle count by one. Deletion must
therefore decrease the count by exactly one by the permutation
cycle inequality on the still-connected orbits.

Consequently $c(R')=c(R)-(m-|X\cup T|)$. The counts of
$B'$ and $R'^{-1} B'$ remain $c(B_0)$ and $c(\delta B_0)$
respectively. For the second count use conjugacy to
$D'(B_0)_X$ and first return to $X$. The orbit partition
of $\langle R',B'\rangle$ is
that of $\langle E',D',(B_0)_X\rangle$, since each $B'$ cycle
contains all the runs of its $B_0$ cycle. The old joint orbits
of $E,D$ are joined by $B_0$ as before.

Finally $P'R'^{-1}=F_X D'$. This is first return of
$P R^{-1}=F_X D$ to the retained set, since every $X_i$ was
retained. The order of $T$, owners of its marks and their
path labels are unchanged. The integer lift of a start is
obtained by retaining the old start at the same turn in the
lifted order. The start is never later than the first site
$X_i$ of its run. Which run ends are in the half-open interval
from this start to the chosen end $i$ depends only on the run
containing the start and the number of turns. Even if the
first retained site is the new last site of its run, it is
included on the left and excluded on the right, just as in
the old list of run ends. Thus the
[products on the paths](recovering-the-order-from-run-ends-in-the-free-mother.md#group-on-the-run-ends)
are unchanged.

## Two slots in the transversal case

Denote the unique mark of $T$ in run $i$ by $T_i$. Let $h i$
be its path label. The second transversal condition makes $h$
a permutation. The cyclic order on the $T_i$ in $P$ is the
order $F$ of their runs. Thus the start assigned to run $j$
is $T_{F^{-\ell}j}$ for a **common lifted offset** $\ell\ge0$.
Indeed the assignment traverses $T$ once in increasing order
with one mark per run. Its lift to successive run indices jumps
by one each time. Since the start is no later than the first
site in its run, its run index is no greater than the current
index. Exactly $\ell$ run ends occur before the end of this
run, counting from the assigned mark. In particular $\ell$
is bounded by the old minimum interval length, by checking
the first site of each run.

For $\ell\ge1$ one may separate any coincidence $X_i=T_i$
into consecutive $X_i,T_i$ in that order in both $E'$ and
$D'$. This keeps the path and run information just proved.
It preserves the plane equality since inserting the same
successor after one site in both orders adds one fixed point
to their relative product. It also preserves the lifted
offset, since the assigned mark lies in an earlier run.

We now have $2b$ slots and may use the following formulas
directly. Drop primes and identify $S_i=T_i$ as the last site
of the two-site run $(X_i,S_i)$. In $D$ the path from $X_i$
visits the unique mark $S_{h^{-1}\delta i}$ and then the next
path begins at $X_{\delta i}$. Thus
$$
 \begin{aligned}
     E&=\prod_i(X_i\,S_i),\qquad
     R X_i=X_{J i},\qquad R S_i=S_{h^{-1}i},\\
     J&=\delta^{-1} h,\qquad Z=\delta^{-1}h^{-1}\delta,\qquad
                       Y=J B_0 J^{-1}.
 \end{aligned}                                                 \tag{6}
$$
In fact $R=D^{-1}E$, and $D S_i=X_{h i}$.
The product $R^{-1}B$ has first return $\delta B_0$ on $S$.
Hence
$$
 \begin{aligned}
       c(R)&=c(J)+c(Z), \qquad c(B)=c(Y),\\
       c(R^{-1} B)&=c(\delta B_0)=c((JZ)^{-1}Y),
 \end{aligned}
$$
using $\delta=(ZJ)^{-1}$. This gives (1).

## Eliminating the paths

The next path label after $i$ in $P R^{-1}$ is $\delta F i$.
Therefore the start-order equation and the group equations of
the run-end test become
$$
 \begin{aligned}
       h F^{-\ell} B_0 F^\ell h^{-1}&=\delta F,\\
       u_{h j}&=\prod_{a=0}^{\ell-1}
                     u_{F^a j}\,u_{\delta F^{a+1}j}^{-1}.
 \end{aligned}                                                 \tag{7}
$$
The second equation starts at run $j$ and ends just before the
end of run $F^\ell j$. These formulas also follow from the
uncompressed paths without assuming two slots.

Set $U=J F J^{-1}$. Multiply the first equation in (7) into
$B_0 F^\ell J^{-1}=F^\ell J^{-1}F\delta$. Since
$F\delta=J^{-1}U Z^{-1}$ this gives (2).
Put $v_i=u_{\delta i}$ and use $j=J^{-1} i$ in the second equation.
It becomes
$$
            v_i=\prod_{a=0}^{\ell-1}
                       v_{Z U^a i}\,v_{J^{-1}U^{a+1}i}^{-1}.
$$
Now set $p_i=v_{Z i}v_{J^{-1}U i}^{-1}$. The last display
says exactly $v_i=P_\ell(i)$. Substituting back in the definition
of $p_i$ gives (3), with both substitutions reversible in every
group.

Conversely start with (1) through (3). Set $\delta=(ZJ)^{-1}$,
$h=\delta J$, $B_0=J^{-1}Y J$ and $F=J^{-1}U J$. Construct
the slots in (6), with $P=E F$ and $B=E B_0$ extending the
subset permutations on the last sites. The action of $R,B$
is transitive. Indeed $B$ sends $X_i$ to $S_i$ and from $S_i$
to $X_{B_0 i}$. On the identified indices the actions are
$J,h^{-1},B_0$, generating the same group as $J,Z,Y$.
The calculations of the counts give the plane equality.
At both sites of run $j$ start at the last site of run
$F^{-\ell}j$ using the indicated lift. The lengths are
$2\ell-1$ and $2\ell$. The first equation in (7) gives the
required marker order and each path contains its one mark.
The other equation gives exactly the group in (3).

The [permutation transfer](forests-of-intervals-in-the-monotone-matching-mother.md)
at size $2b$ and minimum $2\ell-1$ gives (4). In numbering
the slots along $P$, any coincident named outputs of the
construction differ by an automorphism of the prescribed
$R,B$, costing at most $2b$ by transitivity. This factor is
absorbed into $A$. Conversely the
[exponential number of coefficient templates](recovering-the-order-from-run-ends-in-the-free-mother.md#what-the-reduction-counts)
in the original problem and $\ell$ bounded by its minimum
show that any unbounded rate on the transversal inputs transfers
to the fixed coefficients in (4). The offset $\ell=0$ adds
no freedom. In this case the common start in each run is its
first site, so $h=\delta$ and (7) prescribes $F=B_0\delta^{-1}$.

## Short specializations

At $\ell=1$ put $X=J^{-1}U$. Conjugating (2) by the indicated
$J$ gives $X^2=B_0 X Z$ and (3) becomes
$p_i p_{X i}=p_{Z i}$. Thus this is the cubic mother with a
full-order restriction $J X$.

If $h=1$ and $\ell=2$, the initial letter on both sides of
(7) cancels. With $v_i=u_{\delta i}$ the remaining equations
are $v_i v_{F i}=v_{\delta^{-1}i}$ and $F^2=B_0 F\delta^{-1}$.
If $\delta=1$ at any offset, the products in (7) telescope.
Taking $X=F^\ell h^{-1}$ gives $u_i u_{X i}=u_{h^{-1}i}$
and $X^2=B_0^\ell X h^{-1}$.
These cases explain why merely taking longer intervals with
one of the two permutations trivial may recover an earlier
cubic test.

[Checks of both directions and the two marked subsets](verify_three_coefficients_free_mother.py)
