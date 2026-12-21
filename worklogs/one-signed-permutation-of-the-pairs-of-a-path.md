# One signed permutation of the pairs of a path

Apply the [path reduction](two-involutions-in-the-four-permutation-test.md) in the flag mother. Multiplication is rightmost first. On m odd indices fix near-perfect matchings f,L with fL full. Vary **one permutation p commuting with L**. Thus p fixes the unpaired site and permutes the other L-pairs with signs.

Set
\[
 S=p^{-1} f,\quad D=p^{-3}L,\quad
 g=D^{-1}fD,\quad T=D^{-1}SD=p^{-1}g,\quad R=S^{-1}T=fg.
\]
Require (S,T) plane in the difference convention. With d=c(S) this gives
\(c(R)=m+2-2d\). Require also that there exists Q with
\[
 Q^{-1} f Q=Rf,\qquad |Q|=d-1,\qquad Q^{-1} S\text{ full}.           \tag{1}
\]
This is the shortest possible length since
\(R=Q^{-1}fQf\) has length \(2d-2\). Every Q of this length obeying the conjugacy stays within each R cycle by the displayed shortest factorization. Before requiring fullness, such Q always exist. On the alternating path of f,g choose the unique reflection Q with \(Q^{-1}fQ=Rf\) on that odd cycle of R, using the identity on a singleton. On every other alternating component use \(R^{-1}\) on one of the two opposite R cycles and the identity on the other. This works since \(Q^{-1}fQ=Rf\) is equivalent to \(fQf=QR\), and each component contributes half the length of R there.

In arbitrary groups take labels \(x_i\) inverted by f and g, with identity at fixed sites of either involution. Take labels \(z_i=z_{S i}\), and form
\[
              t_i=x_i^{-1}x_{pi}^{-1} z_{p^{-2} L i}^{-1}
                                    x_{p^{-1} L i}^{-1}.           \tag{2}
\]
Require inversion of t by L and identity at its fixed site to force all labels trivial. The number of admissible p satisfies
\[
                      \#\{p\}\le 576\,S_{24m}.                        \tag{3}
\]
Q is an existence witness and is not counted. Taking p the identity gives examples at every size, with S=f, g=LfL, R full and Q=fLf. Here x is trivial and z is forced trivial along the f,L path.

## Three roles

Use \(k=3m\) names \(a_i,b_i,c_i\). Let \(σ=D^{-1} S\) and \(ν=p^{-1} L\). Define
\[
\begin{array}{c|ccc}
 &a_i&b_i&c_i\\\hline
 ρ&a_{S i}&c_i&b_i\\
 M&c_{σ i}&a_{ν i}&b_{ν i}\\
 F&a_{f i}&c_{fS^{-1} i}&b_{S f i}\\
 C&b_{S i}&a_{Q S^{-1}i}&c_i
\end{array}
\]
Set
\[
 J=ρ^{-1} Mρ M^{-1},\qquad
 A=J F,\qquad B=F M,\qquad H=C^{-1}ρ .
\]
Then F is an involution with one fixed site. The permutation \(MρM^{-1}\) acts as T on the c names and pairs \(a_i,b_i\). Thus J has steps
\[
             a_i\longmapsto c_i\longmapsto b_{T i}
                   \longmapsto a_{R i}.
\]
In particular \(F C F=C J\), checked on the b and a names directly and on c by \(fQf=QR\). It follows that \(A=C^{-1}F C\). The three images of B are respectively
\[
                        b_{p L f i},\qquad a_{f ν i},\qquad c_{L i}.
\]
Indeed \(S f σ=p^{-1}D^{-1}S=p L f\). Thus B is also a near-perfect matching. From \(MρM^{-1}=ρJ\) obtain \(BρB=FρA\). Consequently \(U=H^{-1} A H=ρ^{-1}Fρ\) and \(V=ρ^{-1}Bρ\) satisfy \(UV=AB\).
The permutation \(N=U B\) acts by
\[
 a_i\mapsto c_{L f i},\qquad c_i\mapsto b_{p L i},\qquad
 b_i\mapsto a_{S^{-1}f p^{-2} L i}.
\]
Therefore \(N^3 a_i=a_{S^{-1} f L S i}\), proving N full. This is the path condition of the reduction. Also H cycles the three roles and
\(H^3 a_i=a_{Q^{-1} S i}\), so H is full. The counts
\[
 c(ρ)=m+d,\qquad c(C)=m+c(Q)=2m-d+1
\]
prove that (H,ρ) is plane.

## Exact elimination

Write b and a in (P) of the path reduction as w and v to distinguish them from the role names. Since H is full the factorization (F) there says that
\[
              w=w C,\qquad v_j=w_j^{-1} Z_j,\qquad Z=Zρ.
\]
Inversion of w by A is now equivalent to inversion by F, with the corresponding fixed site set to the identity. Thus w is inverted by both A,F and hence constant on J cycles. It follows that \(w_{a_i}=w_{b_{S i}}=w_{c_i}=x_i\) where x is R-constant, inverted by f with fixed site pinned. This is exactly the x rule above, since \(g=fR\) and the f and g fixed points belong to the same R cycle. Conversely this w is C-constant since Q stays on R cycles and is inverted by F with the pin.

Set \(Z_{a_i}=z_i\) and \(Z_{b_i}=Z_{c_i}=y_i\). The B pair through \(b_i\) requires
\[
 w_{b_i}^{-1} y_i=z_{fν i}^{-1}x_{fν i}.
\]
Use \(w_{b_i}=x_{S^{-1}i}=x_{p i}^{-1}\) and
\(z_{fν i}=z_{p^{-1}ν i}\). Thus this determines y, leaving
\(v_{c_i}=t_i\) exactly as in (2). The remaining B constraints are precisely those stated there.

Finally the four-permutation transfer gives at most 192 readings up to simultaneous relabelling at size 8k. The three roles are the cycles of \(N^3\). Specifying the a role determines the others. From it recover S via ρ, the b names via \(C a_i=b_{S i}\) and c via \(ρ b_i=c_i\). Read f from F and L from B. The f,L path has unique naming starting at its f-fixed site, and \(p=f S^{-1}\). This proves (3).

## A necessary divisibility and matching test

Let \(\bar p\) act on the \((m-1)/2\) pairs of L, ignoring its fixed point. A pass requires
\[
              c(\bar p)+\#\{U\in \bar p:3\mid |U|\}\le d-1 .
\]
Here U ranges over the cycles. In the integral abelianization use the equation \(t_i+t_{Li}=0\) once per pair. Put \(X_i=x_i+x_{Li}, Z'_i=z_i+z_{Li}\). The pair equations take the form
\[
      (I+\bar p+\bar p^{-1})X + (\bar p^{-2}) Z'=0
\]
in pullback notation. The fixed site of L gives one more scalar equation. There are exactly \((c(R)-1)/2+d=(m+1)/2\) independent initial unknowns. This follows from the alternating components of f,g and the independent S-cycle values. In characteristic three the equation of the fixed site j of L is \(3x_j+z_j=0\), since p also fixes j. Eliminate that one z coordinate. On each cycle of \(\bar p\), the first operator is a unit times \((I-\bar p)^2\) in characteristic three. Thus it has cokernel dimension one, plus one more if the length is divisible by three. For instance its kernel consists exactly of the cyclic sequences with constant successive differences. Full rank requires the remaining d−1 z coordinates to cover all these cokernels, which proves the bound. Moreover each cycle of \(\bar p\) must be matched to a different S cycle touching its L pairs, with two such matches required on a length divisible by three, and none using the cycle containing j. Indeed choose a nonsingular minor of the surjective map onto the direct sum of cokernels. Its determinant expansion gives the required matches.

## Counting by the support of the cube

For $u=|\operatorname{supp}(\bar p^3)|$ the number of passing
signed permutations is at most
$$
                       \exp(O(m))\,m^{O(u)}.                         \tag{4}
$$
In particular $u=O(m/\log(2m))$ gives an exponential bound, allowing
unbounded numbers of three-cycles on the pairs and arbitrary flips
subject to the tests. Only binary rank and $c(R)=m+2-2d$ are needed.

Let $W$ be the $u$ moved pairs. Outside $W$, each orbit of $\bar p$
is a singleton or triple. On each such orbit $p^3$ fixes each
individual index or flips every pair. If $a$ counts triples of the
second kind, then
$$
                    2a\le u-c(\bar p^3|_W).                         \tag{5}
$$
Take a binary value $X$ on every pair, zero except on these $a$
triples, and summing to zero within each of them. These are $2a$
free parameters. Solve $x_i=x_{fi}$ and $x_i+x_{Li}=X_{[i]}$ along
the path, pinning the $f$-fixed site. The $L$-fixed site also has
value zero by the total sum condition.

Off $W$ one has $xD=x$ in function notation. Indeed $D=p^{-3}L$
is the identity on the flipped pairs, and $X$ vanishes on the rest.
On $W$, $x$ is already constant on each pair. Requiring $xD=x$
therefore costs at most $u-c(\bar p^3|_W)$ further conditions.
It gives invariance under $g$ and vanishing at its fixed site.
Set every $z_i$ to zero. The equation of the $L$-fixed site holds,
and the pair equations hold since
$(I+\bar p+\bar p^{-1})X=0$. A nonzero choice violates binary rank,
proving (5).

Remove all $v$ singleton pairs on which $p$ interchanges the ends.
This subset of the fixed path costs at most $2^{(m-1)/2}$ choices.
Shorten the path by suppressing those $L$ edges and their ends.
Join their former $f$ neighbours, transferring a fixed end if
necessary. Write $f',L',p'$ for the resulting matchings and
restricted signed permutation on $m'=m-2v$ indices. Then
$$
                     c(S')=c((p')^{-1}f')=c(S)=d.
$$
On entering a removed pair by $f$, the step of $p^{-1}$ crosses
that pair. Following such steps to the first surviving site
implements exactly the shortened path rule. There is no cycle
wholly within the removed sites, since alternating moves along
a path leave each removed interval, reversing at the $f$-fixed
end if that end is removed.

Let $D_0$ act as identity on the $v$ removed pairs and as $L$
elsewhere. Its distance from $D$ in transposition length is at
most $2u+6a=O(u)$. Deleting the $v$ edges of the $f,L$ path
gives $v$ even paths and one odd path, as is seen by starting at
the $L$-fixed site. On each component $fD_0$ is a full cycle.
Consequently
$$
             c(R)=c((fD_0)^2)+O(u)=2v+1+O(u),
             \qquad 2d=m'+1+O(u).
$$
Here and below replacing a permutation by one at transposition
distance $j$ changes its cycle count by at most $j$.

On the shortened list $(p')^3$ moves at most $2u+6a$ sites.
Put $D'=(p')^{-3}L'$ and $R'=f'(D')^{-1}f'D'$.
Thus $R'$ is at transposition distance $O(u)$ from the prescribed
full cycle $(f'L')^2$, giving $m^{O(u)}$ choices. Now
$S'R'=(D')^{-1}S'D'$ gives
$$
        |(S')^{-1}|+|S'R'|-|R'|=m'-2d+c(R')=O(u).
$$
The [shortest prefix count with excess](two-involutions-in-the-four-permutation-test.md)
bounds the possibilities for $S'$ by $\exp(O(m))m^{O(u)}$.
The equation $p'=f'(S')^{-1}$ and the list of removed pairs finish
the count. This proves (4).

[Checks](verify_flag_three_strips.py) compare the permutations,
the group equations and the cube calculation.

## The square and the two cycle counts

There is a second restriction, independent of the tests over fields.
Write $W=S^{-1}L$ and let $j(W)$ count its odd cycles. The numerical
conditions imply
$$
 \begin{aligned}
 2e&=m+2-c(S)-c(L)-c(W)\ge0,\\
 4e+j(W)-1&\le |p^2|+|p^4|.
 \end{aligned}                                                   \tag{8}
$$
Consequently the count for $|p^2|\le t$ is at most
$\exp(O(m))m^{O(t)}$. Here the square acts on the signed sites,
while (4) uses the cube on unordered pairs.

Indeed $S^{-1}LSL=(fL)^2$ is full since $m$ is odd. This proves
transitivity of $S,L$ and recovers $f$ by raising the product to
the power $(m+1)/2$ and multiplying by $L$. It also recovers
$p=fS^{-1}$. Thus an anonymous rotation pair $S,L$ suffices since
the $f,L$ path fixes the naming. The [count by rotation defect](two-involutions-in-the-four-permutation-test.md)
is $\exp(O(m))m^{O(e)}$.

For the defect use the two expressions
$$
          R=W p^2 W p^{-4},\qquad
          c(R)=m+2-2c(S)=2c(W)-1+4e.
$$
The first follows from $W=fpL$ and $pL=Lp$. But
$c(W^2)=2c(W)-j(W)$, and the first expression makes the distance
from $W^2$ at most $|p^2|+|p^4|$. This proves (8) since a
transposition changes cycle count by one. In particular an involution
$p$ forces $S,L$ plane and exactly one odd cycle of $W$.

A further count records the effect of the signs themselves. Set
$m=2n+1$, $h=n+1-d$, and let $r$ count cycles of $\bar p$ whose
lift is one cycle of twice the length. Write $t$ for the number of
remaining cycles of $\bar p$, counted without lifting. Then
$$
             h=r+2(\beta+g_0),\qquad
             \#\{p\text{ at fixed }h,r\}\le
                      \exp(O(m))m^{O(h-r)}.                       \tag{9}
$$
Here $g_0$ is the total rotation defect of $f,p$, and $\beta$ is
the cycle rank of a connected graph on their joint orbits.

To see this, $L$ acts on the $1+r+2t$ cycles of $p$. It fixes
its singleton at the path end, acts by the half-turn on each of
the $r$ doubled cycles, and exchanges the remaining cycles in $t$
pairs. Use the exchanged pairs as graph edges. They connect all
$o$ joint orbits since $f,L$ alone are transitive. Thus
$\beta=t+1-o$. Substituting in
$2g_0=m+2o-c(f)-c(p)-c(S)$ proves the identity.

Give the $f,p$ components in rooted spanning tree traversal order
by the same rotation count. Mark the $p$ cycles of the various kinds,
including the parent cycle of every nonroot orbit. Process child
cycles in canonical order within an anonymous representative, attaching
the next component from the traversal list. Match the $2\beta$ marked
nontree cycles directly. Rotational offsets for all matched cycles
cost only linear bits by the sum of their lengths. This recovers
$L$ and costs $O(m)+O((g_0+\beta)\log(2m))$ bits as claimed.

## Passing to the square on unordered pairs

In fact there is a bound using **only the action on unordered pairs**.
For $W,e,j$ as in (8),
$$
       \boxed{2e+j(W)-1\ \le\ 4|\bar p^2|+|p^4|
                              \ \le\ 8|\bar p^2|.}               \tag{10}
$$
Thus there are at most $\exp(O(m))m^{O(t)}$ numerical candidates with
$|\bar p^2|\le t$, including arbitrary signs on all fixed pairs of
$\bar p^2$. In particular even when $p$ has many four-cycles, an
involution on the pairs forces a plane pair $S,L$.

Set $Z=p^{-2}$. Choose a product $V$ of a subset of the
transpositions of $L$ with $|ZV|=2|\bar p^2|=:a$. At each pair
choose the flip so $ZV$ preserves an ordering of the two slots on
passing to the next pair. This gives two copies of the action on
pairs. The distance from $Z$ to $V$ is $a$, as is that from
$Z^{-1}$ to $V$, so $|p^4|\le2a$.

First $WZ=f p^{-1}L=fW^{-1}f$ has exactly as many cycles as $W$.
Second, replacing $p^2$ by $V$ and $p^{-4}$ by the identity in
$R=W p^2 W p^{-4}$ costs at most $a+|p^4|$ transpositions and
leaves a conjugate of $W^2V$. It follows that
$$
 \begin{aligned}
  c(WV)-c(W)&\le a,\\
  4e+j(W)-1&\le c(W^2V)-c(W^2)+a+|p^4|.
 \end{aligned}
$$

For any rotation $P$ put $r_P=c(P)-o(P,V)$, the graphic rank
of the selected pairs on its cycles. Write $g_P$ for the rotation
defect of $P,V$. The cycle count gives
$$
                  c(PV)-c(P)=|V|-2r_P-2g_P .
$$
The cycles of $W^2$ refine those of $W$, so $r_{W^2}\ge r_W$ by
projecting edge incidences. Also $g_W\le e$ since the rotation
pair $W,L$ has defect $e$ and $V$ deletes edges. Directly, on
adding an edge between components the defect is unchanged,
and within a component it stays equal or increases by one.
Consequently
$$
 c(W^2V)-c(W^2)
     \le c(WV)-c(W)+2g_W\le a+2e.
$$
Combining the inequalities proves (10). For $\bar p^2=1$ equality
forces $j(W)=1$, $g_W=g_{W^2}=0$ and
$r_W=r_{W^2}=|V|/2$.
