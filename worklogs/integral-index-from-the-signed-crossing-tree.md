# Integral index from the signed crossing tree

Take the [four-involution mother](a-tree-of-crossing-chords-and-one-matching-in-the-involution-mother.md)
and suppose $M$ reverses all three prescribed bits. Use the
[partition](counting-by-the-quotient-of-the-crossing-tree.md)
$\mathcal P$ of the crossing tree $T$ of $C$ by the $CM$ circuits.
Write $p_A,p_B,p_C$ for the three circuit counts and put
$d=m+1-p_A-p_B$. Let $G$ be the point stabilizer quotient by the
specified normal closure.

There is a signed version of the quotient test over the integers.
At a vertex $i$ of $T$ assign
$$
                  b_i=1-\#\{\text{even ends of chord }i\}.
$$
Give the ordered edges of $T$ the unique antisymmetric flow
$f_{ij}$ satisfying $\sum_j f_{ij}=b_i$. Every value is $1$ or
$-1$. Each part of $\mathcal P$ has total $b$ zero. Collapse
the parts, adding the signed values between them. The quotient
is bipartite, with bit $\epsilon_{AC}+\epsilon_{BC}$, and gives
a matrix $R$ of signed sums from the first side to the second.
Both row and column sums vanish.

Write $\Delta_l(R)$ for the gcd of absolute values of all minors
of order $l$, with $\Delta_0=1$ and zero if no such minor exists.
Then $d$ is even and
$$
                  |G_{\rm ab}|=\Delta_{d/2}(R),                     \tag{1}
$$
where zero denotes infinite order. Thus even if the detailed words
are unknown, the integral index is determined by just the $CM$
partition, the fixed tree with the parity of its chord ends and
the sum $p_A+p_B$.

At the prescribed total $p_A+p_B+p_C=m+3$, finiteness requires
equal part sizes $h$ on the two sides of the quotient. In that
case delete **any one row and any one column** of $R$ and take
the absolute determinant. This is (1) because $d/2=h-1$ and all
these cofactors agree in absolute value. Unequal sizes force rank
below $d/2$ by the vanishing sums.

## The circulation

For a matching $F$ write $L_F^-$ for the arrays on the ends having
opposite values at mates. Give each $M$ pair its free letter in
the direction even to odd. Its positive and negative ends identify
the exponent lattice with $L_M^-$. On $2m$ ends use $D$ equal to
one above the diagonal, zero below, with diagonal one at even ends
and zero at odd ends. For any two disjoint oriented chords the
pairing of their signed indicators by $D$ is zero if they do not
cross and $1$ or $-1$ if they cross, changing sign upon exchanging
the chords. The self-entry is the number of even ends minus one.
In particular the form on $L_M^-$ is alternating.

Orient every $C$ chord by its zero end for $\epsilon_{AC}$.
The sum of the signed indicators is in $L_A^-$ and is therefore
killed by $D$, by consecutive cancellation. The off-diagonal
matrix on these indicators is exactly the asserted flow, since
the row sums including the diagonal are zero. Uniqueness follows
by stripping leaves of the tree. The sum of indicators in each
$CM$ circuit lies in $L_M^-$ by bit reversal, and is precisely
its exponent vector. Its self-entry is zero, proving the charge
condition. In the circuit basis the resulting matrix is
$$
                  \begin{pmatrix}0&R\\-R^\top&0\end{pmatrix},       \tag{2}
$$
since crossings change the indicated bipartition bit.

## The index calculation

Over any field, the radical on $L_M^-$ is
$$
        (L_M^-\cap L_A^-)+(L_M^-\cap L_B^-).                        \tag{3}
$$
Indeed let $z$ be in $L_M^-$ and set $w_i=(-1)^i z_i$ in the
numbering starting at zero. The radical condition is that $Dz$
be constant on $M$ pairs, by orthogonality to $L_M^-$.
The suffix sums make $Dz$ constant on $B$ pairs, including the
wrap by zero total. Also $w-Dz$ is constant on $A$ pairs.
When $Dz$ is constant on $M$ pairs, multiplying the two
summands of $w=(w-Dz)+Dz$ by the alternating signs gives the
required decomposition. Conversely $D$ kills the first summand
of (3), and on the second gives $w$ up to an additive constant,
since on $L_B^-$ the suffix after a full $B$ pair cancels.
Thus (3) holds.

The two spaces in (3) have bases the signed circuit vectors
of the first two families. They intersect in one dimension by
the alternating circle. The same decomposition works integrally.
In particular quotienting the exponent lattice by these two lists
gives a free lattice of rank $d$. The alternating form induced
there is unimodular, since (3) holds in every characteristic and
the circuit generators reduce to bases of the two spaces in (3).
In particular $d$ is even.

The remaining vectors are the images of the $CM$ circuit vectors
in that lattice. Their index is the gcd of the absolute determinants
obtained by taking $d$ of them. Equivalently use absolute Pfaffians
of the corresponding principal submatrices of (2), since a basis
of the lattice has absolute Pfaffian one and changing columns
multiplies the Pfaffian by their determinant. A nonzero Pfaffian
requires $d/2$ vectors per side and gives the corresponding
absolute minor of $R$. This proves (1).

[Direct comparisons with the integral return presentation](verify_integral_crossing_tree.py)
