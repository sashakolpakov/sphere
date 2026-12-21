# Splitting shared marks by the three returns of the free mother

Use the [free mother $F_3$](a-two-colour-return-on-the-blocks-of-the-universal-mother.md)
with matchings $E_0=1,E_1=A,E_2=B$ fixed and $C$ to be counted
on $n$ names. Permutations compose rightmost first. With a connected
plane retained pair the first returns for the fixed colours permit
trivializing their arrows. The other three return families then have
positive words on one letter $x_i$ per input, in the forward cycles
of
$$
                   T_r=E_r^{-1}C\quad(0\le r<3).
$$
We use the [positive cycle presentation](one-colour-sphere-switch-action.md).
A full pass makes the group trivial. For most of the argument it
suffices that the matrix $M$ stacking the cycle indicators of the
three $T_r$ has full column rank over $\mathbb F_2$.
In particular this applies to the natural symmetric action.

## Equations using just the fixed permutations

Keep separate copies of the input and output names. Put marks
$\alpha_i$ on inputs and $\beta_j$ on outputs, requiring
$\alpha_i=\beta_{Ci}$. A mark class contains both kinds of names.
The initial marks are the only ones paid for below.

Use one variable $g_v$ per name on either side, writing $g'_j$ on
the output side. Use two more variables per mark $a$, denoted by
$u_{a1},u_{a2}$, and set $u_{a0}=1$. Impose the equations
$$
            u_{\alpha_i r}g_i=u_{\beta_{E_r i} r}g'_{E_r i}
                         \qquad(i\in[n],\ 0\le r<3).             \tag{1}
$$
Split each mark by equality of its $g$ values in **all solutions**.
Use the additive binary group for a matrix calculation. For full
passes one may also use the group presented by (1) itself.
The latter version makes no assertion about decidability.

**Every passing $C$ still matches equal marks after the split.**
Indeed put $f_r(i)=u_{\alpha_i r}g_i$. In any solution, (1) gives
$$
            f_r(i)^{-1}f_r(T_r i)
                 =g_i^{-1}u_{\alpha_i r}^{-1}u_{\beta_{Ci} r}g'_{Ci}
                 =g_i^{-1}g'_{Ci}.
$$
The right side is independent of $r$, so its products around every
one of the three return families are trivial by telescoping.
Taking these values for $x_i$ forces them all to be one. In the
binary version this last step uses exactly the rank hypothesis.

Repeat with new variables for the new marks. There are at most
$n-1$ strict rounds for a nonempty family. This splits the marks
simultaneously for **all** compatible passes using only $A,B$ and
the initial arrays. If each last class has one input
and one output, this determines $C$ without enumerating candidates.

## Counting with a residual forest

For an initial $k$-letter alphabet the number of permutations that
can be separated completely in this way is at most $k^{2n}$.
The two arrays may be chosen differently for each permutation.
For a residual class let $b_i$ be its number of outputs, using
the class of input $i$. These sizes are known after splitting.
For any two of the three return permutations form their bipartite
cycle incidence graph with one edge per input. Let $H_s$ retain the
edges with $\log_2 b_i\ge s$ and write $\beta(H_s)$ for its cycle
rank. Put
$$
             R(C)=\min_{\text{three pairs}}
                       \int_0^\infty \beta(H_s)\,ds .
$$
If each member admits initial arrays with $R(C)\le L$, their number
is at most
$$
                           3 k^{2n}8^n\,2^L.                     \tag{2}
$$
Apply the [weighted forest bound](a-spanning-forest-for-all-orders-of-the-third-permutation.md#charging-only-independent-cycles-of-expensive-edges)
with uniform head choice within each final class, disclosing the
choice of pair. The quotient of any two $T_r$ in the order
$T_r T_s^{-1}=E_r^{-1}E_s$ is fixed, as required there. In particular
when the nonsingleton classes induce a forest for some pair there
is no further cost for arbitrary head choices.

One may replace $2n\log_2 k$ by a total binary prefix code length
for the two arrays, using a common code and ordering of the names.
For example if the frequencies of marks on one side have entropy
$h$, name marks by decreasing frequency and use a code of length
at most $1+2\log_2 j$ for the $j$th mark, by sending the binary
length in unary and suppressing the leading one. Both arrays then
cost at most $2n(1+2h)$ bits together.

## Exact binary stopping condition

For analysis fix **any** compatible pass. Write $U_r$ for the
space of functions on input names constant on each $T_r$ cycle,
$H$ for the functions constant within current marks and $W=H^\perp$.
The step splits a class if and only if
$$
             \bigcap_{r=0}^2 (U_r+H)\ne H ,
  \quad\text{equivalently}\quad
             \sum_{r=0}^2 (W\cap\ker\partial_{T_r})\ne W .      \tag{3}
$$
Here $\partial_T$ has the cycle indicators as rows.
Indeed the telescope shows $g'_{Ci}=g_i$, so $f_r$ is constant on
$T_r$ cycles. Conversely for three such functions with the same
class modulo $H$, take $g=f_0$, $g'_{Ci}=g_i$ and use $f_r-f_0$
for the two offsets on each mark. This satisfies (1).
Taking orthogonal complements proves the second description.

In particular a stable partition is also a barrier to enlarging
the classes at the start and then trying to split them for free.
If every solution of (1) has $g$ constant on classes, identifying
some of the offset variables cannot produce a solution separating
two names within any one old class. This remains true at subsequent
steps by induction.

There is a description by binary strings. A certificate of complete
separation from input marks consists of a binary string per cycle
of each $T_r$, all strings of equal length. Read the three strings
at a name. For any two different names with the same initial mark,
require that all three comparisons first differ at the same finite
digit. This condition is **necessary and sufficient** for complete
binary separation. For sufficiency, proceed by digits. Within each
class that has survived the earlier digits, comparison of the next
bits either changes all three or changes none. Hence their pairwise
differences are constant in the class and (3) permits this split.
For necessity take a basis of the solutions of (1) at each round
and append all the corresponding $f_r$ bits to the strings. Up to
the first separation the three bits always change together.

Within one mark, the maps from first strings to second and third
strings thus preserve common prefix lengths. They extend to
automorphisms of the full binary tree of that height. At each
prefix, match the occupied children as prescribed and extend to a
permutation of the two children. The extensions form a $2$-group
action on the leaves, with a separate choice of the two maps at
each mark. This does not require the permutation image of $F_3$
itself to be a $2$-group.

## Three marks and arbitrarily many strict rounds

For $m\ge1$ use $n=3m+1$ inputs $j=0,\ldots,3m$. Label each by
three indices, stopping at the last row $3m$.
$$
\begin{array}{c|ccc}
 j &0&1&2\\\hline
 3i&i&i&i\\
 3i+1&i+1&i&i\\
 3i+2&i+1&i+1&i
\end{array}
$$
In column $r$ rotate the occurrences of each index in increasing
order to give $T_r$. Take $C=T_0$, $A=C T_1^{-1}$,
$B=C T_2^{-1}$.

These are actual passes. Each $T_r$ has $m+1$ cycles.
The permutation $A$ has the single long cycle
$$
    (0,2,5,\ldots,3m-1,3m-2,3m-5,\ldots,1)
$$
and fixes the remaining $m$ names. For $B$ replace the increasing
list $2,5,\ldots,3m-1$ by $3,6,\ldots,3m$. Their supports connect
all names through zero. In $A^{-1}B=T_1 T_2^{-1}$ the long cycle
runs up the multiples of three from zero through $3m$ and down
$3m-1,3m-4,\ldots,2$, fixing the other $m$ names, as is seen by
following the two rotations. Thus the retained pair is connected
plane. In the positive presentation the singleton at zero of $T_0$
kills $x_0$. Each successive $j>0$ is the last element of a cycle
of one of the three columns, with all its earlier elements killed.
This kills $x_j$.

Give $j$ and $Cj$ on their respective sides the mark $j\bmod3$.
After $s$ binary rounds the classes on inputs are precisely
$j\bmod(3\cdot2^s)$. To see this assume the current modulus is
$3d$. For the bits on the index cycles in the three columns write
$p_i,q_i,r_i$. At $3i$ and $3i+1$ the offsets include
$p_i+q_i$ and $p_{i+1}+q_i$, respectively. Both are periodic
in $i$ with period $d$ wherever defined. Hence so is
$p_{i+1}+p_i$. Summing $2d$ consecutive differences proves
$p_{i+2d}=p_i$ wherever both occur. Thus no solution of (1)
can split further than modulus $6d$ in this step. Taking
$p_i=q_i=r_i=\lfloor i/d\rfloor\bmod 2$ gives allowed offsets
and splits each old class exactly by the new modulus.
This proves the claim, giving $\lceil\log_2(m+1)\rceil$ strict
rounds.

In this family two marks cannot begin the binary refinement.
More generally suppose the three pair incidence graphs of the
$T_r$ are connected. Two nonempty marks give $\dim H=2$.
For any three $f_r$ with the same class modulo $H$, at least
two agree modulo constants since $H$ modulo constants has just
two elements. Those two belong to their respective spaces of cycle functions
$U_r$, whose intersection consists of constants. Thus both are
constant and the class modulo $H$ is zero. The pairs here are
connected since successive rows of the index table share at
least one entry in every chosen pair of columns.

[Binary equation checks without supplying the missing permutation](verify_free_mother_shared_marks.py).

## Two marks also fail over arbitrary groups in the contracted case

Suppose the three pair incidence graphs are connected,
$\sum_r c(T_r)=n+2$, and the return group is trivial.
Then two marks cannot start even the noncommutative refinement.
Indeed let the input mark be $t_i\in\{0,1\}$. Multiply each of
$f_1,f_2$ on the left by a constant to write
$$
                   f_1(i)=g^{t_i} f_0(i),\qquad
                   f_2(i)=h^{t_i} f_0(i).
$$
If $f_0$ is nonconstant, all ratios $f_0(j) f_0(i)^{-1}$ lie
in $\langle g\rangle$, by walking with $T_0,T_1$. At least one
$T_1$ step changes $f_0$, giving $g$ or its inverse. The $T_0,T_2$
walks give the same conclusions for $h$. Thus $\langle g\rangle
=\langle h\rangle$. By a common right normalization all three
functions take values in this cyclic group.

Identify that group additively with $R=\mathbb Z$ or
$\mathbb Z/d\mathbb Z$, taking $g=1$ and $h$ a unit. Over $R$ the
three spaces of cycle functions modulo constants form a direct sum
equal to all functions modulo constants. Indeed keep one all-ones
row and drop one cycle row per family from $M$. The resulting square
matrix spans all integral rows since the original presentation has
trivial abelianization, and so is unimodular. The same basis works
over $R$.

Now $t=f_1-f_0=h^{-1}(f_2-f_0)$ in additive notation, using
$h^{-1}$ for the inverse unit. Modulo constants the first
expression belongs to the sum of the first two spaces, the other
to the sum of the first and third. Thus $t$ belongs to the first
space modulo constants and $f_1$ is constant. It follows that
$f_0$ was constant on each mark. This proves the assertion.
In particular three initial symbols are necessary and sufficient
for complete separation in the family above.
