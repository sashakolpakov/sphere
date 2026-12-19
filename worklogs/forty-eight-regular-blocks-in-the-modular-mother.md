# Forty-eight regular blocks in the modular mother

Use $M=C_2*C_3=\langle b,z\mid b^2=z^3=1\rangle$ and
$w=(bz)^3z$. Write $U_r$ for the torsion-free index $6r$ classes
normally generated in their stabilizers by the first returns of $w$,
as in the [one-word count](one-return-in-the-modular-mother.md).
We use traversal order throughout. We may rotate $w$ and read
$z^{-1}bzbzb$. All conjugates of the return subgroups are
unchanged by a cyclic shift.

Every pass projecting to the regular six-block action of $S_3$
below also projects to its regular refinement on $48$ blocks,
with deck group $\mathrm{GL}_2(3)$. This branch alone satisfies
$$
                            S_N\le U_{96N}.                       \tag{1}
$$
The factor of 48 for forgetting a projection disappears for the
specific transport table used in (1).

## The forced refinement

On $(\pm,i)$ with $i$ modulo three let $z$ add one at $+$ and
subtract one at $-$, while $b$ exchanges the signs. This is the
regular action of $S_3$. Its kernel $K$ is free of rank two.
Contract each $z$ triangle and the $b$ edge at zero. The other
two $b$ edges from $+$ to $-$ read $u$ at 1 and $r$ at 2, with
inverse labels in the other direction. These contractions just
use the ambient $z^3,b^2$ relations since each generator is free
of fixed points.

The initial letters $(+,0),(+,1),(+,2)$ give all three
two-step returns of $w$, respectively
$$
   r u^{-1}r u,\qquad r^{-1}u^{-1}r u^{-1},\qquad u^2 r^{-2}.
$$
For example starting at $(+,i)$ the six traversed $b$ indices
are $i-1,i+1,i-1,i,i+1,i$. Up to cyclic shift and inversion
these are the [three quaternion words](three-quaternion-returns-in-the-six-block-mother.md)
$$
             u^{-1}r u r,\qquad r u^{-1}r^{-1}u^{-1},
             \qquad r^2 u^{-2}.
$$

Let $J$ be their normal closure in $K$. Since these are all
returns with all access paths, $J=\langle\!\langle w^2\rangle\!\rangle_M$.
Any passing $H\le K$ lies in $J$, since all its normal generators
project to powers of the three returns. The relations invert $u,r$
by one another and equate their squares, so that common square has
order dividing two. Collecting terms gives at most eight elements,
and the quaternion units realize all eight. Thus $K/J=Q_8$ and
$[M:J]=48$.

For the matrix identification take
$$
        b=\begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
        z=\begin{pmatrix}1&1\\0&1\end{pmatrix}
               \quad\text{over }\mathbb F_3 .
$$
They generate both elementary transvections by conjugation and
include determinant $-1$, hence generate $\mathrm{GL}_2(3)$.
Here $(bz)^4=-I$ and $w$ is conjugate to $(bz)^4 b$. Thus $w^2=1$
and the image order $48$ proves the identification. In particular
$J$ itself passes.

## Transporting the four colours

Write quaternion coordinates $r^i u^j=(i,j)$, $0\le i<4$ and
$0\le j<2$. The regular 48-point action has sites $(\pm,k,q)$,
where $z$ acts as above with $q$ unchanged. From $+$ the $b$ step
right multiplies $q$ by $1,u,r$ at $k=0,1,2$, respectively,
and the reverse step uses the inverse. The Schreier graph over
$K$ after contracting the indicated trees is $K_{4,4}$. Use
red vertices $A,B,C,D=1,r^2,ru,r^3u$ and blue vertices
$0,1,2,3=u,r,r^2u,r^3$, in the indicated orders. The 24 first
returns of $w$ are four-cycles, one per rectangle in the
[quaternion list](three-quaternion-returns-in-the-six-block-mother.md).
They are the $J$ returns before any further fibre permutations.

Normalize a four-colour input by its first matching. Call the
remaining three permutations $p,q',s$ on $d$ names. Use the
following transports from red to blue, reversing by inversion.
$$
\begin{array}{c|cccc}
  &0&1&2&3\\\hline
 A&1&1&1&1\\
 B&1&1&p&p\\
 C&1&1&1&q'\\
 D&1&1&1&s
\end{array}
$$
This is the [nine-comparison table](nine-permutation-comparisons-in-the-quaternion-mother.md)
with the third generator trivial. More explicitly row $A$ and
column zero are a tree. The six rectangle words
$AB01,AB23,AC01,AC02,AD01,AD12$ set the remaining entries to
the displayed form, leaving a free group on the three parameters.
Their singleton returns at every site kill the kernel of this
free quotient inside every lifted stabilizer. The remaining
rectangle words after substitution are trivial or cyclic shifts
of the six pairwise comparisons of $1,p,q',s$, up to inversion.
All six occur. Thus the filled subgroup quotient of the lift is
exactly the usual four-colour return group. Transitivity also
agrees, since the three free parameters generate the fibre action.

## Reading the projection without a mark

For the [rank-coloured flag input](nine-permutation-comparisons-in-the-quaternion-mother.md#embedding-every-sphere-action-into-this-count)
on $d=12N$ names the four matchings are pairwise distinct.
The first three rank changes act differently inside a tetrahedron.
The fourth changes to the paired face. Even if the pair lies
in one tetrahedron, changing rank two reaches three different
faces as the edge varies on the original face. The fourth
rank change also cannot agree identically with ranks zero or
one since it changes the face occurrence. Equality on one shore
would imply equality on both by inversion. Thus none of the
six comparisons is the identity permutation.

Mark a coarse site when the $w^2$ transport there acts identically
on its fibre. Substitution of the table gives exactly ten marked
rectangles,
$$
      AB01,\ AB23,\ AC01,\ AC02,\ AC12,\ AD01,\ AD12,\
      BC01,\ BD01,\ CD12 .
$$
For an explicit check the following table lists the marked
quaternion coordinates in the six blocks. Use $R$ for the step
$z^{-1} b z^{-1} b$ and $U$ for $z b z b$. The final column
keeps a marked site $v$ only if $vR$ and $vRU$ are also marked.
$$
\begin{array}{c|l|l}
 (+,0)&1,r,ru&1\\
 (+,1)&u,r,r^3u&\\
 (+,2)&1,r^2,r^2u,r^3u&\\
 (-,0)&1,u,ru&\\
 (-,1)&1,u,ru,r^2&ru\\
 (-,2)&r,r^2u,r^3u&
\end{array}
$$
To obtain the middle column, follow two copies of $z^{-1} b z b z b$
from each site. Omit the $b$ edges at index zero and read the four
remaining quaternion steps. Their red and blue endpoints give the
rectangle. Of the two surviving sites, only $(+,0,1)$ has
$vR^{-1}$ unmarked. This singles out one site with no nonidentity
deck symmetry.

In a transitive lift any two projections onto this regular action
differ by a deck transformation. Indeed the image of one fine site
determines the projection and deck transformations act regularly
on the coarse sites. An isomorphism between two lifts from the
table must preserve the mark pattern on their projections because
it intertwines $w^2$. Hence the induced deck transformation fixes
the distinguished site and is the identity. This argument uses
whole-fibre equality of the $w^2$ permutation with the identity.
A comparison may have individual fixed names.

With the projection determined, tree normalization recovers
$p,q',s$ up to simultaneous fibre naming. The rank-coloured flags
recover the original unmarked input. The lifted degree is
$48\cdot12N=6\cdot96N$, proving (1).

See also [first-return divisors in the modular mother](first-return-divisors-in-the-modular-mother.md)
for the quotient associated to a common return divisor.

[Word, matrix, rectangle and inverse-reading checks](verify_modular_regular_48.py)
