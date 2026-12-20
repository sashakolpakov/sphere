# A half-turn and two noncrossing matchings in the free mother

The [maximum residual cycle case](maximum-cycle-defect-in-the-free-mother.md)
already contains the full growth question. We can even use
$\ell=b/2$, so the power of the full order in the free mother
is always a fixed-point-free involution. Here is a smaller test
on the active half of the sheets.

## The two matchings

Use $4k$ numbered sites, $k\ge1$, in full order $P$.
Fix partial matchings $L,W$, each with $k$ pairs. Their supports
are disjoint and each matching separately is noncrossing in $P$.
Give the two ends of each $W$ pair one letter and its inverse.
Write these signed values as $y_i$ and use $y_i=1$ off the support
of $W$.

Match each pair of $L$ to a pair of $W$ and choose which end
goes to which. Write $Z$ for the resulting involution exchanging
the two supports, so $Z L Z=W$. There are $2^k k!$ candidates.
The only tests are
$$
 \begin{aligned}
                c(P Z W)&=k+1,                                  \tag{1}\\
 \left\langle y\ \middle|\ y_{Z i}
                  =\prod_{j\in[L i,i)}^{\longrightarrow} y_j
             \quad(i\text{ one end of each }L\text{ pair})
                      \right\rangle&=1.                          \tag{2}
 \end{aligned}
$$
Read the half-open interval cyclically in $P$ order. The two
ends give equivalent equations, since the full circular word
reduces freely by noncrossing. Each right side reduces to the
signed ends of the $W$ pairs **crossing** this $L$ pair, once
each in their original interval order. Indeed pairs wholly inside
the interval enclose only other whole pairs, so cancel recursively.

Let $B_k$ maximize the number passing (1) and (2) for fixed
$P,L,W$. Then
$$
                 B_k\le 48\,(4k)\,2^k\, S_{8k},                  \tag{3}
$$
and for an absolute $C$,
$$
                 S_N\le C^N\max_{1\le k\le 9(2N+3)} B_k.         \tag{4}
$$
The $S_N$ count is unmarked. In particular the wanted lower bound
is equivalent to unbounded $\log(1+B_k)/k$.

## A word calculation on a tree

Put $H=P L$, $J=H Z=P Z W$. Then $c(H)=k+1$ by noncrossing.
The $L$ pairs form a tree on the $H$ cycles. Indeed the graph is
connected by fullness of $P=H L$ and has $k$ edges. We use the
standard fact that for a partial matching with $k$ pairs the
product with a full order has at most $k+1$ cycles, with equality
exactly for a noncrossing matching. Adjacent pair removal gives
equality in the noncrossing case. Two alternating pairs used
first give a split followed by a join and prevent equality.

Test (2) is exactly the presentation with the same signed letters
and the $H$ words
$$
                    \prod_{i\in C} y_i y_{Z i}^{-1}=1
                                 \qquad(C\in H).                 \tag{5}
$$
For a solution of (2) take $h_{P i}=h_i y_i$, pinning one
$h$ to one. Then $h_i=h_{L i} y_{Zi}$ on the $L$ support.
Hence $h_{H i}=h_i y_i y_{Z i}^{-1}$ everywhere, proving (5).
Conversely integrate this last rule on each $H$ cycle using
(5). The common left multiplier on each cycle can be chosen
along the $L$ tree to satisfy $h_i=h_{L i} y_{Z i}$ at one end
of every $L$ pair, and automatically at the other end by inversion.
Now $h_{P i}=h_i y_i$ everywhere, giving (2) with the same letters.

Triviality of (5) forces $\langle H,Z\rangle$ transitive. Otherwise
each orbit contributes a separate dependency among the additive
rows, by summing them. With $k+1$ rows on $k$ letters two such
dependencies are impossible. Thus $J,Z$ act transitively as well.
Under (1) the pair is plane since
$c(J)+c(Z)+c(JZ)=4k+2$.

## Back to the mother group on square orbits

Set $R=Z L W$. These are the actions of the three generators
$Z,R,J$ of
$$
          \Gamma=(C_2\times C_2)*\mathbb Z.
$$
Each Klein orbit is regular. In order around the square its sites
are $i,Z i,W i,Z W i$ for $i$ in the support of $W$.
By the [plane integration](maximum-cycle-defect-in-the-free-mother.md#integration-on-the-plane-pair),
(5) is exactly the condition that
$y_i=c_i^{-1} a_i$ for labels constant on $J,Z$ respectively,
unique upon setting one $c$ to one. Off the support of $W$ this
gives $a_i=c_i$, so on its support $y_i=c_i^{-1} c_{Z i}$.
The $W$ inverse conditions thus give
$$
                   c_i^{-1} c_{Z i} c_{W i}^{-1} c_{Z W i}=1.    \tag{6}
$$
These are the square words with all generators inverted.

If $J,R$ are not transitive together, choosing one free $c$ per
joint orbit, with one pinned, solves (6). Thus a pass forces
transitivity. Also $J R=P W$ has $k+1$ cycles by noncrossing.
Both pairs are plane. This gives a passing
[square action](two-commuting-involutions-and-one-long-cycle-for-every-sphere.md#from-the-permutation-to-squares).
The forward transfer to $S_{8k}$ there uses no degree restriction
on $J$. For a given action choose which of the two transpositions
of $Z R$ in each orbit belongs to $L$. This recovers $L,W$ and
$P=J Z L$. A cyclic origin numbers the whole input. This proves
(3), counting the action up to simultaneous conjugation.

## From every balanced square action

Conversely take any passing square action with $c(J)=k+1$.
Its two plane pairs give $c(H)=c(J R)=k+1$, where $H=J Z$.
Choose $L,W$ provisionally by splitting $Z R$ in every square.
Then $Z L Z=W$. The equivalence of (5) and (6) needs only
the plane pair $J,Z$, so (5) is trivial for every split.

Orient one $W$ pair $(i,j)$ per square. In the free abelian
group on the $H$ cycles, let $e_x$ denote the unit vector
of the cycle of $x$. The corresponding column of (5) is
$$
                   (e_i-e_j) - (e_{Z i}-e_{Z j}).               \tag{7}
$$
Delete one row. The square matrix is unimodular since the
rows of the original matrix sum to zero and generate the full
lattice. Expand its determinant by the two summands of each
column. A nonzero term chooses one of the two pairs in every
square so that the chosen pairs form a spanning tree on the
$H$ cycles. Indeed a disconnected choice would have a zero
reduced incidence determinant.

Use exactly those chosen pairs as $L$ and the rest as $W$.
Then $P=H L$ is full, since each tree edge joins distinct cycles
in any order of insertion. As $P L=H$ and $P W=J R$, the two
matchings are separately noncrossing in $P$. We have (1) and
the tree calculation gives (2). Number the order from any site.
The original square action is recovered up to conjugation.

For the count, use the [one-vertex inequality](../sphere-reduction.md#starting-from-generalized-face-pairings)
and the [square action reduction](two-commuting-involutions-and-one-long-cycle-for-every-sphere.md#from-an-arbitrary-input-to-the-fixed-pair).
In the latter, a one-vertex input of size $m$ has $m+1$
original generators and $m+1$ original rows. One extra generator
is introduced, and each diagonal adds one generator and one
row. Thus the resulting $k$ squares have exactly $k+1$ cycles
of $J$, as required. We have $k\le 9(m+1)$ and $m\le 2N+2$.
The two cited inequalities cost at most exponentially many choices.
So does naming the two matchings by a choice of supports and
two parenthesis words. This gives (4).

## Forcing the half-turn

Put $n=4k$. Insert $n$ fresh sites consecutively after the last
active site of $P$, forming a full order $U$ on $b=2n$ sites.
Extend $L,W,Z$ by fixed sites. Use
$$
       \bar H=U L,\qquad \bar J=\bar H Z,\qquad
                       V=U^n,\qquad Y=V W V^{-1}.
$$
All fresh sites form a single consecutive string inside one
$\bar H$ cycle and one $\bar J$ cycle. The two cycle counts stay
unchanged. Thus $\bar J,Z$ are still transitive and plane,
with $c(\bar H)=k+1$. Since $V$ sends the active half in order
onto the fresh half, $Y$ is a noncrossing prefix within the one
$\bar H$ cycle. We have $W=Z L Z^{-1}$, as required by the
maximum-cycle test. Its group (5) is unchanged since all fresh
letters are one.

Equivalently the three fixed permutations satisfy
$$
       Y V Z=V\bar J^{-1} U,\qquad V=U^{b/2}.
$$
Here $b=8k$ and $c(Y^{-1}\bar J Z)=2k+1$.
Recovery only requires identifying the active half, for example
by the support of $Z$, and taking first returns there. The
coefficient triples have at most exponentially many simultaneous
classes by the plane pair count and the noncrossing prefix.
For each class the named $U$ recovers the other data up to
a choice of origin. Thus the same growth equivalence holds
for the maximum count of $U$ on **one fixed coefficient triple**
in this padded family.

[Checks of the determinant, cyclic words, conjugation and half-turn](verify_half_turn_two_matchings.py)
