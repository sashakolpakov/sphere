# Minimum crossing rank already carries the unrestricted count

In the [two interval orders](two-systems-of-interval-words-in-the-modular-mother.md)
write $s(P),s(Q)$ for the binary ranks of the individual red-by-blue
crossing matrices. A pass requires $s(P)+s(Q)\ge g$ since their
difference has rank $g$.

Let $B_g$ count simultaneous classes passing the interval words
with the following extra property. Index the red and blue pairs by
the same set of $g$ indices, and at each index name their ends
$\{i,j\}$ and $\{\alpha,\beta\}$ respectively. Require these
**consecutive** triples, allowing either choice independently at
each index.

| Type | In $P$ | In $Q$ |
|---|---|---|
| $D$ | $j,\beta,i$ | $\alpha,\beta,i$ |
| $A$ | $\alpha,\beta,i$ | $j,\beta,i$ |

The indexing and names need only exist. Every such class has
$s(P)+s(Q)=g$. In fact with type $D$ first the two crossing matrices
have forms
$$
            \begin{pmatrix}I&0\\ L&0\end{pmatrix},
            \qquad
            \begin{pmatrix}0&R\\0&I\end{pmatrix}.
$$
Each active red pair surrounds just its own $\beta$ in the displayed
triple. Each inactive blue pair has adjacent ends. In particular
every interval equation equates the empty word on one side to
a word containing its own red letter once and otherwise using only
the opposite type.

For inputs of size $N$ with $V$ vertices the count satisfies
$$
          S_{N,V}\le C^N B_{6N+V-1} .                           \tag{1}
$$
One can even require exactly $5N-1$ indices of type $D$ and $N+V$
of type $A$. Conversely $B_g\le E_g$ with $E_g$ the full interval
count. By the [modular realization](four-mark-sheet-actions-in-the-modular-mother.md)
$E_g\le 2^{16g}\,96\cdot24(768g)S_{768g}$. Thus unbounded
$\log(1+B_g)/g$ is equivalent to the desired superexponential growth.
All products of permutations act rightmost first.

## Balancing the input

On $2m$ sites take permutations $A,D$ and a perfect matching $X$.
Every pair $(U,W)$ among these three is compatible, meaning
$$
       \langle U,W\rangle\text{ transitive},\qquad
       c(U)+c(W)+c(UW^{-1})=2m+2 .
$$
Use group values $u_i,v_i$ constant on the $A,D$ cycles respectively,
one of each normalized to 1. The test is that the equations
$$
             u_i^{-1}u_{Xi}=v_i^{-1}v_{Xi}                       \tag{2}
$$
force all values to 1 in every group. Call this input balanced
if $c(A)+c(D)=m+2$.

Start with the [free-involution transfer](one-free-involution-in-the-flag-mother.md)
at $m=6N,\ c(A)=N+2,\ c(D)=5N+1-V$. Here $A,D$ are noncrossing
prefixes of a common full order. The excess $m+2-c(A)-c(D)$ is
$V-1$. Whenever it is positive the
[redundancy calculation](two-full-orders-and-three-involutions-in-the-modular-mother.md#a-redundant-equation-across-two-orbits)
gives more than one orbit of $AX,DX$. Some edge $i,Xi$ crosses
orbits, since adjoining $X$ gives a transitive action. Its equation
is redundant in every group.

Use the second [insertion](two-full-orders-and-three-involutions-in-the-modular-mother.md#joining-cycles-of-q-while-retaining-the-old-matching)
there, regardless of the cycles of the auxiliary full order times $X$.
Replace $i$ by $x,i,x'$ in the common order, pairing $x,x'$.
In $A$ keep $i,x'$ in the old cycle and isolate $x$. In $D$ replace
$i$ by $x'$ in its old cycle and add the cycle $(x,i)$. The two
new potentials solve the two affected equations uniquely since
the old equation follows from all the others. The matching graphs
gain a leaf and a subdivision respectively, retaining compatibility.
The two rotations are still noncrossing prefixes. Their joint
transitivity follows from the potential test by taking equal values
constant per orbit, then normalizing each system separately on the
left. Thus the two rotations are compatible by the cycle inequality
and triangle inequality through the common full order. No cycle
becomes empty, even when $i$ was alone. Each insertion increases $m$
and both cycle counts by one. After $V-1$ insertions the data are
balanced with
$$
         m=6N+V-1,\qquad c(A)=N+V+1,\qquad c(D)=5N .
$$
The remaining construction works on any balanced input passing (2).

## Two complementary trees

On the $A$ cycles form a graph with an edge for each pair $i,Xi$
between their two cycles, allowing loops. Do the same on the $D$
cycles. The binary matrix of (2) is the juxtaposition of the two
incidence matrices, with one potential column deleted on each side.
It is square by balance and nonsingular by the test in the group
of order two. Expand its determinant along the first $c(A)-1$
columns. A nonzero term partitions the edges into a spanning tree
$T_A$ of the first graph and a spanning tree $T_D$ of the second.
Indeed the corresponding two incidence minors are nonsingular
exactly for such trees. Type is membership in the indicated tree.

## The two full orders

For each red edge $\{i,j\}$ of $X$ choose one end $i$. Add a
blue pair $\{\alpha,\beta\}$ private to this edge. For type $D$
make the following replacements in the two cyclic lists.

* In $A$ replace $i$ by $\alpha,i,\beta$.
* In $D$ replace $i$ by $\alpha,i$ and give $\beta$ a singleton cycle.

For type $A$ exchange the roles of the two lists. All replacements
are disjoint, including at consecutive old sites. Denote the final
rotations by $A',D'$. Extend $X$ to fix all blue marks and let $Y$
exchange the blue partners and fix the red marks. Put
$$
       C=XY,\qquad P=A'C,\qquad Q=D'C .
$$
This gives the asserted triples. For example in type $D$ we have
$Pj=\beta,\ P\beta=i,\ Q\alpha=\beta,\ Q\beta=i$.

Consider $A'Y$. At each type $D$ index the blue switch detaches
$(i,\beta)$, leaving $\alpha$ at the old position of $i$. At type
$A$ the switch inserts $\alpha,\beta$ immediately before $i$ in
the old cycle. Thus $A'Y$ has the old vertices and one new leaf
vertex per edge outside $T_A$. On these vertices the red pairs give
a tree. The edges of $T_A$ still connect all old vertices, and each
other edge joins its detached end to an old vertex. Switching the
red pairs therefore gives a full $P$. The same argument gives a
full $Q$.

There are $m+1$ cycles of $PX=A'Y$. Also $PY=A'X$ has the old
$AX$ cycles with auxiliary marks inserted, plus $|T_A|$ singleton
cycles. By compatibility its cycle count is
$(m+2-c(A))+(c(A)-1)=m+1$. These two equalities say precisely that
each colour separately is noncrossing in $P$. The same holds in $Q$.

Initially $c(A^{-1}D)=m$ by compatibility and balance. Each
replacement adds one fixed point $\alpha$ of the relative
permutation. The other new mark $\beta$ is inserted into the old
relative cycle just before $i$ in type $D$, just after $i$ in type
$A$. This follows by applying the two new rotations to the three
local marks, and works by successive replacements even on old
fixed points. Thus
$$
                c(P^{-1}Q)=c((A')^{-1}D')=2m .
$$

## The ordered group equations

Give opposite red ends inverse letters $a_i,a_{Xi}$. Integrate
these arbitrary labels on the tree of $A'Y$ cycles, choosing one
root value 1. There are unique potentials $p$ constant on those
cycles with $a_i=p_i^{-1}p_{Xi}$. The increment $p_i^{-1}p_{Pi}$
is $a_i$ at red marks and 1 at blue marks since $P=(A'Y)X$.
Likewise obtain potentials $q$ for $D'Y$ from the same red letters.
Consequently
$$
       W_P(\alpha,\beta)=p_\alpha^{-1}p_\beta,\qquad
       W_Q(\alpha,\beta)=q_\alpha^{-1}q_\beta .
$$
For a type $D$ edge the second product is empty. The equation
identifies the detached $p$ vertex with the old vertex of $i$.
For type $A$ it does the same for $q$. Thus the red letters
satisfying the interval words are precisely the common differences
in (2). The two constructions are inverse after normalization,
without commuting any labels. In particular the interval test passes.

## Reading the input

From the two full orders and their coloured pairs recover $A'=PC$
and $D'=QC$. Restrict their cycles to the red marks, skipping blue
marks and dropping empty cycles. These are exactly the balanced
$A,D$, and the red pairing is the balanced $X$. This does not
require knowing the tree choices. To reverse the balancing steps
record the set of original red sites, in at most $2^{2m}$ ways.
There is one correction to make before restricting $D$, since $x'$
took over the old position of $i$ at a balancing step.

In fact the steps always select distinct original pairs. Write
$F=AX,\ H=DX$ before a step. In $F$ we insert $x',x$ immediately
after $Xi$. In $H$ we insert $x$ after $Xi$ and $x'$ before $i$
(in that order if it is the same gap). Thus no old joint orbit
splits. The pair just selected and the pair just created all lie
in a single new joint orbit, since $x'$ shares an $F$ cycle with
$Xi$ and an $H$ cycle with $i$. Neither pair can ever be selected
again.

On each new pair the $A$ singleton identifies $x$. Its $D$ partner
in the two-cycle is precisely the old $i$. In $D$ alone interchange
the names of $i$ and $x'$ for each such pair. These exchanges are
disjoint and restore the old names on their original cycles. Now
restriction of all three permutations recovers the input without
a schedule. To put back the names for a fixed maximizing pair of initial rotations
costs at most $12N$ choices by joint transitivity. Since $V\le 4N$,
these factors and the exponential reading loss of the free-involution
transfer give (1).

[Tree selection, triples, relative cycles and ordered words](verify_minimum_crossing_rank.py)
