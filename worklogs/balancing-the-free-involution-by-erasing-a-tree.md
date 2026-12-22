# Balancing the free involution by erasing a tree

Use the [free involution in the flag mother](one-free-involution-in-the-flag-mother.md)
with compatible $A,B,C$ on $2p$ names, $C$ a perfect matching.
Products act rightmost first. Write $a=c(A), b=c(B)$ and
$q=a+b-2>0$. With one letter on each $A$ and $B$ cycle, require
that in every group
$$
              a_i b_i=a_{Ci} b_{Ci}
                  \quad\Longrightarrow\quad
              a_i,b_i\text{ separately constant}.
$$
Independent left normalization on $a$ and right normalization
on $b$ give the equivalent pinned version. Write $M(A,B)$
for the count at the fixed pair.

**Bound.** Let $M_q^*$ denote the maximum at compatible fixed
pairs on $2q$ sites with the same cycle counts $a,b$. Then
$$
               M(A,B)\ \le\
       {2p\choose 2q}\operatorname{Cat}_{p-q}\, M_q^* .           \tag{1}
$$
Here and below assume a pass exists. The smaller system has
exactly as many equations as unpinned letters. For the entire
count at $N$ tetrahedra and $v$ vertices, we can use
$$
        q=6N+1-v,\quad a=N+2,\quad b=5N+1-v .
$$
Thus $S_{N,v}\le D^N M_q^*$ and $M_q^*\le 96q S_{4q}$.
The earlier [balancing by insertion](minimum-crossing-rank-in-the-modular-mother.md#balancing-the-input)
uses $6N+v-1$ pairs. Erasure preserves both cycle counts.

## Which matching edges to erase

Use the graph in the [noncommutative orbit calculation](free-cubic-actions-and-two-transversal-trees.md#keeping-the-entire-positive-presentation-on-the-smaller-set).
Here $e=a+b+p$ and $n=2p$. Its vertices are the orbits of
$\langle A^{-1}B,A^{-1}C\rangle$. The positive triangle group
with two letters pinned is trivial since one can eliminate the
$C$ letters by the pair equations. Thus $\nu=p-q+1$ and every
orbit has the cycle equality in that calculation. The two edges
$i,Ci$ in the graph have opposite ends, since $A^{-1}i$ belongs
to the orbit of $Ci$. Take **any** spanning tree of this graph,
using just one index of each selected matching pair.

For each tree edge discard the corresponding triangle relation.
All discarded relations follow over arbitrary groups by the
orbit cancellation. The surviving mate of such a triangle
defines its $C$ letter, which occurs nowhere else. Eliminating
these letters leaves exactly the original equations from the
$q$ matching pairs outside the tree, with exactly the same
solution sets on the original $a,b$ letters.

Take first returns $A_0,B_0$ on the $2q$ surviving sites and
restrict $C$ to $C_0$. Every individual cycle of $A,B$ survives.
Indeed the graph on $A$ letters with one edge per remaining
equation is connected by taking $b_i=1$ and varying the $a_i$
by component. The same applies to $B$. If there is a single
vertex it survives since $q>0$. These graphs also show that
each of $A_0,B_0$ is transitive together with $C_0$. The joint
orbits of $A_0,B_0$ reduce to one by taking $a_i=f(i)$ and
$b_i=f(i)^{-1}$ for any orbit-constant function on the retained
sites.

The cycle equality for $A_0,B_0$ follows by edge deletion on
the two cycle lists as in the [first-return argument](free-cubic-actions-and-two-transversal-trees.md#retaining-exactly-one-fewer-triple-than-there-are-cycles).
For $A_0,C_0$ remove the tree transpositions from $C$ on the
full set, obtaining $\bar C_0$, equal to $C_0$ on retained
sites and the identity elsewhere. Then
$$
       c(A\bar C_0)=c(A_0 C_0)\ \ge\ c(AC)-(p-q)=q+2-a .
$$
The first equality is by first return because every $A$ cycle
survives. The opposite inequality follows from transitivity,
so $(A_0,C_0)$ is compatible, and likewise for $B_0$.

## Recovering all missing partners

Supply the retained subset. At fixed $C_0$, putting back the
$p-q$ transpositions increases $c(A\bar C_0)$ by exactly $p-q$.
Therefore **every ordering** of them splits a cycle at every
step. In the original cycles of $A\bar C_0$ the missing pairs
have both ends in the same cycle, and no two interlace, as is
seen by putting these two first. Read the omitted sites in
these cyclic orders with deterministic starts and concatenate
the lists. Every possible completion is a noncrossing matching
of that list, giving (1). Thus no factorial for pairing the erased
endpoints is needed. The sphere inequalities now follow from
the free-involution comparison.

[Checks of erasing the pairs, first returns and noncrossing recovery](verify_involution_tree_erasure.py).
