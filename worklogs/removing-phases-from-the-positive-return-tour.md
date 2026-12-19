# Which positive returns can be removed together?

Use the [free subgroup of the flag mother](compressing-positive-returns-on-a-tree-in-the-flag-mother.md).
The input is a cyclic list $P_i$ on $n$ names. Its consecutive
differences $P_i^{-1}P_{i+1}$ act transitively together and their
transposition lengths sum to $2n-2$. Write $c_i=c(P_i)$ for
cycle count. Suppose the positive words around all cycles of all
$P_i$ have binary rank $n$, a necessary condition for the
stabilizer quotient to be trivial.

Keep a nonempty set $J$ of phases. For each arc $I$ from a retained
phase $a$ to the next retained phase $b$, including both endpoints,
write
$$
 \begin{aligned}
 h_I&=\#\text{ joint orbits of all the }P_i\text{ on the arc},\\
 o_I&=\#\text{ joint orbits of }P_a,P_b,\\
 w_I&=\sum_{i\to i+1\text{ in the arc}} |P_i^{-1}P_{i+1}|,\qquad
 d_I=|P_a^{-1}P_b|,\\
 2g_I&=d_I-c_a-c_b+2o_I.
 \end{aligned}
$$
For one retained phase take the arc around the whole list.
The number $g_I$ is nonnegative by the two-permutation cycle
inequality on each orbit, with $|U|=n-c(U)$.

The exact binary rank on the surviving names and words is
$$
            r(J)=1+\sum_{j\in J}c_j-\sum_I h_I.                \tag{1}
$$
In particular the following are equivalent.

* The differences of successive retained permutations still act
  transitively together, and $r(J)=n$.
* Every arc satisfies $w_I=d_I$ and $g_I=0$.

**Under these conditions the retained words give the exact same
normal subgroup of the free group on the names.** No renaming
or change of generators is needed. Any arc can then be replaced
by any other shortest transposition path with the same endpoints,
retaining as many or as few of its intermediate phases as desired.

## Dependencies of the cycle vectors

Let $S_i$ be the binary functions constant on cycles of $P_i$.
These are precisely the spans of its positive word rows, each
with its own cycle basis. At every transition take
$T_i=S_i\cap S_{i+1}$. Map the direct sum of the $T_i$ to the
direct sum of the $S_i$ by sending the element on an edge to
both endpoints and adding. Its kernel consists of a single
common function, constant by transitivity. Its image lies in
the kernel of summation of the $S_i$ into the site space.

If $g_i$ denotes the two-permutation defect $g_I$ for the single
step $i\to i+1$, then
$$
 \operatorname{rank}\Big(\sum_i S_i\Big)
 \le 1+\sum_i c_i-\sum_i\dim T_i
 =n-\sum_i g_i .
$$
Here the last equality uses the total length $2n-2$.
Full rank therefore forces every defect zero and, crucially,
**every dependence comes from the displayed edge map**.

To have a dependence supported on $J$, its edge functions must
agree across every deleted phase. They are exactly one function
per arc, constant on all joint orbits along it. The kernel is
still one-dimensional. Subtracting the resulting dependence
dimension from the number of retained cycles proves (1).

## The shortcut test

If the differences on $J$ act transitively, their total length is
at least $2n-2$. Indeed factor each difference minimally within its
cycles. The transpositions have connected support graph and product
one. At least $n-1$ must join cycles, since each first join of
support components joins cycles, and as many must split. By the
triangle inequality their total length cannot exceed the old total.
Thus every arc is shortest. Conversely, for a shortest arc every
transposition of such a factorization acts inside a cycle of
$P_a^{-1}P_b$. The product has length equal to the number of
transpositions, so they only join and can never undo a join.
Consequently every old difference on the arc acts inside a cycle
of the new one. Thus shortening all these arcs preserves
transitivity. It also gives $h_I=o_I$, since every intermediate
permutation is $P_a$ times such a cycle-preserving permutation.
Now (1) says $n-r(J)=\sum_I g_I$, proving the equivalence.


## Products over arbitrary groups

Fix a shortest arc with endpoints $P,Q$ and $g_I=0$. Put
$Y=QP^{-1}$. Give every name $i$ a directed edge from its
$Y$ cycle $[i]$ to $[Pi]=[Qi]$. The graph has $o_I$ connected
components. The $P$ words and the $Q$ words are closed walks.

An assignment to the letters satisfying these two lists must
have the form
$$
                         x_i=u_{[i]}^{-1}u_{[Pi]}.             \tag{2}
$$
Here is a tree proof. On each component choose a spanning tree
and use changes of vertex potentials to make its edge values
one. Join a $P$ cycle to a $Q$ cycle by an edge for every name
they share. This second graph is connected on each component.
Deleting the names used in the first tree leaves it connected.
Indeed a nonempty cut contained in those names would be the
binary sum of the closed walks on one side of the cut, and
a tree contains no nonempty even subgraph. Since
$c(P)+c(Q)+c(Y)=n+2o_I$, the remaining second graph is a
tree in each component. Each leaf word makes its last edge
value one. Eliminate successively to prove (2).

For every intermediate $R$, the permutation $RP^{-1}$
preserves each $Y$ cycle by length additivity and conjugation
by $P$. Thus $[Ri]=[Pi]$ and (2) telescopes around each
$R$ cycle. This works in the presented group of the two
endpoints, so all deleted relators already belong to the
normal closure of their words. The same argument works for
any shortest replacement.

## A counting consequence

Fix a list $V_i$ with the transitive differences and total
length above, and vary $\sigma$ in $P_i=V_i\sigma$.
There is no charge for naming all the original phases in the
output. Fix $J$ passing the shortcut test. The recovered tuple
on $J$ determines $\sigma$ up to at most $n$ choices, since
the left differences on $J$ are known and transitive together.
For at least three retained phases take the tree from the
[weighted estimate](entropy-cost-of-a-minimal-positive-tour.md).
For two, duplicate one adjacent phase. For $n>1$ let
$$
         B=n+2\sum_{I:d_I>0}d_I\log_2((2n-2)/d_I).
$$
For this $J$ the site count $M\le B$ is independent of $\sigma$.
If $F$ passing permutations with trivial quotient admit such
shortcuts of cost $B\le b$, possibly with different retained
sets, then for **some** $M\le b$,
$$
                        S_{2M}\ge\frac{F}{2^k\,48n\,4^M}
$$
where $k$ is the original number of phases. Use the most frequent
choice of $J$ and apply the tree decoder. One may first remove
adjacent repetitions of the fixed list so $k\le 2n-2$.
In particular one can start with elementary transposition steps,
test only the endpoint pairs of proposed batches, and retain a
family with unbounded logarithmic rate if $\log F/b$ is unbounded.
The group test is still required on the original family.

[Binary rank, dependence dimensions and shortest-path checks](verify_return_tour_deletions.py)
