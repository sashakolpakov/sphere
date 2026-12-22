# Contracting unpaired slots after block deletions in the modular mother

Use $V_r$ for the number of torsion-free index $6r$ subgroups of
$C_2*C_3$ up to conjugacy with the return requirements in
[three crossings](three-crossings-of-each-missing-pair-in-the-modular-mother.md).
For $k=r+1$,
$$
                    V_r\le C^r\lfloor 8k/11\rfloor! .
$$
Only binary generation is needed. At a maximal deletion of $s$
whole blocks keeping the return graph connected on all its vertices,
the factorial can be taken with argument
$$
                  \min\{2s,\lfloor(4k-s)/5\rfloor\}.                  \tag{1}
$$
The first bound in this minimum was proved in the three-crossing
calculation. The second works for any such deletion, whether
maximal or not. The two lines meet at $s=4k/11$.

The direct $h/8$ estimate from the
[arbitrary-length return bound](arbitrary-length-returns-in-the-free-mother.md)
also applies to this problem before deletion, giving
$\lfloor 3k/4\rfloor!$ since the initial visit count is $6k$.
The saving in the coefficient from $3/4$ to $8/11$ is $1/44$.
The new step is to contract a forest without ever naming its pairs.

## Contracting the complement of the surviving columns

Start with the known permutation $F$ on $6k$ slots, three per end.
The unknown pairing of the $2k$ ends gives a matching $J$ of slots.
One block $B$ means the three matched edges between one pair of
ends. The graph $G$ has the $k+1$ cycles of $V=FJ$ as vertices,
with an edge per matched slot pair. Its binary incidence columns
are $a_e$. The block sums $h_B=\sum_{e\in B}a_e$ are independent.
These are exactly the hypotheses used here, with no further
restriction on $F$.

Supply the $s$ deleted blocks at cost $C_0^k s!$, using subsets
of ends, one bijection and at most six phase choices per pair.
Compute the shortened permutation $F'$ as in the
[deletion rule](three-crossings-of-each-missing-pair-in-the-modular-mother.md#recovering-the-unsupplied-blocks).
Thus $F'=V'J'$ on the surviving slots, where $J'$ pairs them
and $V'$ is the first return of $V$. The surviving graph $G_0$
is connected on all $k+1$ vertices. In particular its incidence
columns have rank $k$.

Extend the $k-s$ surviving $h_B$ to a basis of this column
space by $s$ individual edge columns from $G_0$. Their edges
form a forest $L$. No entire block lies in $L$, since that would
make its block sum redundant. Contract the forest. On vertex
vectors this sums coordinates in each contracted part. Its
kernel is precisely the span of the forest columns, by inclusion
and dimension. Therefore the surviving block sums still have
full column rank after contraction, now using only edges outside
$L$.

To carry out this change the decoder needs just a bitmap of
the slots of $L$. Let $J_L$ pair those slots and fix all others,
and let $J_*$ pair all surviving slots outside $L$, fixing the
slots of $L$. Then
$$
                   F'=(V'J_L)J_* .
$$
Each forest transposition joins two distinct cycles, since its
ends are still in different forest components when it is applied.
Consequently the cycles of $V'J_L$ are the contracted vertices.
Take the first return of **$F'$ itself** on the slots outside
$L$. It equals $V_*J_*$ there, where $V_*$ is the first return
of $V'J_L$. A contracted vertex lacking remaining slots would
just give a zero row and can be ignored. The shortened permutation
is thus known without specifying any individual edge of $L$.

## Counting after contraction

Here is the precise convention for applying the general
[flag pairing bound](arbitrary-length-returns-in-the-free-mother.md#what-the-decoder-knows).
For a known permutation $A$ of slots give every slot an incoming
and an outgoing port at its end. A known turn joins the incoming
port of $x$ to the outgoing port of $Ax$. Each hidden slot pair
$x,y$ crosses from the outgoing port of $x$ to the incoming port
of $y$, and from the outgoing port of $y$ to the incoming port
of $x$. Alternating turns and crossings gives exactly one circuit
per cycle of $AJ_*$ when $J_*$ is the slot matching. A hidden
pair of ends is one column, and its $p$ matched slot pairs give
$2p$ visits. The local port alignments, including which end
supplies each orientation, have constant cost per end. This
applies both before and after the contractions. In particular
the binary column at a pair of ends is the sum of its ordinary
incidence columns.

After contraction the $k-s$ remaining pairs of ends have
$p_B\in\{1,2,3\}$ slot pairs apiece and
$$
                  \sum_B p_B=3(k-s)-s .
$$
Use the $t/5$ option of the arbitrary-length bound, equation (2),
proved by
[splitting the hidden returns](arbitrary-length-returns-in-the-free-mother.md#splitting-hidden-return-words)
and applying the [ternary fifth bound](a-fifth-from-preserving-a-high-degree-in-the-flag-mother.md).
In a nonsingleton strong component $D$ of its selected square
basis, each matched row has at least two internal visits. Thus
the excess $t_D$ is at most $\sum_{B\in D}(2p_B-2)$. The same
inequality holds for a singleton because $2p_B\ge2$, even if
the internal row visits it only once. Summing gives
$$
               \sum_D t_D \le 4(k-s)-2s.
$$
Combining the factorials from these components and the $s!$ for
the supplied pairs costs at most
$$
                 \bigl(s+\lfloor(4k-6s)/5\rfloor\bigr)!
                   =\lfloor(4k-s)/5\rfloor! .
$$
Every surviving end retains a slot, so the recovered end pairs
also specify all deleted forest edges once the initial phase
marks are restored. This proves (1).

[Checks of the forest, the first return, the doubled ports and the bound](verify_modular_forest.py)
