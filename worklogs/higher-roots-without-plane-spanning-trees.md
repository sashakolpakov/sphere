# A passing higher root without a plane choice of returns

Use the [higher roots](higher-permutation-roots-in-the-commuting-mother.md)
on ten sites with
$$
 X=(0\,1\,2\,3\,4\,5\,6\,7\,8\,9),\quad d=5,\quad
 Y=(0\,1)(2\,3)(4\,7)(5\,8)(6\,9).
$$
Thus $W=X^5$ is the half-turn, with classes numbered modulo five.
The mixed permutations are
$$
 \begin{aligned}
 P&=(0\,5\,2\,7\,8\,9)(1\,4)(3\,6),\\
 Q&=(0)(1\,3\,7\,5\,9)(2)(4\,8\,6).
 \end{aligned}
$$
They are jointly transitive with cycle sum $3+4+5=12$ including $W$.

## Nonabelian pass

Inactivate $(6\,9)$. On each other cycle use power zero. Write
$r_i=h_i h_{i-1}h_{i-2}h_{i-3}h_{i-4}$, with subscripts modulo ten.
On an active pair $(i,j)$ the relations are
$$
            h_j=h_i^{-1},\qquad r_j=h_i^{-1}r_i h_i .
$$
For the adjacent pairs $(i,i+1)$ these give $h_{i-4}=h_{i+1}$
by cancelling the common prefix of the two products in the
second equation. In particular $h_6=h_1$ and $h_8=h_3$.

Put $a=h_3$, $b=h_7$. The inverse pairs give
$h_5=h_2=a^{-1}$ and $h_4=b^{-1}$. The inactive relation $r_6=1$
now gives $h_6=ba$, hence $h_1=ba$ and $h_0=(ba)^{-1}$. Directly
$$
                  r_4=b^{-1},\quad r_7=ba,\quad
                  r_5=1,\quad r_8=ab.
$$
The two remaining transports say $ba=b^{-1}$ and $ab=1$,
so $a=b=1$. The last unused equation $r_9=1$ gives $h_9=1$.
Thus the original presentation is trivial over arbitrary groups.

## Every basis fails the rotation test

Even allowing every $Y$ row, any basis on the $W$ letters modulo
the reverse $X$ product has four rows. Every four of the five
rows form an integral basis. Indeed, on the five $W$ letters the
five pairs are the edges of a five-cycle. Deleting one leaves
a path imposing alternating values in additive notation. The
remaining $X$ row, the sum of all five letters, sets that common
parameter to zero with coefficient $\pm1$.

Let $A$ be the union of any four pairs, $T$ the first return of $X$
on $A$. In this cyclic order the three pairs $(4\,7),(5\,8),(6\,9)$
are mutually crossing, and at least two survive. The remaining
pairs do not cross anything. In fact $c(T Y_A)=3$ for every
choice. Applying two crossing transpositions first splits the
single cycle then joins the two parts. Of the last two
transpositions at least one is an adjacent pair. Apply the other
first, splitting the resulting cycle. The adjacent pair is still
on one cycle, since its two sites were not switched and they
are consecutive in the original order. It therefore splits again.
Consequently $c(T)+c(Y_A)+c(T Y_A)=1+4+3=8$, two short of ten.

## Allowing any spanning tree still fails

In the full directed graph on $W$ classes edge $j$ goes from
$[Q^{-1}j]$ to $[j]$. Read the incoming then outgoing ends at
each site in the cyclic $X$ order, using the single $X$ cycle
as rotation. There is no spanning tree of the directed graph,
ignoring directions, whose induced chord diagram is noncrossing.

Indeed edges 0 and 2 are loops. Here are all the other edges.
For the final column the incoming end at $j$ is in slot $2j$
and the outgoing end there in slot $2j+1$.
$$
\begin{array}{c|c|c}
 j&\text{class endpoints}&\text{slots in increasing order}\\ \hline
 1&(4,1)&(2,19)\\
 3&(1,3)&(3,6)\\
 4&(1,4)&(8,13)\\
 5&(2,0)&(10,15)\\
 6&(3,1)&(12,17)\\
 7&(3,2)&(7,14)\\
 8&(4,3)&(9,16)\\
 9&(0,4)&(11,18)
\end{array}
$$
The last six edges are in three pairs $\{4,7\},\{5,8\},\{6,9\}$.
Each two edges in distinct pairs cross. A noncrossing tree would
therefore have to take 1 and 3 and both edges in one pair. The
first pair duplicates edge 1 in the underlying graph, the last
duplicates edge 3, and the middle gives the cycle on edges
$1,3,8$. None is a tree.

[Exact group and rotation checks](verify_first_return_example.py)

## A linear obstruction in connected passes

Take $m$ copies indexed cyclically, with site $i$ in copy $j$ denoted
$i_j$. Keep all $X$ arrows. Change just $Y(6_j)=9_{j+1}$, so the
merged $Y$ cycle through the sites numbered 6 and 9 remains inactive.
All other $Y$ cycles retain their status. The group remains trivial
because all inactive relations just require the corresponding $r$
values to be one. The altered $Q$ arrows $5_j\to9_{j+1}$ merge the
$m$ copies of the old cycle through 5. The altered $P$ arrows
$9_{j+1}\to0_j$ merge the $m$ copies of the old cycle through 9.
The new pair is therefore transitive, with $p=2m+1$, $q=3m+1$,
$w=5m$, as required.

Every basis has $4m$ rows among the $4m+1$ available, so at least
$m-1$ copies keep both $(4\,7)$ and $(5\,8)$. These are two crossing
chords in the corresponding first-return cycle of $X$. In the
bipartite rotation system of $T$ and $Y_A$ they are two bivalent
vertices joining the ends of these chords. Their restriction
already contributes two to the deficit in the rotation inequality
per copy.

In the directed graph on $W$ classes the only changed edges are
$9_{j+1}$, now from class 0 of copy $j$ to class 4 of copy
$j+1$. A spanning tree needs $5m-1$ edges altogether and can use
at most $m$ of these. Its restriction to each copy is a forest
with at most four unchanged edges. Thus in at least $m-1$ copies
it contains an entire local spanning tree. Each such tree contains
two crossing chords at that copy's $X$ vertex, by the table above.

In either case adding back all remaining edges cannot decrease
the total deficit in the rotation inequalities. Indeed the total
is $2o-v+e-f$ with $o,v,e,f$ the numbers of components, vertices,
edges and face circuits. We may first insert all missing vertices
as isolated, each with a single empty circuit. An edge joining
distinct components merges two circuits. An edge within a component
changes the circuit count by $\pm1$. Thus the total deficit is
always at least $2(m-1)$ for both methods of selection. This
lower bound applies even though the group test passes at every $m$.
