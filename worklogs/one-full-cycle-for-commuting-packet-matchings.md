# A single full order for arbitrary paired-transitive Klein squares

Permutations act rightmost first. Write $c(g)$ for the number of cycles.
Take $A=\mu$, $B=\nu$ commuting fixed-point-free involutions on $4q$
sites, $q\ge1$, with all joint orbits of size four. Write $T=AB=BA$.
Take $C=W$ with each of $(C,A),(C,B)$ transitive and plane, so
$$
        c(C)+c(CA)=c(C)+c(CB)=2q+2.
$$
The [square group](two-commuting-involutions-and-one-long-cycle-for-every-sphere.md)
uses one letter $d_i$ per $C$ cycle, one letter set to one, and one row
$$
                    d_i d_{Ai}^{-1}d_{Ti}d_{Bi}^{-1}=1
$$
per quartet. The order wanted in the
[doubled packets](three-packet-differences-in-the-six-involution-mother.md)
is $R=W\mu\nu=CT$. Indeed $R\mu=CB$, $R\nu=CA$ and $R\nu\mu=C$.

**Claim.** By inserting exactly $c(CT)-1$ quartets one obtains the same
square group and the same two plane and transitivity conditions, with
$R$ a full cycle. Marking the old quartets suffices for recovery. For
a trivial square group the new number of quartets is at most
$3q+1-c(C)\le3q$, or at most $2q$ when $c(C)=q+1$. The new $C$ need
not retain a prescribed cycle-length restriction.

## The permutation step

A position $p$ for insertion means the gap immediately after $p$ in $C$.
For an involution $D$ the corresponding old arrow of $CD$ is
$Dp\longmapsto Cp$. Thus the cycles on the gap names are those of
$DC$, by conjugation by $D$.

If $TC$ has more than one cycle, take gaps $p,s$ in **different**
$TC$ cycles but in the **same** $BC$ cycle, allowing an exchange of
the roles of $A,B$ in this step. Such gaps always exist. Otherwise
both $BC$ and $AC$ preserve each $TC$ cycle. But
$$
               (BC)(TC)^{-1}=A,\qquad (AC)(TC)^{-1}=B
$$
so the three permutations generate a group containing $A,B,C$,
contradicting transitivity. One can even choose $s=BCp$ in the chosen
roles, by taking a step that leaves a $TC$ cycle.

Add one quartet $u,v,x,y$ with
$$
      A'=(u\ v)(x\ y),\quad B'=(v\ x)(y\ u),\quad
      T'=(u\ x)(v\ y)
$$
on its new sites. Extend $C$ by inserting $u,v$ in this order after
$p$, inserting $x$ after $s$, and fixing $y$. Thus $c(C')=c(C)+1$.
Only the old arrows at $Dp,Ds$ change in each of the three products.
Here are all the replacement paths, using old names for their endpoints.
$$
\begin{array}{c|ll|l}
 & \text{from }Dp & \text{from }Ds &\text{extra cycles}\\ \hline
 C'A' & Ap\to u\to Cp & As\to x\to y\to Cs & (v)\\
 C'B' & Bp\to u\to y\to v\to Cs & Bs\to x\to Cp & -\\
 C'T' & Tp\to u\to Cs & Ts\to x\to v\to y\to Cp & -
\end{array}
$$
The first product gains one cycle. The second exchanges the targets
of two arrows on a common cycle, splitting it. The third exchanges
targets on distinct cycles, merging them. This proves both plane
equalities and the desired decrease of $c(CT)$. The paths apply even
if the gaps are consecutive or the two old arrows have a common
endpoint. Transitivity on each side persists since the old actions
are recovered on old sites by first returns, $u,v,x$ meet old $C$
cycles, and $y$ meets them by either involution.

The new row in these roles is $d_u d_v^{-1} d_x d_y^{-1}=1$.
Since $d_u=d_v$, it eliminates the fresh letter $d_y$ by
$d_y=d_x$. Exchanging the two involution names only reverses the row
up to cyclic start. The original reference and every old row remain
unchanged, proving group preservation over arbitrary groups.

## Size and reading

If the square group has trivial binary abelianization, $C,T$ are
transitive together. Indeed any bit constant on $C,T$ satisfies the
square rows, since two opposite occurrences always agree. A nonconstant
bit can be translated to vanish at the reference, contradicting the
hypothesis. Of the $2q$ transpositions of $T$, first apply a spanning
tree on the cycles of $C$. Each of its $c(C)-1$ transpositions merges
two cycles, and each remaining one can increase the count by at most
one. Thus $c(CT)\le 2q+2-c(C)$, proving the size bound.

Iterate until $CT$ is full and name its sites in cyclic order.
The two packet matchings recover $T$ and then $C=RT$. Restrict $A,B$
to the marked old quartets and take the first return of $C$ to their
sites. This recovers the old triple up to simultaneous conjugacy even
when later insertions used earlier new sites. A mask of the quartets
costs at most $2^{3q}$ possibilities in the trivial-group case.
No sequence of merges, local role choices or old labelling is needed.

[Direct permutation and word checks](verify_ct_merger.py)

## The growth comparison on a fixed numerical order

Let $B_j$ count the numerical ordered pairs of commuting involutions
with regular four-point orbits on $4j$ names. Require the [doubled
packet test](three-orbit-counts-for-doubled-mother-actions.md) to
pass for the prescribed successor $R=(1,\ldots,4j)$, with both
$W,\mu$ and $W,\nu$ transitive for $W=R\mu\nu$. If $D_q$ is the
centralizer orbit count of the square test linked above, then
$$
           D_q\le\sum_{j=q}^{3q}\binom jq B_j,\qquad
           B_j\le2304 S_{96(16j+1)} .
$$
The first bound uses the mask of old quartets and the exact group
equivalence. The second uses the path on $4(4j)+1$ slots and the
[six-involution transfer](six-involutions-and-their-adjacent-returns-in-the-mother.md).
The path fixes every slot name, so it recovers both matchings.
Thus $\log(1+B_j)/j$ is unbounded exactly when $\log(1+S_N)/N$
is unbounded. In the first implication from the original count,
use $S_N\le C^N\sum_{q\le c_0N}D_q$ from the square test.
In particular on these commuting actions the
[exceptional quartet bound](three-packet-differences-in-the-six-involution-mother.md#allowing-exceptional-quartets)
requires more than $O(j/\log j)$ quartets without consecutive names
for an unbounded rate.
