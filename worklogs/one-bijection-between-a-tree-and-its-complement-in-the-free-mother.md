# One bijection between a tree and its complement in the free mother

Work in the [free mother $F_3$](a-single-strict-matching-in-the-free-mother.md)
on $2m$ names with arrows $I,P,R,Q$, products rightmost first.
Fix only $P,R$, transitive together, with
$$
              c(P)+c(R)=m+2,\qquad c(RP^{-1})=m .
$$
Take $D=RP^{-1}$. On the $m$ cycles of $D$ use the $2m$ directed
edges
$$
           i:[i]_D\longrightarrow[Pi]_D=[Ri]_D .
$$
The graph is connected. Choose a spanning tree $T$, and choose
two distinct edges $a,b$ outside $T$. **All of this is fixed.**

In the free group on $z_t$ for $t\in T$, write $w_i$ for the word
along the unique tree path between the endpoints of edge $i$,
using the given direction and inverting on reverse steps. In
particular $w_t=z_t$, and a loop gives the empty word. There
are $m-1$ free letters.

Allow only a bijection
$$
    f:T\longrightarrow \{1,\ldots,2m\}\setminus(T\cup\{a,b\}).
$$
Define $Q$ by pairing $t$ with $f(t)$ and $a$ with $b$.
The two tests on $f$ are
$$
 \begin{split}
        c(PQ)+c(RQ)&\ge m+2,\\
        \langle z_t\ (t\in T)\mid z_t=w_{f(t)}^{-1}\ (t\in T)\rangle
                       &=1.                                       \tag{1}
 \end{split}
$$
In particular the path list is known in advance, with **no**
equation on the two exceptional edges. The second test sets
a free endomorphism equal to the identity in the quotient.

Let $B_m$ be the maximum number of passing bijections at any
single choice of the fixed data. Then
$$
    B_m\le96m\,S_{4m},\qquad
    \sup_m\frac{\log(1+B_m)}m=\infty
       \quad\Longleftrightarrow\quad
    \sup_N\frac{\log(1+S_N)}N=\infty.                               \tag{2}
$$
The comparison works without a test on proper subsets of $Q$.

## A group substitution and one missing equation

For any connected plane pair $U,V$ on $n$ names, put $L=VU^{-1}$.
Give one letter $x_i$ to each name, and impose the positive
products along the cycles of $U,V$. Even with **any one** of
those products omitted, the group is free on $c(L)-1$ letters.
Indeed use one potential $g$ per $L$ cycle with one pinned to
the identity and put
$$
                   x_i=g_{[i]}^{-1}g_{[Ui]} .
$$
The products telescope since $[Ui]=[Vi]$. The graph of these
edges is connected since traversing them implements both $U,V$
on the classes. Choose any spanning tree in it. Its edge values
and the potentials determine each other over arbitrary groups.

In the bipartite graph on the $U,V$ cycles with edge $i$,
the edges outside that tree also form a tree. They number
$n-c(L)+1=c(U)+c(V)-1$. If disconnected, some nontrivial
cut is supported on the first tree. But each cut is a binary
sum of closed walks there, impossible for a nonempty subset
of a tree. Root this second tree at the omitted product or
any product. Its leaves successively determine all other
$x_i$, each occurring once at the leaf. The potential solution
gives the same values by uniqueness, proving the substitution
and the redundancy assertion.

Apply this with $P,R$. For their positive presentation together
with the $Q$ words, the extra equations are $w_i w_{Qi}=1$.
Thus (1) implies the full positive presentation is trivial.
Eliminate one letter per pair. On the remaining $m$ letters
the exponent rows from $P$ and $R$ are the two vertex-edge
incidence matrices with one edge per pair. If the respective
graphs have $\alpha,\beta$ connected components the combined
rank is at most $m+2-\alpha-\beta$. Hence both are connected.
The two permutation Euler inequalities give
$$
         c(PQ)\le m+2-c(P),\qquad c(RQ)\le m+2-c(R).
$$
By (1) both are equalities. Thus $P,Q$ and $R,Q$ are connected
plane pairs, and the same substitution for $P,Q$ shows that
any one $Q$ word is redundant. In particular, once all three
pairs are connected plane, (1) uses the full group even in
the reverse direction.

For clarity about the transfer, the positive test and the total
cycle equality are exactly the two ingredients in the
[first matching comparison](a-single-strict-matching-in-the-free-mother.md#two-choices-of-the-moving-matching)
used to bound the named count by $96m S_{4m}$. That argument
does not use the inequalities on proper subsets. Indeed the
other coefficient pair $PQ,RQ$ is connected since an orbit
function $h$ gives the binary solution $h_i+h_{Qi}$ to all
three lists by $h_{Pi}=h_{Ri}=h_{Qi}$, hence $h$ is constant.
Its cycle equality follows by the count and the unchanged $D$.

## Every passing matching has the required tree

Take a matching passing the connected strict test in the
[connected reduction](connecting-both-projections-of-a-strict-matching.md).
Here $c(P)+c(R)=m+2$, and we just proved that any one prescribed
pair equation may be omitted. Choose it as $a,b$.

Write $\partial_i$ for target minus source in the directed
graph on $D$ cycles, dropping a single vertex coordinate.
The abelianization in potential variables is presented by
the square matrix of columns
$$
                        \partial_i+\partial_{Qi}
$$
for the $m-1$ remaining pairs. Its determinant is a unit.
Expanding each sum, a nonzero summand must choose one edge
per pair forming a spanning tree $T$, by the incidence determinant
criterion. In fact the number of such trees is odd. The unused
edges form the complementary tree on the $P,R$ cycles by the
previous argument. Removing $a,b$ from that second tree leaves
three components.

Now $Q$ is exactly a bijection of the indicated sets. For fixed
$P,R$ specifying $T,a,b$ costs at most $2^{2m}(2m)^2$ choices.
The bound on the connected strict maximum by this factor times
$B_m$, together with the [strict reduction](a-single-strict-matching-in-the-free-mother.md)
and the reverse comparison above, proves (2).

## A case with no noncommuting calculation

Let $N_f$ have as column $t$ the signed incidence vector of
the word $w_{f(t)}$ in the tree alphabet. Direct an arrow
$t\to s$ when that path uses $s$. The determinant just proved
to be a unit becomes, up to sign, $\det(I+N_f)$. Every principal
minor of $N_f$ is $0$ or $\pm1$. In fact for a set $J$ of columns
it is the signed determinant ratio for exchanging the tree edges
in $J$ for their mates. This follows by writing all incidence
columns in the basis of tree columns.

Consequently the chosen tree is the **unique** tree taking one
edge from each of the nonexceptional pairs if and only if this
directed graph is acyclic. Any nonzero nonempty principal minor
gives a cycle. Conversely the vertices of a shortest directed
cycle give a nonzero principal minor, since any further arrow
between those vertices would give a shorter cycle. A loop counts
as a cycle of length one.

When the graph is acyclic, start with its sinks and successively
substitute. This kills every letter over every group, so **only
the cycle inequality in (1) remains**. In general the same
substitutions apply to every vertex outside the part from which
a directed cycle can be reached. The count in (2) includes the
case of many trees and signed cancellations.

[Checks on the tree paths, omitted equations and exchange minors](verify_tree_return_bijection.py)
