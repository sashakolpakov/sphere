# Diagonal swaps and bridge paths in the four-return mother

Use the [four-return test](two-hamilton-cycles-in-the-four-return-mother.md)
without either polygon condition. Start with a passing action on $2m$
sites, with matchings $X,Y$ and
$$
                   D=AY,\qquad P=AX,\qquad Q=DX .
$$
Pick $s,t$ on one $A$ cycle and one $Q$ cycle, on distinct $D$ cycles
and distinct $P$ cycles. Left multiply all four permutations by
$W=(s\ t)$, writing primes for the results. The $A,Q$ cycles split
and the $D,P$ cycles merge. Each of the four comparison pairs remains
transitive. Indeed one new permutation in each pair connects $s,t$,
so every new orbit is closed under $W$ and hence under the old pair.
Every comparison cycle sum stays equal to $m+2$.

Let $S$ be the $A'$ cycle through $s$, the old $A$ interval from $s$
up to but excluding $t$. The group to test uses potentials $a_i$ on
$A'$ cycles and $b_i$ on $D'$ cycles with
$$
               a_i^{-1}a_{Xi}=b_i^{-1}b_{Xi}                     \tag{1}
$$
for each $X$ pair. Set one potential of each kind to one. The
[potential substitution](two-hamilton-cycles-in-the-four-return-mother.md#from-first-returns-to-the-three-tests)
is $z_i=b_i a_i^{-1}$. The two roots can be chosen independently
by common left multiplication in each family. The opposite diagonal
is covered by interchanging $A,D$ and hence $P,Q$ in the test.

## Integral projection

Orient each $X$ pair once. For a permutation $L$ let $V_L$ consist
of gradients $\partial f=(f_{Xi}-f_i)_i$ of integer functions
constant on the cycles of $L$, using the chosen tails $i$.
The old presentation (1) has $m$ unpinned potentials in total.
Its abelianization vanishes, so its square gradient matrix is
unimodular. In particular
$$
               \mathbb Z^m=V_A\oplus V_D .
$$
Project $\partial\mathbf1_S$ onto $V_D$ along $V_A$, writing the
result as $\partial h$ with $h$ constant on $D$ cycles. Put
$$
                             d=h_t-h_s .
$$
The new group has cyclic abelianization of order $|d|$, where
zero denotes the infinite cyclic group. Thus passage requires
$|d|=1$.

Indeed $V_{A'}=V_A+\mathbb Z\,\partial\mathbf1_S$, and $V_{D'}$
is the kernel in $V_D$ of the surjective functional
$\partial h\mapsto h_t-h_s$. The difference is well-defined by
connectivity of $(D,X)$. Quotienting the old direct sum by these
two new lattices gives $\mathbb Z/d\mathbb Z$. This computes
the cokernel of the transpose of the relation matrix, which has
the same Smith factors as the matrix.

## A sufficient test over arbitrary groups

Form the graph with vertices the old $D$ cycles and edges the $X$
pairs. Let $E$ be the pairs with one end in $S$ and the other outside.
Suppose **every edge of $E$ is a bridge in this graph**. Delete $E$
and contract each remaining component to one vertex. The edges of
$E$ give a tree, oriented from their ends in $S$ to their other ends.
Let $k$ count edges traversed forward minus edges traversed backward on
its path from the component of $s$ to that of $t$.

**The full new group is $\langle u\mid u^k=1\rangle$.** In particular
$|k|=1$ suffices, and $d=-k$ because $\partial\mathbf1_S$ itself
is a $D$ gradient with increment $-1$ on each oriented tree edge.

To prove this, normalize $a_t=b_s=1$. Regard $b$ as a potential on
the old $D$ vertices with the extra equality $b_t=b_s$. Temporarily
forget that equality and replace the value of $a$ on $S$ by $a_t$.
This merges the two pieces into the old $A$ cycle. All equations off
$E$ still hold, including any whose two ends lie in $S$. On each
component after deletion multiply all $b$ potentials on the left by
one common multiplier. Starting with multiplier one at the root
component of $s$, solve one equation (1) for each successive
multiplier. Each edge to a fresh component involves its multiplier
just once. The resulting assignment solves the old presentation.

Old passage forces all the modified potentials to be one. Therefore
the original $a$ values off $S$ were one and the original $b$ values
were constant within each component. Write $u$ for the remaining $a$
value on $S$. The $b$ increments on the oriented tree edges are
$u^{-1}$. Restoring $b_t=b_s$ gives $u^{-k}=1$. Conversely these tree
values solve (1) for every $u$ satisfying the relation. The two
substitutions are inverse.

## All cyclic orders occur

On $\mathbb Z/(2m)$ take
$$
          A i=i+1,\qquad X i=1-i,\qquad Y i=-1-i .
$$
Then $D i=-i$, $P i=2-i$ and $Q i=i-1$. All four comparison pairs
are transitive and have the required counts. The $D$ graph is the
path with vertices $\{j,-j\}$ for $0\le j\le m$, whose edge from
$j-1$ to $j$ has ends $1-j,j$. The original action passes by (1)
since $A$ is full and the path is connected. Also $X,Y$ are
transitive together.

For $m\ge3$ choose $s=0,t=m$. The first and last path edges do not
cross $S=\{0,\ldots,m-1\}$, and all $m-2$ interior edges cross it
backward. This gives $k=-(m-2)$, realizing every finite cyclic
group. For $m=2$ take $s=0,t=3$. The single edge crossing $S$
is off the path from $s$ to $t$, giving $k=0$.

## Several simultaneous splits

The same argument applies when new $A'$ cycles refine $A$ cycles,
new $D'$ cycles coarsen $D$ cycles, and the four comparison tests
still hold. Choose one base piece in each old $A$ cycle. Give it
the letter one and give every other piece a separate letter.
Take for $E$ the $X$ pairs with endpoints in different $A'$ cycles
and at least one endpoint in a nonbase piece. If all are bridges of
the old $D$ graph, (1) has the following exact reduced presentation.

Use the nonbase letters. Label each oriented tree edge from $i$ to
$Xi$ by $a_i^{-1}a_{Xi}$, with the inverse on reversal. For each
$D'$ cycle choose one old $D$ vertex in it and set the tree path
word from there to each of its other old vertices to one.
Indeed resetting each piece to its old cycle's base value leaves
every equation off $E$ intact. The same multipliers recover an
old solution and force all base values to agree. Integrating the
edge words from a root now gives precisely the stated relations.

[Checks of the projection, path signs and cyclic presentations](verify_diagonal_bridge_paths.py)
