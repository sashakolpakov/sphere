# A fixed odd-layer quotient with many Latin tables

Use the free mother $F(t,p,q)$ and the six return words
$t,p,q,pt,qt,qp^{-1}$ from the
[single group transfer](a-single-walk-group-in-the-three-layer-action.md).
For infinitely many $n$ there are $\exp(\Omega(n^2\log n))$ inequivalent
inputs of length $36n^2$ with the following properties.

* All six line systems are Hamiltonian on their lines.
* The four involutions needed for the [single-layer free group calculation](free-group-of-one-reflected-dihedral-layer.md) still exist.
* The quotient obtained by imposing all words inside the four odd
  layers is cyclic of order 23, independent of $n$.

This last quotient is a necessary quotient for any completion
confined to the four layers. The gap is to realize a group of bounded
order by compatible turns at linear additional cost in the degree,
for enough inputs.

## The two tables

Work in coordinates $u=x,v=-y$ of the
[dihedral construction](dihedral-tables-with-six-hamilton-families.md).
Write $Q=\mathbb Z/23$, $E=\mathbb F_3^j$, $H=Q\times E$,
$k=3^j$, $n=23k$, $e=(1,0)\in H$. Take the recursive seed $f$ there
starting on $Q$ with value 1. That recursion works at any odd base.
It gives all six line tests and $f=e$ off the two projected lines
$u_Q=v_Q$ and $u_Q+v_Q=-1$.

On $E^2$ take disjoint sets
$$
                 (a+\langle b\rangle)\times(c+\langle b\rangle),
                       \qquad 0\ne b\in E.                       \tag{1}
$$
Choose one representative of each direction in advance. Define
$G$ to equal the representative $b$ throughout each chosen set
and zero elsewhere. Translating either argument independently by
a multiple of the value preserves the value. All the resulting
translations are invertible by changing the sign.

For $s=(u,v)$ define an $E$-valued function $\phi$. On projected
coordinates $(i,l)=(u_Q,v_Q)\in\{3,4\}\times\{7,8\}$ put
$$
                     \phi(s)=(-1)^{i+l}G(u_E,v_E).
$$
Copy by interchanging arguments and replacing either argument
$a$ by $e-a$, with no change of value. The eight rectangles
are disjoint. Set $\phi=0$ elsewhere. On functions let $P,R$ advance
the first and second arguments respectively by $e$. Put
$$
 \lambda=(R-P)\phi,\qquad \mu=(1-PR)\phi,\qquad
 \delta=(1-PR)\lambda=(R-P)\mu .                                \tag{2}
$$
Include $E$ in $H$ by its zero first coordinate. Define
$$
 Z(s)=u-v+\lambda(s),\qquad W(s)=u+v+\mu(s),\qquad
 p=u+f(s)-\delta(s),\qquad q=v+f(s)+\delta(s).
$$
Here $p,q$ in a table entry denote indices, independent of the
generator names in the mother. Use the three movements
$$
         r s=(u,q),\qquad c s=(p,v),\qquad d s=(p,q).             \tag{3}
$$

For fixed projected indices, each error in (2) is a scalar multiple
of one function $G$ with signed, possibly exchanged, arguments.
Indeed the eight rectangles enlarged by the backwards shifts of
(2) are still disjoint. For $\delta$ they are
$[1,4]\times[5,8]$ and its images by swaps and coordinate reflections
$i\mapsto-1-i$. For $\lambda,\mu$ they are
$[2,4]\times[6,8]$ with reflections $i\mapsto-i$ and swaps.
For each copy, the errors are unchanged by translating either
fibre argument by multiples of the same value of its signed copy
of $G$. This proves that both $Z,W$ are Latin by first solving
for the projected index and then inverting the fibre translation.

At a point of an enlarged $\delta$ rectangle, $f=e$. Consequently
$$
 \lambda(d s)=(PR\lambda)(s),\qquad
 \mu(r s)=(R\mu)(s),\qquad \mu(c s)=(P\mu)(s).
$$
The only nonzero terms reached by these shifts are in the
corresponding copy, where the extra translations preserve the
values. Outside the rectangles all the errors involved vanish,
even if $f\ne e$. It follows by (2) and $3\delta=0$ that
$$
                     Z(d s)=Z(s),\qquad W(r s)=W(c s).           \tag{4}
$$

Use the even bit triangles $L$ with $C_0$ index $Z$ and $C_1$ index
$W$. At $K_s$ use $A,B$ indices $u,v$ for both bits and the two
$C$ indices $Z(s),W(s)$. At $M_s$ use $A$ indices $u,p$, $B$
indices $v,q$ and $C$ indices $Z(s),W(r s)$. As before take the four
odd triangles of each block. Equation (4) gives the four even
addresses $s,r s,c s,d s$.

## The six cyclic permutations

Within each enlarged $\delta$ rectangle the sum of $\delta$ on each
row, column and either diagonal is zero, holding the fibre arguments
fixed. For the diagonal of slope $+1$ this follows by telescoping
$1-PR$, and for slope $-1$ by telescoping $R-P$. For rows and
columns it follows from the opposite signs in each two-entry row
and column of $\phi$, also after applying the operators in (2).
These identities apply separately to each copy.

The projections of $r,c,d$ agree with the seed projections. Over
every projected input their maps on fibres are bijections, by the
seed outside the rectangles and by translation along (1) inside.
For $r,c,d$ the changes of the two fibre arguments inside a rectangle
are, respectively,
$$
             (0,\delta),\quad(-\delta,0),\quad(-\delta,\delta).
$$
In each row, column or slope $+1$ diagonal segment their total change
vanishes. The value of the underlying signed copy of $G$ stays fixed
along the segment and each term is a fixed scalar times that value.
Thus passage through the segment agrees with the seed between
its first input and last output.

For $r'=dc^{-1}$, $c'=dr^{-1}$ and $d'=cr^{-1}$, index a step by
$s$ at its original $M$ block. Their inputs are $c s,r s,r s$
respectively. In this indexing the projected steps advance along
a row, a column or a slope $-1$ diagonal, respectively. Their changes
of fibre coordinates relative to the seed are
$$
             (0,\delta),\quad(-\delta,0),\quad(-\delta,-\delta).
$$
The inverse input map inside the rectangle preserves the same
underlying value by (1). Outside, the primed steps coincide with
the seed, since the inverse input maps also coincide there. The same
zero-sum calculation therefore applies.

On any projected line choose a starting position outside all
modified segments. Such positions exist since each coordinate
of a rectangle avoids zero in the step indexing. The permutation
after 23 steps on that fibre agrees with the seed. For each of
the six movements it has $k$ cycles of length $k$ there. The lifted
cycles have length $n$ and there are $n$ of them. The indices
preserved are the rows, columns, $Z$ for $d$ and $W$ for $d'$,
by (3) and (4). Each index occurs $n$ times. This proves the line
tests and hence the local order conditions.

## Conjugacies of the four pairs

Put $S(u,v)=(v,u)$ and $N(u,v)=(-v,-u)$. By the two symmetries
$\phi(Ss)=\phi(s)=\phi(Ns+(e,e))$, one has
$$
 \mu(Ss)=\mu(s),\quad\lambda(Ns)=\lambda(s),\quad
 \delta(Ss)=-\delta(s),\quad\delta(Ns-(e,e))=-\delta(s).
$$
Hence $S$ preserves $W$, $N$ preserves $Z$, $SrS=c$ and $SdS=d$.
Moreover
$$
                 rNd=Nr,\qquad cNd=Nc,\qquad dNd=N.
$$
Indeed the seed symmetries apply outside the rectangles. Inside,
$Nd s=(-q,-p)$ has error $-\delta(s)$, since the shift of its
fibre coordinates from $Ns-(e,e)$ preserves this error by (1).
Thus $rNd s=(-q,-u)$ and $cNd s=(-v,-p)$, as required.

In the order $00,01,10,11$ of the $AB$ bits, take the pairs
$$
             (r,c),\ (r^{-1},c'),\ (r',c^{-1}),\
                       ((r')^{-1},(c')^{-1}).
$$
The involutions $S,N,N,S$ respectively conjugate the first member
of each pair into the second, and preserve the corresponding
$C$ index. They therefore reverse the third movement obtained
by dividing the second by the first on the right. These are all
the identities needed for the matched reflection proof. Each
separate completed layer has free group of rank $(n-1)(n-2)/2$.

## What survives every separate layer word

Use the [four-layer potential calculation](the-odd-layer-quotient-of-the-dihedral-table.md).
Upon formally imposing every closed word in each odd layer the
remaining equations are
$$
\begin{aligned}
 g_{01}(u)g_{12}(Z)&=g_{02}(v),&
 g_{01}(u)g_{13}(v)&=g_{03}(W),\\
 g_{02}(v)g_{23}(u)&=g_{03}(W),&
 g_{12}(Z)g_{23}(u)&=g_{13}(v).
\end{aligned}
$$
Pin $g_{0i}(0)=1$ so all zero values are one. Both errors vanish
when $u_Q=0,1$, when $v_Q=0$ or when $u=v$. Taking $v=0$, $v=u$
and $u=0$ gives a common function $\psi$ for all the transitions
except $g_{12}$, which equals $\psi^{-1}$ pointwise. The second
equation says $\psi(u+v)=\psi(u)\psi(v)$ for every $v$ whenever
$u_Q=1$. The set of $u$ for which this identity holds for every
$v$ is closed under addition, and those with $u_Q=1$ generate $H$.
Thus $\psi$ is a homomorphism into the arbitrary group of labels.

The remaining conditions say exactly that $\psi$ kills every
value of $\lambda,\mu$. At $(u_Q,v_Q)=(4,8)$ the value of $\mu$
is $G(u_E,v_E)$. Reserve one set (1) in each basis direction.
The quotient is now precisely $Q$, since all errors lie in $E$
and their values span $E$.

## Growth and the degree of the lifted action

The $j$ reserved sets can be placed greedily for large $j$. Each
direction supplies $k^2/9$ choices and each earlier set excludes
at most nine of them. Then add $a=\lfloor k^2/162\rfloor$ sets.
There are $k^2(k-1)/18$ in total, and each chosen set excludes
at most $9(k-1)/2$ possibilities. At least half are available
at every step for large $j$. Even dividing the ordered choices by
$a!$ gives $\exp(\Omega(k^2\log k))$ distinct functions $G$,
since each nonzero value at a point specifies the whole set there.
The $L$ triangles recover $W$, and thus $G$. Forgetting names
costs at most $(6n)!$, and marking the old families among $O(n^2)$
occurrences costs at most $\exp(O(n^2))$. These losses preserve
the order of growth in the logarithm.

Here is why bounded order would suffice for the **actual** group.
Let a walk system of total length $M$ give the degree $2M$ action
of the free mother above, with stabilizer $D$. Let $J$ be the
subgroup generated by all based first returns of the six words,
using every path to each starting point. It is normal in $D$.
If $[D:J]=b<\infty$, act instead on the cosets of $J$. Each
conjugated cyclic subgroup of a return word intersects $J$ and
$D$ identically, since its generator of intersection with $D$
is already a based first return. Hence the first return powers
stay the same at every lift. They generate $J$, so the new
action has trivial return quotient and degree $2bM$.

The four-colour count gives $4bM$ tetrahedra and at most 48
recoveries of this action. Its original block system is recovered
by choosing the block through one specified point, at cost at most
$\binom{2bM-1}{b-1}$, since all other blocks are translates.
For $b=23$ this would give $92M$ tetrahedra and polynomial loss.
The count of possible lengths $M=O(n^2)$ and bounded orders is
also polynomial. This argument only applies to a compatible
realization of the required relations. A quotient of order 23
alone does not bound $[D:J]$.

The [checker](verify_twisted_latin_layers.py) verifies the two Latin
squares, six permutations, four conjugacies and generators of the
error subgroup at $n=69,621$.
