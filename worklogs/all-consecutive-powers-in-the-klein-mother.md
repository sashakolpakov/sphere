# All consecutive powers in the Klein mother

Write $\Gamma=\langle a,z,h\mid a^2=z^2=(az)^2=1\rangle$.
Fix $s\ge2$, $k=\lceil s/2\rceil$, $r=2s-1$. On $m$ names take
two prefixes $P,D$ of a full permutation $F$, with $D$ a
fixed-point-free involution. A prefix $P$ has
$c(P)+c(FP^{-1})=m+1$, counting all cycles. Consider
$$
                D X D=X^{-1},\qquad X^s P=D P D X^{s-1}.         \tag{1}
$$
A pass means that in every group, labelling the arrows of $X$
while keeping $P,D$ bare, the only labels preserving (1) are trivial.
Products of permutations act rightmost first, and labels multiply
in order of traversal.

There is a single imprimitive action template of $\Gamma$ with
$4k$ blocks of $m$ cosets that realizes exactly this test. In particular
if $T$ counts passes for fixed data then
$$
         T\le 48(4km)^2 S_{8km}.
$$
For $m>6$ this sharpens to
$$
         T\le 48\,|C_{\operatorname{Sym}(m)}(F,P)|\, S_{8km}.    \tag{2}
$$
Here $S_N$ denotes the unmarked sphere count. The centralizer in
(2) has size at most $m$, and is trivial if $F,P$ generate
the symmetric group.

## The coset action

Use the [labelled equations of the Klein mother](imprimitive-registrations-in-the-klein-square-mother.md#a-system-of-equations-over-the-symmetric-group).
In square $j=1,\ldots,k$ use blocks $a_j,b_j,c_j,d_j$ in that
order. Let $A$ exchange $a_j,b_j$ and $c_j,d_j$, and $Z$ exchange
$a_j,c_j$ and $b_j,d_j$. Define the $H$ cycles indexed
$0,\ldots,k$ as follows.

* Cycle zero is $(a_1)$.
* For $1\le i<k$, begin with
  $(d_{i-1},c_i,a_{i+1},b_i)$, omitting $d_0$.
  When $s$ is odd and $i=k-1$, replace $a_k$ here by
  $c_k,d_k,b_k$ in that order.
* For even $s$, cycle $k$ is $(d_{k-1},b_k,d_k,c_k)$,
  omitting $d_0$. For odd $s$ it is $(d_{k-1},a_k)$.

Use identity transports except for $F$ at $a_1$, and in square
$k$ put $L$ on both forward $A$ arrows and $D$ on both
forward $Z$ arrows. Forward means from the earlier to the later
block in the displayed order. Put $L=P$ for even $s$ and
$L=P^{-1}$ for odd $s$. Reverse arrows use inverse transports.

Each lifted pair with $H$ is transitive. The first $k-1$ squares
already join consecutive $H$ cycles in either pair when $k>1$.
For $k=1$ both matchings meet the fixed block, and the full
return $F$ connects all its names.

For $k>1$ the block cycles of $HA,HZ$ include respectively
$(d_i,a_{i+1})$ and $(b_i,c_{i+1})$ for $1\le i\le k-2$.
The cycles avoiding $a_1$ beyond these are exactly
$$
\begin{array}{c|cc}
 & HA & HZ\\\hline
 s\ \mathrm{even}
 &(d_{k-1},a_k,d_k),\ (c_k)&(b_{k-1},b_k,c_k),\ (d_k)\\
 s\ \mathrm{odd}
 &(d_{k-1},c_k,b_k),\ (d_k)&(b_{k-1},a_k,d_k),\ (b_k).
\end{array}
$$
Indeed $HA$ runs from $a_1$ along $c_1,\ldots,c_{k-1}$,
then $b_k$ or $a_k$ respectively, then $b_{k-1},\ldots,b_1$.
For $HZ$ it runs along $a_1,\ldots,a_{k-1}$, then $a_k$ or
$c_k$ respectively, then $d_{k-1},\ldots,d_1,c_1$.
For $k=1$ the cycles are $(a_1,d_1,b_1),(c_1)$ and
$(a_1,b_1,c_1),(d_1)$. Hence in all cases the returns up to
conjugacy are $FP^{-1},P$ and $FD,D$ respectively, with
$k-1$ additional identity returns on each side. This gives
$km+1$ cycles for both lifted products and for the lifted $H$.

## Eliminating the registrations

Put the identity on cycle zero. On $H$ cycle $i>0$ put $G_i$,
with $G_1=X$. All labelled registrations have this form after
pinning one label on cycle zero and normalizing its numerical
registration to the identity as chosen. Indeed $F$ forces its
labels equal. On every other cycle the $H$ transports are bare
identities. In square $j<k$ the registration values in order are
$G_{j-1},G_j,G_j,G_{j+1}$, with $G_0=1$. Commutation says
$$
                G_{j+1}=G_j G_{j-1}^{-1}G_j.
$$
Thus $G_i=X^i$ in the full labelled permutation group.

The final square has the powers $(p,q,q,q)$ with $(p,q)=(k-1,k)$
for even $s$ and $(k,k-1)$ for odd $s$. Its equation is
$$
               L X^{-q} D X^p=X^{-q}D X^q L.
$$
Put $C=X^q L X^{-q}$. This says $D C D=C X^{q-p}$.
Since $D^2=1$ and $|p-q|=1$, conjugating again forces
$D X D=X^{-1}$. Substitution gives
$X^{2q} L=D L D X^{p+q}$. In the odd case move the two inverse
coefficients to the opposite sides. The result is (1) in both
cases, with reversible steps.

The [general counting inequality](imprimitive-registrations-in-the-klein-square-mother.md#the-cost-of-forgetting-the-blocks)
applies. For (2), the registered $Z$ at $a_1$ has transport
$X^{-1}$ if $k>1$, and $X^{-1}D$ if $k=1$. Thus the action
in fixed coordinates recovers $X$. Any isomorphism must commute
with the fixed lifted $H,A$. At $m>6$ the cycle over $a_1$ is
the only $H$ cycle of length $m$. On it an isomorphism must commute
with $F$ and every return along a word in $H,A$. One such return
is $P$. Indeed travel from $a_1$ to $c_k$ for even $s$, or
$d_k$ for odd $s$, using only the first $k-1$ squares and $H$,
starting by $A$ and avoiding subsequent visits to $a_1$.
The singleton $HA$ cycle there gives $P$ and reversing the
access word transports it back. For $k=1$ the singleton is
$c_1$, reached by $A$ then $H^2$, with transport $P$ on
the singleton. Transitivity determines an isomorphism from
this restriction, proving (2).

## Odd orders without extra relations

Set
$$
             R=P D,\quad V=D X^s,\quad Y=D V,\quad
             W=R^{-1} V R V .
$$
The change of variable from $X$ to $V$ in (1) gives exactly
$$
          V^2=1,\qquad [Y,W]=1,\qquad Y^r=W^s,\qquad
                        X=Y^2 W^{-1}.
$$
Indeed $V R V=R X^{2s-1}$ and $Y=X^s$. Conversely $V$ inverts
both $Y,W$, so $D=Y V$ inverts $X$, and $X^s=Y$, $X^r=W$
by $2s-r=1$. This works with labels. Numerically $X^r=1$
therefore amounts to $V R=R V$ and $(D V)^r=1$. Here $V$ is
fixed-point-free, since $Y$ has odd order and $D=Y V$ is
conjugate to $V$ by a power of $Y$. The [signed permutation
test](a-signed-permutation-from-the-klein-power-returns.md) now
applies with **every odd $r\ge3$**. In that test $W$ can carry
nonidentity labels even when its numerical action is identity.

[Checks of both parities and the two group substitutions](verify_klein_power_chain.py)
