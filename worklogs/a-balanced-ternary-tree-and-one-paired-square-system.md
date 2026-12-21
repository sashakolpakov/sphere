# A balanced ternary tree and one paired square system

For $r=2s+1\ge3$ fix **any** ordered full ternary tree with $s$
nodes of each bit. Use the [two orders](two-ternary-orders-for-the-four-returns-of-the-free-mother.md)
$A,B$ and the [series and parallel graph](series-and-parallel-substitutions-in-the-ternary-returns.md)
$H$. The graph depends only on the tree. It has $s+1$ vertices
on each side. Its edges, in the order of the first walk, are
$$
        2i:v_i\longrightarrow u_i,\qquad
        2i+1:u_i\longrightarrow v_{Ti},\qquad T(i)=i+1\bmod r .
$$
The repeated $u$ vertices are the cycles of $U$, and the repeated
$v$ vertices are the cycles of $VT^{-1}$, where
$B(2i)=2U^{-1}(i)+1$ and $B(2i+1)=2V(i)$.

Vary just $\pi\in S_r$. Give each $u$ vertex a variable $h$ and
each $v$ vertex a variable $g$, using subscripts for occurrences.
Fix $h_0=g_0=1$. There are $r-1$ remaining generators. Use the
$r$ equations
$$
            h_i g_i^{-1}=h_{\pi i} g_{T\pi i}^{-1}\qquad(0\le i<r).  \tag{1}
$$
The two requirements are
$$
 \begin{split}
  c(\pi)+c(T\pi)+c(U\pi)+c(V\pi)&\ge r+3,\\
           \text{the group in (1)}&\text{ is trivial}.
 \end{split}                                                       \tag{2}
$$
Let $D_r^*$ be the maximum number of distinct solutions $\pi$
of (2) on a single such tree. For absolute constants,
$$
 \boxed{\displaystyle
       S_N\le C^N\left(1+\sum_{\substack{3\le r\le24N\\r\text{ odd}}}
                     D_r^*\right),\qquad
       D_r^*\le C_1^r \sum_{m=2r-2}^{4r-4}S_m .}                    \tag{3}
$$
Thus unbounded $\log(1+D_r^*)/r$ is necessary and sufficient
for superexponential growth. There are no further conditions
on the four cross pairs. The inequality in (2) always becomes
equality on a solution.

One can use the following two-stage version. First require the cycle
sum to equal $r+3$ and require that a deleted-row determinant of the
[branch matrix](branch-determinants-and-the-integral-return-index.md)
be a unit. The survivors have trivial integral abelianization in
the original mother. The remaining test is the **nonabelian**
system (1).

## Why (1) forces the two transitivity conditions

Use $P_0=\pi,P_1=T\pi,P_2=U\pi,P_3=V\pi$ and write $o_{ij}$
for the number of orbits of a pair $P_i,P_j$. Assign $g=1$
and give $h$ a constant on each orbit of $\pi,U$, with value
one at the orbit of zero. These values solve (1) in every
target group. Interchanging the two sides gives the analogous
test with $T\pi,VT^{-1}$. Consequently triviality in (1)
forces $o_{02}=o_{13}=1$.

The relative permutations for these two pairs have transposition
length $s$ by balance and the bit calculation. The orbit
inequalities therefore give
$$
            c(P_0)+c(P_2)\le s+2,\qquad c(P_1)+c(P_3)\le s+2.
$$
Since $2s+4=r+3$, the cycle inequality forces both plane
equalities. In particular we can integrate each pair of
positive lists. Their common letters then satisfy
$$
                x_i=h_i^{-1}h_{\pi i}=g_i^{-1}g_{T\pi i},
$$
which is (1). The two common left gauges are uniquely fixed by
$h_0=g_0=1$. The integration and difference substitutions are
mutually inverse over every group, by the
[two-list proof](series-and-parallel-substitutions-in-the-ternary-returns.md#integrating-both-pairs-of-lists).
This proves that (2) gives a pass in the four positive systems,
so the second bound of (3) follows from the ternary comparison.

Conversely, at sum $r+3$ a pass in the four positive systems
forces all four $o_{ij}=1$. Indeed there are $r+3$ binary rows
of rank $r$ and the cross orbits give $\sum o_{ij}-1$
independent dependencies. Hence all four orbit counts are one,
and the same integration proves (1) has trivial group.

## Keeping the minimum return count in the universal reduction

The [one-site comparison](one-common-insertion-in-the-four-returns-of-the-free-mother.md#recovering-the-two-blocks)
bounds $S_N$, to an exponential factor, by the sum of counts
of contracted passing four-colour tables on $m\le24N$ sites.
Use the table **before** the odd site is inserted. Thus $p,y$
have only even cycles, exchange the two shores, and
$$
      c(p)+c(y)+c(py)+c(p^{-1}y)=m+4.
$$
In the connected graph on the $p$ and $y$ cycles put
$r=m+1-c(p)-c(y)$. Its cycle rank is $r$, and the two mixed
systems have $r+3$ cycles altogether.

Take a spanning tree, cut the other $r$ edges into ends, and
root at one of those ends. Every internal vertex has an odd
number of ordered children. The first contour uses the given
child orders. The second reverses them at $p$ vertices.
Suppress unary vertices in this ordered tree. Replace each
vertex of odd arity greater than three by a ternary tree
with those children as leaves, using the same bit throughout
the replacement. For instance split off the first two children
and recurse on the remaining odd list. Reversing at every
internal node of the replacement reverses the entire original
child list. Thus the two contour orders are unchanged. The
original pairing still joins even to odd ends by the bank
argument, so it gives an ordinary $\pi$. The signed contour
words are unchanged, whence we have a pass at sum $r+3$.
If $r>1$ the branch determinant test forces $r$ odd and
the two bit counts equal. Hence this is counted in (2).

The data lost cost at most exponentially many choices in $m$.
Mark the internal edges of the ternary tree to be contracted.
Insert the suppressed unary vertices on the edges including
the root and leaf edges, recording chain lengths in unary.
Record the old vertex bits, the initial shore choice and any
distinguished site. The root-end contour, paired ends and
restored rotations recover the action. The case $r=1$ has
only unary vertices and its unique pairing, with the same
record bound. There are at most $16^r$ bit-labelled tree shapes
by preorder. Summing gives the first bound of (3).

## The determinant directly on the square equations

For **any** $\pi$ on this balanced tree, the matrix of (1) on
abelianization, after omitting row zero, has the same cokernel
up to Smith invariants as $Y_1$ with row zero omitted. The sum
of the rows of the full square matrix is zero. In particular
the omitted equation is automatic on abelianization.

Indeed give the paired ends increments $t_i,-t_i$ in any
abelian group. With $t_0=0$, integrate around $A$ starting
at the gap just before edge zero with potential zero. The
gap after edge zero has potential zero too. Requiring the
four gaps around the three children at each parallel node
to agree in opposite pairs says exactly $Y_1^\top t=0$
by (1) of the branch calculation. These are all the
identifications making $H$. The potentials are now $h_i,g_i$
at their respective vertices. The increment on edge $2i$
is $h_i-g_i$ and the opposite increment on $2\pi(i)+1$ is
$g_{T\pi i}-h_{\pi i}$. This gives the additive square test.
These integrations and differences are inverse. They give
the assertion over the integers by applying them to universal
abelian presentations, or by counting solutions in cyclic
groups of every prime-power order. In particular at sum
$r+3$ the single determinant tests the order even before
checking any orbit counts.

## The cycle inequality matters

With $t$ a ternary node on three leaves and dots for leaves take
$$
        (\cdot,((\cdot,t,\cdot),\cdot,\cdot),\cdot),\qquad
        0101\ \text{in preorder},\qquad
        \pi=(3,4,0,1,2)\ \text{in image notation}.
$$
The square words, using integers for letters and negatives for
inverses, are
$$
 (3,-2),\ (1,-3,-2),\ (1,-4,3),\ (2,-4,4,-1),\ (2,-3,4,-1).
$$
The fourth and first words identify $1,2,3$ as letters, then
the second kills that letter and the third kills $4$.
The return count is six, two short. Thus even triviality of the
full square group alone would give false positives.

[Comparison of square ranks, determinants and literal return tests](verify_balanced_ternary_squares.py)
