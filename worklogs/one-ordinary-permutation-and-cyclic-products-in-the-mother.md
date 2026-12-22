# One ordinary permutation and products of consecutive letters

Let $t$ be the successor on $1,\ldots,n$ cyclically, $n\ge3$.
Use all ordinary permutations $p$, with rightmost-first products.
Put $h=pt^{-1}$. Count by $L_n$ the permutations satisfying
$$
 \begin{aligned}
     c(p)+c(pt)+c(h^2t^3)&=n+2,\\
     G_p=\langle a_1,\ldots,a_n\mid
                 a_{p(i)}=a_i a_{i-1}\ (1\le i\le n)\rangle&=1
                 \qquad (a_0=a_n).
 \end{aligned}                                                     \tag{1}
$$
There is no order restriction on $p$. In fact
$$
 L_n\le 48n S_{6n},\qquad S_N\le C^N L_{d_N}
$$
for the primes $d_N=O(N)$ in the
[eighteen-block comparison](eighteen-fixed-blocks-and-one-symmetric-fibre-in-the-modular-mother.md).
At the latter primes one can restrict to involutions $p$ fixing one
point. Even the signed list criterion can be restricted to lists
with *all signs negative*.

For $q=c(h^2t^3)$ the count $L_{n,q}$ satisfies
$$
 \log(1+L_{n,q})\le
     \min(2q/3,n+2-q)\log n+O(n\log\log(3n)).                     \tag{2}
$$
This holds even for binary triviality in (1). In particular the
coefficient of $n\log n$ is at most $2/5$ for the ordinary lists.
These units are permutation degree.

## Mother group and conjugacy

Use the
[square on the index-six stabilizer](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md#one-unknown-permutation)
with
$$
            K=t,\qquad Z=tp,\qquad Y=t^2p^{-1}t^{-2}.
$$
Then $K^2=YKZ$, and $Y^{-1}Z=t^2pt^{-1}p$ is conjugate to
$h^2t^3$. In the square rows $x_j x_{Kj}=x_{Zj}$ substitute
$x_j=a_{j-1}^{-1}$. This gives (1) exactly. Transitivity of
$Y,Z$ follows from binary triviality, since an orbit function $f$
gives the solution $x_j=f(j)+f(Kj)$ and $K$ is full.

Thus a [three-block reading](reading-the-twisted-square-error-around-its-cycles.md#forgetting-the-names)
recovers $K,Y,Z$ up to simultaneous naming at $6n$ tetrahedra.
There are at most 48 readings and the full cycle leaves at most $n$
origins. Conversely the choices counted by $E_{d_N}$ have $K$ full.
Number by $K$ from any origin and set $p=K^{-1}Z$. This is conjugate
to the involution $Y^{-1}$. Equal $p$ give identical triples after
renaming and hence the same choice at the prescribed pair, whose
centralizer is trivial. This proves the comparisons.

## An exact restriction of the signed lists

Take $k=n+1$ in the
[signed test](a-signed-permutation-and-one-relator-per-position-in-the-mother.md)
and prescribe
$$
                 s_1=-k,\qquad s_{j+1}=-tp(j)\quad(1\le j\le n).
$$
These are **all** negative lists with first entry $-k$.
Their first row identifies the first and last generators. With
$a_i$ the generator at position $i+1$, the row at $i+1$ now gives
$a_{i-1} a_{p(i)}^{-1} a_i=1$ with cyclic indices.

In the signed notation the exact counts are
$$
              c(PX)=1+c(p)+c(tp),\qquad c(PT)=c(h^2t^3).
$$
On positive sites $PX$ acts as $p$ shifted up by one with the
extra site 1 inserted before $k$. On negative sites $-1,\ldots,-n$
it acts as $tp$ on magnitudes. The two remaining sites $0,-k$
interchange. For $PT$ take first return to $0,\ldots,n-1$,
labelling site $j-1$ by $j$. From $j-1$ one goes to $-r$ for $r=tp(j)$.
From there one reaches $tp(r-2)$ with the argument read cyclically,
using the extra intermediate site $-k$ if $r=1$ or $k$ if $r=2$.
An arrival at $n$ continues to zero. This accounts for every site
and gives first return $t^2p t^{-1}p$ in these labels, as required.

## Reading by one or by two cycle identifications

Write $U=Z,\ V=K Z^{-1},\ W=Z Y^{-1}$. Use the
[two braid tables](matching-cycles-of-the-braid-word-in-the-free-mother.md).
They are the transitive plane pairs $(U,W^{-1})$ and $(V,W)$,
and
$$
         UVU=W VUV,\qquad VW=K^2 U K^{-2},\qquad
         W^{-1}U=K V K^{-1}.
$$
The transitivity proof there uses just binary triviality.
The two tables up to separate naming cost $O(n)$ bits.

First identify the $W$ cycles. On the $q$ vertices given by
these cycles, every closed walk comparing the two sides of
$UVU=W VUV$ has three $U$ and three $V$ steps in total.
The sums of binary incidence columns on the two types of step
coincide. The common columns over the $n$ walks have rank $q-1$.
Indeed a function on the cycles annihilating them gives labels
$f(i)+f(Vi)$ on $V$ for which the braid identity holds with bare
$U,W$. As in the braid calculation the $K$ labels then solve the
square rows, hence vanish. So the $V$ labels vanish and transitivity
of $V,W$ makes $f$ constant.

Apply the [three-step reading](two-coefficient-actions-and-a-mixed-relation-in-the-modular-mother.md#reading-the-three-steps-in-blocks)
with $U$ steps on the first table and $V$ on the second. The
bounded-degree plane graph here joins consecutive sites of $U,W$.
A cut $U$ edge still discards at most three walks when counted
as a permutation arrow, since each occurrence in a walk ranges
bijectively over the arrows, including reverse traversals.
Paths can be read in both directions using inverse permutations.
The argument gives at most $2q/3+O(n/\log n)$ site images and
$O(n\log\log(3n))$ other bits. Once identified, $K=VU$ leaves
only the origin to choose.

Alternatively let $\alpha$ be the true identification from the
second table to the first. Supply two bijections instead,
$$
                D=K^{-2}\alpha,\qquad E=K\alpha .
$$
On the second table $D$ takes $VW$ to the first table's $U$,
and $E$ takes $V$ to $W^{-1}U$. They can be supplied for
$(c(U)+c(V))\log n+O(n)$ bits with base-two logarithms, by
giving the image of one site per cycle. But $E D^{-1}=K^3$
on the first table. This permutation has at most three cycles.
Any cube root commutes with it, so at most three more site
images recover $K$. Now $p=K^{-1}U$ after cyclic numbering.
Since $c(U)+c(V)=n+2-q$, this proves (2).

[Permutation, row, three-step rank and reconstruction checks](verify_unsigned_mother.py)
