# Aligning two actions on the same return in the cubic mother

Work in the [index-six subgroup](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md)
of $\Lambda=S_3*_{C_2}S_3$. We write **both** free words and
permutations with rightmost letter acting first. Thus the free
subgroup and the prescribed subgroup are
$$
 F=\langle k,z\rangle,\qquad
 y=k^2z^{-1}k^{-1},\qquad w=y^{-1}z,\qquad L=\langle y,z\rangle .
$$
Use capitals for their actions on $n$ cosets. We fix $Y,Z$ with
$\langle Y,Z\rangle$ transitive and $c(Y)+c(Z)+c(W)=n+2$, counting
fixed points as cycles. A numerical extension has $K^2=YKZ$.
For a point stabilizer $H$ the group after killing its peripheral
returns is
$$
 G_K=H/R_H=\langle x_i\ (1\le i\le n)\mid x_i x_{Ki}=x_{Zi}\rangle .
                                                        \tag{1}
$$
Here and below group labels of arrows multiply in **traversal**
order. The criterion for passing is $G_K=1$.

**Reduction.** At exponential cost one can fix two transitive
permutation pairs and all shifts within cycles. The only remaining
choice is a permutation of equal-length cycles of $W$ between the
pairs. With $u=c(W)$ the exact group test has $u-1$ letters and
$u-1$ words of length at most six. Both the letters and the words
have explicit labels in this permutation problem. No abelianization
is needed for the reduction.

## An involution of the free subgroup

Put $j=k^{-1}z$ and use the automorphism
$$
      \phi(k)=k^{-1},\qquad \phi(z)=kz^{-1}k^{-1}.
$$
Direct substitution gives
$$
 \phi^2=1,\qquad
 \phi(y)=j=k^{-2}y^{-1}k^2,\qquad
 \phi(w)=w^{-1},\qquad \phi(j)=y .
$$
This preserves the three return classes up to conjugacy and
inversion, with **no** conjugation for the common word $w$.
Write
$$
         J=K^{-1}Z,\qquad R=K Z^{-1}K^{-1}=J W^{-1}.
$$
The two actions to align are $(Y,W)$ and $(J,W^{-1})$. We have
$c(J)=c(Y)$ and $c(WJ^{-1})=c(Z)$. The latter permutation is
$K Z K^{-1}$. Thus the cycle equality is unchanged.

For a passing extension the second pair is transitive. In fact
let $T$ over $\mathbb F_2$ have $(Tx)_i=x_i+x_{Ki}+x_{Zi}$.
Passage implies invertibility by (1). In coordinates renamed by
$K$, its transpose is the analogous matrix for $K^{-1},R$.
For $f$ constant on the joint orbits of $J,R$, the vector
$v_i=f_i+f_{K^{-1}i}$ is in this last kernel. This follows by
substitution using $(K^{-1})^2=J K^{-1}R$. Thus $f$ is also
invariant under $K^{-1}$, and $\langle K^{-1},R\rangle
=\langle K,Z\rangle$ is transitive. This argument requires only
binary invertibility.

## Integrating the second action

From here assume just that **both** pairs are transitive, with the
cycle equality. Denote a $W$-cycle by $[i]$, choose any one cycle
as root and put $h_{\rm root}=1$. Make the substitution
$$
             x_i=h_{[i]}^{-1}h_{[J^{-1}i]}.                  \tag{2}
$$
Then the group with letters $h$ and the substituted relations
of (1) is isomorphic to $G_K$.

To prove this, give $J^{-1}$ at $i$ the label $x_i$ in $G_K$
and give $W$ the identity labels. All three systems of circuits
have product one. Indeed
$$
        x_i=x_{Zi}x_{ZJ^{-1}i}^{-1},\qquad
        x_{Ki}=x_i^{-1}x_{Zi},
$$
so products telescope on the $J^{-1}$ cycles and on the
$WJ^{-1}=K Z K^{-1}$ cycles respectively. Only the first step
of $WJ^{-1}$ carries a label.

For clarity, these circuit products suffice over any group.
Gauge a spanning tree of the $2n$ arrows to one, using a
change of labels at each name. Join circuits across each arrow,
reading the product circuits backwards. The adjacency graph is
connected by transitivity, since each product traversal joins
the two generator circuits at its intermediate name. It stays
connected after deleting the tree arrows. A nonempty cut supported
on the tree would give a nonempty even subgraph of that tree,
by summing the corresponding circuit traversals modulo two.
The remaining $n+1$ adjacencies form a tree on $n+2$ circuits.
Stripping leaves proves that all remaining labels are one in
this gauge. Thus the original labels integrate to unique
potentials based at the root. They are constant on $W$-cycles.

In particular the potentials are words in $x$ read along a tree.
In the substituted group those same tree paths telescope to the
original $h$'s. This gives the two inverse homomorphisms.

## Delete any tree of relations

Join the $J$-cycle and $Z$-cycle of each name $i$ by an edge
indexed by $i$ in a bipartite multigraph $X$. It is connected,
since $\langle J,Z\rangle=\langle K,Z\rangle$. Take **any**
spanning tree $T_X$. Keep exactly the following relations off
the tree, using the shorthand $h_i=h_{[i]}$,
$$
     r_i=h_i^{-1}h_a\,h_{Za}^{-1}h_b\,h_c^{-1}h_{Zi}=1,\qquad
     a=J^{-1}i,\quad b=J^{-1}Za,\quad c=J^{-1}Zi.              \tag{3}
$$
These are $x_i x_{Ki} x_{Zi}^{-1}$ after (2). There are
$n-c(J)-c(Z)+1=u-1$ of them.

Indeed, in the free group on the $h$'s, products of $x_i$ around
$J^{-1}$ cycles and of $x_{Ki}$ around $Z$ cycles are already
one by (2) and $WJ^{-1}K=KZ$. At a $J$ vertex the corresponding
product of $x_{Zi}x_{ZJ^{-1}i}^{-1}$ also telescopes. At a $Z$
vertex the product of $x_i^{-1}x_{Zi}$ telescopes. Hence either
vertex with all but one relation known forces the last, even
when factors do not commute. Strip leaves of $T_X$ to recover
all the omitted equations.

There is a precise abelian consequence. Make a matrix $D$ with
one row per edge of $X$ and one column per nonroot $W$-cycle,
using the exponent sums in (3) before tree deletion. Orient $X$
from the $J$ side to the $Z$ side. Each column is an integral
circulation by the two product identities. If the abelianization
is finite, its order is the lattice index of these columns in
the integral circulation lattice. Indeed projection onto the
chords of any spanning tree identifies that lattice with
$\mathbb Z^{u-1}$ by leaf elimination. The projected determinant
in absolute value is the abelianization order. Every other
maximal minor vanishes since the omitted edges contain a
cycle and projection loses its circulation. In particular for a
passing action every tree choice has determinant $\pm1$.

## The same rows in both readings

Exchange the two actions by $\phi$. In the second reading take
$h'_i=h_i^{-1}$ on the same cycles. Then
$y_i=h_i h_{Y^{-1}i}^{-1}$ is its substituted letter. In (3)
one has $h_{J^{-1}i}=h_{Y^{-1}Ki}$ and
$h_{J^{-1}Ki}=h_{KZi}$. Consequently $r_i=1$ says
$h_i^{-1}y_{Ki}^{-1}=h_{Zi}^{-1}y_{KZi}^{-1}$. Since
$h_{Y^{-1}Zi}=h_i$, this is
$y_{KZi}y_{Zi}=y_{Ki}$. This is exactly the second relation
at $KZi$ because $R K Z=K$. Thus each equation individually
has the same solution set under the substitution.

## Counting actual cycle permutations

Fix one representative of each of the two pairs, writing the
second as $(J_0,V)$. Match $W$-cycles with $V$-cycles of the
same lengths in reversed cyclic order. Choose fixed origins in
the lists. For each source cycle prescribe the offset of the
image of its origin from the target origin. This defines a
bijection $p$ of the two name sets with $pW=V^{-1}p$. Put
$$
                    J=p^{-1}J_0p,\qquad K=ZJ^{-1}.
$$
The numerical test is just
$$
              J^{-1} Z J^{-1} = (Z^{-1}YZ) J^{-1} Z .         \tag{4}
$$
It is (1)'s permutation hypothesis after cancelling the first
$Z$ in $K^2=YKZ$. The other test is triviality of (3). Given
$K$, all identifications $p$ differ by automorphisms of the
second pair. There are at most $n$ since the pair is transitive.

For fixed first pair with $m_d$ cycles of $W$ of length $d$,
the passing count is therefore at most
$$
                       C^n\prod_d m_d! .                       \tag{5}
$$
Indeed there are at most exponentially many second pair types
by the [connected coefficient count](counting-cubic-extensions-with-several-coefficient-orbits.md#the-cost-of-forgetting-labels)
applied to $J,R$. All offsets together cost at most
$\prod_d d^{m_d}\le 2^n$ choices. Only the permutations of
lists remain. Thus $\sum_d m_d\log m_d=O(n)$ suffices for an
exponential count.

For the exact growth comparison let $B_n$ be the maximum count
of passing **cycle permutations** for two fixed representatives
and fixed offsets as above. Restrict the first pair to the
[universal symmetric family](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md)
and the second to transitive pairs of the indicated cycle
equality. An empty maximum is zero. In particular $Y,J$ are
involutions on all accepted inputs. Then
$$
 B_n\le 48n S_{6n},\qquad
 S_N\le C_1^N\max_{360N+4\le n\le420N+5} B_n .
$$
The first inequality uses the at most $n$ identifications per
extension. For the second, partition the passing extensions of
each prescribed pair by the second representative and offsets,
choosing one identification per extension. A cycle permutation
in each part recovers $K$. Apply the two inequalities of the
universal symmetric family.

The bounds leave open the count when many cycles of one length
can be permuted. Equation (4) and normal generation in (3)
must both survive those permutations.

[Checks on the cycle permutations, noncommuting labels and tree minors](verify_common_cubic_return.py)
