# Two stars and transposition in the four-block mother

Fix $g\ge1$, $0\le h\le g$, $n=3g+2h$, $m=g+h$. Use rightmost-first
permutation products and read words in forward cycle order. Let
$L=(1,\ldots,n)$. Fix **two** permutations $A,B$ of type
$3^g 2^h$ such that
$$
      A,B\le L,\qquad \langle A,B\rangle\text{ transitive}.
$$
Here $A\le L$ means $c(A)+c(A^{-1}L)=n+1$. In particular the
two cycle systems are noncrossing in one given numerical order.

The only choice is a conjugator $W$ from a list of
$3^g2^h g!h!$ permutations. Require
$$
               W A W^{-1}=B,\qquad c(W)=m.                       \tag{1}
$$
Use one generator per cycle of $W$. Require that the products
on the cycles of $A$ kill all generators. Thus the relations have
lengths two and three, even when $W$ has long cycles. Equivalently,
use one generator per cycle of $A$ and products on $W$. In fact
the two groups are isomorphic whenever the exponent matrix is
nonsingular. A singular matrix rules out both passes.

Write $K_{g,h}$ for the maximum number passing for one fixed pair.
Then
$$
 K_{g,h}\le 8n S_n,\qquad
 K_{g,h}\le192n S_{16n},\qquad
 S_N^{(1)}\le\sum_{h=0}^{N+1}16^{3(N+1)+2h}K_{N+1,h}.             \tag{2}
$$
The second inequality uses only the four-block quotient of
$\Pi=C_2*\mathbb Z*C_2$. Both matchings of its
[alternating-circuit construction](alternating-circuits-in-the-four-block-lift.md)
may be stars, with the same hub and exactly the same leaves.
In particular there is no growth loss from imposing the two
star conditions together. The first inequality uses the smaller
direct word transfer. Together with the
[one-vertex comparison](../sphere-reduction.md), (2) makes
unbounded $\log K_{g,h}/n$ equivalent to the requested lower bound.

## Transposing the two cycle systems

Let $G(U,V)$ have letters $x_i=x_{Ui}$ and relators the products
around all $V$ cycles. Suppose $c(U)=c(V)=m$, $\langle U,V\rangle$
is transitive, the matrix of intersection sizes of their cycles
is nonsingular, and
$$
       c(U^{-1} V U V^{-1})=n+2-2m.
$$
Then $G(U,V)\cong G(V,U)$.

The exponent matrices of the two groups are transposes, so
nonsingularity is necessary for either pass.

Both $(U,VUV^{-1})$ and $(V,UVU^{-1})$ are transitive.
For example a union $D$ of orbits of the first is a union of
$U$ cycles, as is $V^{-1}D$. They meet each $V$ cycle in equal
numbers, so nonsingularity implies $D=V^{-1}D$. Use transitivity
of $U,V$ and then exchange the roles. Both comparison pairs
are plane since the two commutators have equal cycle counts.

For an assignment of the $x_i$ in any group, including a
nonabelian one, label arrows of both $V$ and $UVU^{-1}$ by
$x_i$ at their common source $i$. Each rotation has trivial
cycle products by $x_i=x_{Ui}$. The alternating returns have
trivial products too, cancelling at each source. Hence there
are elements $f_i$, unique with $f_o=1$ at a fixed site, such
that
$$
               f_{Vi}=f_i x_i=f_{UVU^{-1}i}.                     \tag{3}
$$
This uses [plane elimination](nonuniform-digons-and-six-matchings-in-three-pairs.md#necessity-of-eight-local-equalities)
on the two rotations, with one inverted.

Set $y_i=f_i f_{Ui}^{-1}$. Its products on $U$ cycles telescope.
Also $f_{UV i}=f_{VU i}=f_{Ui}x_i$, so
$$
           y_{Vi}=f_i x_i (f_{Ui}x_i)^{-1}=y_i.
$$
These are the relations of $G(V,U)$. Exchanging $U,V$, the
unique potential for $y$ in (3) is $f_i^{-1}$, so the reverse
operation restores every $x_i$. Applying the two substitutions
in the presented groups proves the isomorphism.

For $U=A,V=W$ in (1), the commutator equality follows from
transitivity of $A,B$ and the two prefix conditions. In fact
$$
  2m-2\ \le\ |A^{-1}B|\ \le\ |A^{-1}L|+|L^{-1}B|=2m-2,
$$
where $|a|=n-c(a)$ and the first inequality is the permutation
cycle inequality. Thus the test can be read on the shorter
of the two lists whenever convenient.

## A star for each prefix

Take darts $H_i,D_i$. Give the $H$ darts rotation $L$ and
the $D$ darts rotation $A^{-1}$, forming $T$. Match $D_i$
to $H_i$ by $P$ and to $H_{Wi}$ by $J$. Both matchings join
the hub to every leaf. Following two steps, the cycle counts
of $TP,TJ$ are $c(LA^{-1}),c(LB^{-1})$, each $n+1-m$.
This gives both plane charts. The alternating circuits correspond
to $W$ cycles, and their number is $c(T)-1$.

Assign $y_i$ at $H_i$ and $y_i^{-1}$ at $D_i$, constant on
$W$ cycles for the $y$ values. The leaves give the inverses
of the $A$ products up to cyclic shifts. The hub product
follows by deleting interval blocks of the noncrossing partition
$A$ one by one. Since each deletion multiplies a consecutive
word to one, no commutation is needed. This identifies the group
exactly. If $m>1$ the hub is unique and its starting dart determines
the entire numbering via $L$ and $P$. Thus at most $n$ choices of
$W$ yield any anonymous triple. If $m=1$ the only possible word
is a proper power of the sole letter and there is no pass. The
alternating-circuit bound gives the second inequality of (2).

For the first use the
[fixed plane map count](positive-presentations-and-binary-planar-rotations.md#a-single-permutation-coset-with-one-group-condition)
on the fixed rotations $A,B^{-1}$ and
the sewing $W^{-1}$, which satisfies
$W^{-1}B^{-1}W=A^{-1}$. Its words read $A$ letters along the
cycles of $W^{-1}$. Reading all relators backwards gives an
isomorphic group by inverting every generator. The transpose
calculation therefore gives the required group. The direct
bound is $8n S_n$.

## Choosing the common full cycle

Start with a one-vertex input. By the
[positive word reduction](positive-presentations-and-binary-planar-rotations.md#computing-the-compatible-rotations)
it has a recoverable list of positive words on $g=N+1$ trivalent
letters and $h\le g$ bivalent letters. On the occurrences let $A$
be the rotation of the letters at their positive ends and $W$ the
successor in each word. The two rotations of the connected plane
map are $A,W^{-1}A^{-1}W$. Hence $(A,B^{-1})$ is also transitive
plane by conjugating and exchanging the two rotations with
simultaneous inversion. We have $c(W)=m$ and $|A^{-1}B|=2m-2$.

Take a shortest factorization of $A^{-1}B$ into transpositions.
Their edges connect the $A$ cycles because $A,B$ act transitively.
Keep any spanning tree of these edges on the $m$ cycles. Move
its $m-1$ factors to the front of the written product without
changing them, conjugating the passed factors. Multiplying $A$
on the right by those first $m-1$ factors gives a full cycle,
since every step joins two cycles. Its distances from $A,B$
are each $m-1$ since the factorization stays shortest. Thus both
are prefixes of this full cycle. Number it by $L$.

This requires no extra occurrences. In particular there is no
need for the additional full-cycle test of the
[opposite-cycles construction](two-opposite-full-cycles-in-the-four-colour-mother.md).
The pair $A,W$ recovers the original words directly. There are
at most $4^n$ possibilities for each prefix, giving the last
inequality in (2).

[Permutation checks and substitutions in both directions](verify_four_block_stars.py)
