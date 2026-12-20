# Coarsening the square-root returns

In the [square-root test](square-roots-and-one-return-in-the-free-mother.md)
with two matchings, extra cycles of the return permutation give at
most an exponential factor. There is a reduction **at the same number
of sites**. It preserves the presented group on its original letters,
up to inverting individual letters when the final two matchings are
chosen.

Use rightmost-first composition. On $4k$ sites let $S$ be the full
order and $L,W$ the two separately noncrossing matchings of size
$k$, with complementary supports. Let $s$ exchange the supports
and have $s^2=LW$. Put
$$
                 J=Ss,\qquad A=sW,\qquad B=A LW.
$$
Then $A,B$ are commuting involutions acting on regular quartets,
$JA=SL$, $JB=SW$. Write $c(g)$ for the number of cycles.
The test reads
$$
 z_i=z_{ABi}=z_{Ai}^{-1}=z_{Bi}^{-1},\qquad
 \prod_{i\in D}^{\longrightarrow}z_i=1
                    \quad(D\text{ a cycle of }J).
$$
There is one generator per quartet. Say the test passes if the
presented group is trivial.

Let $b_k^{(2)}$ be the maximum, over fixed $S,L,W$, of the
number of passing roots $s$. Let $b_{k,0}^{(2)}$ be the analogous maximum requiring
$c(J)=k+1$. For $k\ge1$,
$$
 b_{k,0}^{(2)}\le b_k^{(2)}
 \le 4k\,2^k 4^{4k}\binom{4k}{2k}\operatorname{Cat}_k^2
                     b_{k,0}^{(2)}.                            \tag{1}
$$
The reduction only needs the binary exponent matrix of the displayed
presentation to have column rank $k$. It works even if the group
itself is nontrivial.

## Conditions that persist without the full order

Keep $A,B$ unchanged and allow $J$ to vary. We require just
$$
 \langle J,A,B\rangle\ \text{transitive},\qquad
 c(JA)=c(JB)=k+1,\qquad \text{binary rank } k.               \tag{2}
$$
The initial data satisfy these conditions on a pass. Indeed,
$s$ preserves each quartet and $S=Js^{-1}$ is full. The two
cycle counts are the noncrossing conditions. A nonzero solution
to the additive rows over $\mathbb F_2$ would give a nontrivial
character.

Let $\alpha(i),\beta(i)$ be the joint orbits of $J,A$ and
$J,B$ at $i$, respectively. Write $a,b$ for the numbers of
such orbits and $c=c(J)$. Make a bipartite graph on the two
orbit sets with one edge per $J$ cycle, joining its two orbits.
It is connected by (2). The binary column for each quartet is a
cycle vector of this graph. At a vertex on the first side the
occurrences come in $A$ pairs, and on the second in $B$ pairs.
Hence
$$
 k\le c-a-b+1.
$$
The permutation Euler inequalities for $J,A$ and $J,B$ give
$2a,2b\ge c-k+1$, using $c(A)=c(B)=2k$. All inequalities are
equalities. Thus both pairs are plane on every orbit, and
$$
                     a=b=o,\qquad c=k+2o-1.                 \tag{3}
$$

Also the two permutations
$$
                       H_A=JA,\qquad H_B=JB
$$
are jointly transitive. Give each of their common orbits an
arbitrary bit $h_i$, constant on that orbit. Since
$AB=H_A^{-1}H_B$, the expression $h_i+h_{Ai}$ is constant on
each quartet. It is $h_i+h_{Ji}$ because $Ji=H_A Ai$, so its
sum on every $J$ cycle vanishes. Full binary rank forces
$h_i=h_{Ai}$ everywhere. Now $h$ is invariant under $A,B,J$,
and therefore constant. This proves joint transitivity.

We will use the following redundancy on each orbit of $J,A$
or $J,B$. All but one of its $J$ products imply the remaining
product, in any group. For $J,A$, view $J$ as vertex rotations
and $A$ as edge reversals. The letters at opposite ends are
inverse. Contract a spanning tree toward the omitted vertex.
In a contraction join the two cyclic lists after deleting the
two opposite occurrences of the contracted edge. If the word at
one end was one, the word at the other end is one exactly when
the joined word is one, by a cyclic shift and substitution.
At the single remaining vertex the remaining matching is
noncrossing by the plane equality. Indeed contraction preserves
the face count by splicing out the two ends in the face cycles,
so $r$ surviving edges have $r+1$ faces when $r>0$.
The remaining word freely reduces to one, also when $r=0$.
The argument for $J,B$ uses the same inverse condition.

## Merging two pairs of return cycles

Suppose $o>1$. Form another bipartite graph whose vertices are
the $H_A$ cycles and $H_B$ cycles, now with one edge per site.
It is connected by joint transitivity. A vertex on the first side
has constant $\alpha$, and is called mixed if it sees more than
one $\beta$ among its edges. Define mixed on the second side
by exchanging the roles. A mixed vertex exists on each side.
Otherwise one of $\alpha,\beta$ would be constant on every
vertex of this connected graph.

Take a shortest path from a mixed first vertex to a mixed second
vertex. Its interior vertices are not mixed, so all path edges
have the same two labels, say $\alpha_0,\beta_0$. Let $v,r$
be the first and last edges, allowing $v=r$ for a one-edge path.
At the first vertex take an edge $u$ with
$\beta(u)\ne\beta_0$, and at the last an edge $w$ with
$\alpha(w)\ne\alpha_0$. The sites thus satisfy
$$
\begin{array}{c|cc}
 &\alpha&\beta\\\hline
 u&\alpha_0&\beta_1\\
 v,r&\alpha_0&\beta_0\\
 w&\alpha_1&\beta_0
\end{array}
\quad
 \alpha_1\ne\alpha_0,\quad\beta_1\ne\beta_0.
$$
In addition $u,v$ are on one $H_A$ cycle and $r,w$ on one
$H_B$ cycle. Set
$$
                   R=(u\ v)(r\ w),\qquad J'=RJ.
$$

Both transpositions merge $J$ cycles. This follows from the
three different label pairs even when $v,r$ are on the same
cycle or are the same site. Hence $c(J')=c-2$, and transitivity
in (2) persists since every old $J$ cycle lies inside a new
one. In $H_A$ the first operation $(r\ w)$ joins cycles in
different $\alpha$ classes, leaving $u,v$ together. Then
$(u\ v)$ splits their cycle. In $H_B$ the first operation
splits, then the second joins across different $\beta$ classes.
Thus both required cycle counts are unchanged.

The new products follow from the old by concatenating cyclic
shifts. Conversely the old cycle at $u$ was the only affected
cycle in its $\beta_1$ orbit, and the old cycle at $w$ the
only one in its $\alpha_1$ orbit. Both old products follow from
untouched rows by the redundancy just proved. Cancelling these
two words from the merged products recovers the old products at
$v,r$, whether there were one or two. This proves equality
of the normal closures, hence also preservation of binary rank.
Equation (3) now gives exactly one fewer orbit on each side.

This step does not require $J's^{-1}$ to be full. Repeating
it yields $J_*$ with $c(J_*)=k+1$ and both pairs transitive.

## Recovering a full order

Write $H=J_* A$. The binary matrix with one row per $H$ cycle
and one column per quartet, counting its four sites modulo two,
has rank $k$. Indeed, if $h$ is constant on $H$ cycles with
zero sum on each quartet, then $h_i+h_{Ai}$ is constant on
each quartet. Again it equals $h_i+h_{J_*i}$, so binary rank
for $J_*$ forces $h_i=h_{Ai}$. Transitivity of $J_*,A$
makes $h$ constant, proving the claim on $k+1$ rows.

As in the [half-turn selection](the-half-turn-and-two-noncrossing-matchings-in-the-free-mother.md#from-every-balanced-square-action),
delete one row. Each column is the sum of the incidence columns
of the two $AB$ pairs in that quartet, using the $H$ cycles
as vertices. Expand the binary determinant multilinearly. Some
choice of one pair per quartet has nonzero determinant. Those
$k$ edges connect all $k+1$ vertices, since a disconnected
choice would have deficient rank, and so form a tree.

Call the selected matching $L_*$, the rest $W_*$. The order
$S_*=H L_*$ is full because the tree edges merge different
cycles in any order. We have $S_*L_*=J_* A$ and
$S_*W_*=J_* B$, each with $k+1$ cycles. Thus the matchings
are separately noncrossing. The root $s_*=A W_*$ has square
$L_* W_*$, exchanges the supports and satisfies
$S_*s_*=J_*$. Its letters give the same group after possible
inversions on individual quartets.

## Counting inverse images

Number the final sites in the full order $S_*$. There are
at most $\binom{4k}{2k}\operatorname{Cat}_k^2$ choices of
the two matchings in that order. The final root recovers
$A,B,J_*$. Every step back to $J$ simply splits a cycle by
a transposition, twice per merge step. Such a split separates
two contiguous sublists in the current cycle, preserving both
cyclic orders. Thus the original cycles inside each final cycle
form a noncrossing partition and inherit its cyclic order. On a
cycle of length $r$ there are at most $4^r$ possibilities,
giving $4^{4k}$ overall. No history of the merges is needed.

Choose the original $L$ by one bit per quartet, then recover
$W,s=A W$ and $S=Js^{-1}$. Number the sites in the original
full order using at most $4k$ choices of origin. This proves
(1).

The [checker](verify_coarsening_square_root.py) tests the three cases
for $v,r$ (same site, same cycle, distinct cycles). It checks the
splicings and free reductions, compares solutions in $S_3$ on
small inputs including a presentation of $C_3$, and verifies tree
selection and recovery through as many as 16 successive steps.
