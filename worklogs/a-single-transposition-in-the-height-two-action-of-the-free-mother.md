# One transposition in the height-two action of the free mother

The [cyclic quotient](a-cyclic-quotient-for-the-commutator-returns-in-the-free-mother.md)
can drop from order growing with the index to exactly four after
exchanging two images in one permutation. The construction works
for infinitely many indices. Its count alone gives no growth gain.

## Changing the first returns

Use right actions in the [height-two action](palindromic-returns-at-arbitrary-depth-in-the-free-mother.md#permutations-on-the-arms).
On arm $j$ write the four roles as $r_j,s_j,t_j,l_j$. The
permutation $a$ uses the full cycle $S$ on roots $r$, exchanges
$s,t$ and fixes $l$. The matching $c$ exchanges $r,s$ and $t,l$.
Write $u=ac$. Take $S=RH$ with $R,H$ commuting. Let $P$ act
by $R$ on roots and by the same $p$ in each remaining role.
At a fixed point $k$ of $p$ exchange the images of $s_k,t_k$
under $P$. In the $u$ order, $s_k,t_k$ are two steps apart,
and their $\delta$ values in the cyclic quotient calculation
are $-2,2$. The new modulus $g$ is therefore four since $P$
still commutes with $a$ and $J$ is the identity.

The $J$ returns give one root label $z$, a shared label $y_j$
at the two internal roles and a label $v_j$ at each leaf.
This makes $P$ commute with $a$ even on labelled arrows.
The other commutator reduces to $P c P^{-1} c$.
At $t_j,l_j$ for $j\ne k$ its cycles give $y_j=v_j$. On
$r,s$ the former permutations $R p^{-1}, p R^{-1}$ gave
reciprocal lists. At $s_k$ insert $t_k$ after it, replacing
$y_k z^{-1}$ by $y_k v_k^{-1}y_k z^{-1}$. At $r_k$ insert
$l_k$ just before it, giving the reciprocal change.

For $b=P u^{-1}$ the former steps were
$$
 t_j\to l_{jp},\quad l_j\to s_{jp},\quad
 s_j\to r_{jp S^{-1}},\quad r_j\to t_{jR}.
$$
The exchange cuts off $s_k,l_k$ and gives $v_k=y_k^{-1}$.
Consequently the exact remaining equations say that every
cycle in each list has product one.
$$
\begin{array}{c|c|c}
 \text{permutation}&\text{label at }j\ne k&\text{label at }k\\ \hline
 pR^{-1} & y_j z^{-1} & y_k^3 z^{-1}\\
 p^3 H^{-1} & y_j y_{jp} y_{jp^2} z & y_k z
\end{array}
$$

## An infinite family

Take $n=16r+13$ for $r\ge1$, with $\gcd(n,7)=1$. Use $d=3n$
arms with names $(j,t)$ for $j=0,1,2$ and $t\bmod n$. Write $T$
for the successor on $t$. Set $H=T$ on every layer and let $R$
advance the layer with wrap by $T^{-7}$. Thus $R^3=T^{-7}$ and
$S^3=T^{-4}$, so both $R,S$ are full. Start with $p$ advancing
the layer by $1,B,B^{-1}T$ in order, where $B$ sends $t$ to
$-t$. Put $i=-8r\bmod n$ and exchange the $p$ images of
$(1,i),(2,-i)$ so that $k=(2,-i)$ becomes fixed. This defines
$p$ before the exchange of the two internal roles at $k$.

Without the latter exchange $g=4d$. At $s_k$ the displacement
label is one since $k$ is fixed. Thus the original return
group surjects onto $C_{4d}$.

On layer zero $pR^{-1}$ is the identity, so all $y$ there are
$z$. Write $b_t,c_t$ for $y$ on layers one and two, respectively,
and $g_t=b_t z^{-1}$. The remaining cycles are those of $B$
and $C=B^{-1}T^8$, merging the two cycles through $i$ and $-i$
because of the change to $p$. The $p^3H^{-1}$ cycles on layers
zero and one were singletons giving equivalent equations
$$
                        b_t c_{-t}=z^{-2}.
$$
These remain for $t\ne i$. For $t=i$ both former singletons
move to another cycle. On layer two use coordinate $t$ for
$(2,-t)$. The old permutation $B^{-1}T B T^{-1}$ on the original
names sends $t$ to $t+2$ in this coordinate. Now $i$ goes to
$i+1$, and $i-1$ goes via $(0,i),(1,i)$ to $i+2$, by the
three $p$ steps followed by $H^{-1}$. The cycle at $k$ thus
reads $i,i+1,i+3,\ldots,i+n-2$. The other has both inserted sites.

## Elimination in the group

Put $K=z^4$. Away from the merged cycles the $B,C$ equations
on two-cycles are
$$
          g_{-t}=g_t^{-1},\qquad
          g_{-t-8}=K^{-1} g_t^{-1} K^{-1}.
$$
Indeed the effective $C$ label at $-t$ is $z^{-1} g_t^{-1} z^{-3}$.
Singletons give $g_0=1$ and $g_{-4}=K^{-1}$. Write $t=-8s$ for
$-m\le s\le m$, $m=(n-1)/2=8r+6$. The involutions on $s$ take it
to $-s$ and $1-s$. Their graph is the path
$0,1,-1,2,-2,\ldots,m,-m$. Removing $r$ leaves two paths
with the given endpoints. Propagation gives $g_t=K^{\eta(t)}$
for $t\ne i$ with
$$
 \eta(-8s)=
 \begin{cases}
 -2s&-r<s<r,\\
 -2s+n&s>r,\\
 -2s-n&s\le-r .
 \end{cases}
$$

In the cycle at $k$ only $c_{-i}$ is still unknown, appearing
once. Indeed the ordinary entries read $c_{-t} z b_{t+1} z$,
the entry at $k$ reads $c_{-i} z$, and $i-1$ is in the other
cycle. Thus $c_{-i}$ is a power of $z$. In the merged $B,C$
row $b_i$ occurs once, so it too is a power of $z$.
All eliminations hold in arbitrary groups.

Assign exponent one to $z$. Write $a_*,x$ for the exponents of
$g_i,c_{-i}z^{-1}$. The row at $k$ fixes
$$
 x=-2-4L,\qquad
 L=\sum_{j=0}^{m-1}\big(\eta(i+2j+2)-\eta(i+2j+1)\big).
$$
The merged row gives $a_*+3x+2=4(n-1)$ by summing over
both layers. Each ordinary pair gives $-4$ and the new label
of $k$ gives $3x+2$. The sum of the two remaining layer-two
cycle exponents is $3a_*+x+10$. To see this, sum the exponents
in the entire second list in the table. The sum uses every
$y_j$ three times except the single $y_k$, and $3n$ copies of
$z$. The eliminated layer-zero and layer-one singletons contribute
zero. The sum of ordinary $b_t,c_{-t}$ exponents is $-2(n-1)$,
giving the stated total. The row at $k$ now has exponent zero,
so the last exponent is $12n+8+32L$.

In $L$ each $\eta(-8s)$ with $s\ne r$ occurs with sign
$(-1)^{\lceil 8(s-r)/n\rceil}$ by parity of the positive
residue of $-8(s-r)$. For $s-r>0$ the successive intervals
$(a,b]$ have endpoints $0,2r+1,4r+3,6r+4,7r+6$ with signs
starting negative and alternating. Each sum before its sign is
$(b-a)(-2r+n-b-a-1)$, giving $-15r^2-12r+4$ in total.
For $r-s>0$ take endpoints
$0,2r+1,4r+3,6r+4,8r+6,9r+6$ starting positive.
Use $(b-a)(-2r-n+b+a+1)$, then add $(2r-1)n$ for the
initial entries with $s>-r$. This gives $15r^2+6r-9$.
Hence $L=-6r-5$ and the last exponent is exactly four.

The quotient is therefore $C_4$. The original action in $F(t,v)$
has degree $6\cdot4d=24d$. Passing to the kernel gives degree
$96d$. [Word checks](verify_arm_reversal.py) read both original
commutators and the $b$ cycles and eliminate the generators by
single occurrences.
