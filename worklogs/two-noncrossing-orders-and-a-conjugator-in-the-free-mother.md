# Two noncrossing orders and a conjugator in the free mother

Fix a full order $U=(0,\ldots,n-1)$ on the sites. Write
$|p|=n-c(p)$ and say that $p$ is noncrossing in $U$ when
$|p|+|U p^{-1}|=n-1$. We use rightmost-first composition.

Choose two permutations $X,S$ noncrossing in this **same** order,
with $g$ cycles each, such that $\langle X,S\rangle$ is transitive.
Put
$$
                   F=S X^{-1},\qquad r=n+1-2g .
$$
The cycles of $F$ are known before choosing the conjugator and
there are exactly $r+1$ of them.

Vary a permutation $V$ with
$$
                   V S V^{-1}=X,\qquad c(V)=g .                 \tag{1}
$$
This means matching cycles of $S$ to cycles of $X$ of the same
length, with one rotation per match, then testing the cycle count
of the resulting permutation.

Use one label $h_i$ per $F$-cycle, so $h_i=h_{F i}$, and set
$h_0=1$. Form the bipartite graph on the cycles of $V$ and $S$
with edge $i$ between its containing cycles. Keep **only the
edges outside any spanning tree**. Impose
$$
       h_i^{-1} h_{U i} = h_{V i}^{-1} h_{U V i}                 \tag{2}
$$
at the retained sites $i$. This is a square presentation with
$r$ generators and $r$ words, each of length at most four.
A pass means the group is trivial.

Let $L_n$ be the maximum number of named passing $V$ for any
fixed such $X,S$. The growth question is exactly whether
$\log(1+L_n)/n$ is unbounded. In particular,
$$
                         L_n\le 48 n S_{30n}.                  \tag{3}
$$
No changes of sheets or extra occurrences are needed to extract
the two noncrossing permutations from balanced positive systems.

## What the two orders give for free

Since $X,S$ are transitive together, the cycle inequality gives
$2g+c(F)\le n+2$. An elementary proof factors the two
permutations minimally into transpositions. Their edges connect
all sites. At least $n-1$ transpositions must join current cycles,
since joining two previously distinct components is a join.
Counting joins and splits in $S X^{-1}$ gives the inequality.

On the other hand put $A=U X^{-1}$ and $B=U S^{-1}$.
Both have length $g-1$ and $F=B^{-1}A$. Hence $|F|=2g-2$.
Every transposition in the product of minimal factorizations
of $B^{-1},A$ joins cycles. The orbits of $A,B$ are therefore
exactly the cycles of $F$. In particular
$$
                        h_{U i}=h_{X i}=h_{S i}.                \tag{4}
$$

Here is the converse that produces the order. Suppose $X,S$
are transitive together, have $g$ cycles each and $|F|=2g-2$.
Take a spanning tree of the incidence graph of $X,F$, connected
because $F X=S$. In each $F$-cycle rotate its tree sites in their
$F$ order, fixing the other sites. The resulting permutation $A$
has length $g-1$ and $|F A^{-1}|=|F|-|A|$ by splitting cycles at
the selected sites. Also $U=A X$ is full. To see this replace
each tree star on the $F$ side by a tree of transpositions between
its incident sites giving the selected rotation. The resulting
edges on $X$-cycles connect all $g$ vertices and number $g-1$,
so every transposition joins. Finally $U S^{-1}=A F^{-1}$
has length $g-1$, proving that both permutations are noncrossing
in $U$. Rename this order numerically.

## The free group behind the equations

Use a separate variable $y_i$ at each site. Impose the products
in forward cycle order on every $X$-cycle and every $S$-cycle.
This group is free of rank $r$, with coordinates
$$
                       y_i=h_i^{-1}h_{U i}.                    \tag{5}
$$
Indeed (4) makes both products telescope. Conversely suppose
first that the $X$ products are one. The two partitions by cycles
of $X,A$ have incidence graph a tree, since $A X=U$ is full and
$c(X)+c(A)=n+1$. Solve $h_{Xi}=h_i y_i$ around each $X$-cycle
and keep $h$ constant around each $A$-cycle. Propagate from
$h_0=1$ along the tree, so there is a unique solution. In
particular it satisfies $h_{U i}=h_i y_i$. The same argument on
$S,B$ works for the $S$ products. Both answers agree because
the recurrence along $U$ with its initial value determines every
$h_i$. Thus $h$ is constant on the cycles of $F$. This gives
inverse word substitutions over arbitrary groups.

Identifying $y_{V i}=y_i$ now gives the positive presentation
with one letter per $V$-cycle and the products on $X$-cycles.
Indeed the $S$ products become the same products via (1).
By (5) the identifications are exactly (2).

## Why the entire tree can be deleted

The graph of $V,S$ is connected, since the group they generate
contains $X,S$. Around a $V$-cycle any one missing equation
$y_{V i}=y_i$ follows from the others. Put
$$
                           k_i=h_{V i}h_i^{-1}.
$$
Equation (2) also says $k_{S i}=k_i$, because $V S=X V$ and
(4) holds. Around an $S$-cycle any one missing equation
therefore also follows from the others. Taking leaves of the
deleted tree in succession recovers every missing equation.
This deletes $2g-1$ equations. More generally the same argument
deletes any forest.

There is a useful converse over a field when the abelianization
vanishes over that field. The $n$ equations on $r$ variables
have rank $r$. The sums around $V$-cycles and $S$-cycles give
the $2g-1$ independent dependencies of the connected bipartite
graph, after changing the signs on one side. These exhaust
the dependencies. Thus a set of $r$ retained rows has full
rank exactly when its complement is a spanning tree. Indeed a
dependency supported on the retained rows is a difference of
vertex values constant along the deleted edges.

## Transfer and extraction

The positive test above uses the two permutations $X,V$ in
the [Nielsen mother](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md).
They are transitive together, and the commutator there has
$c(F)=n+2-2g$ cycles by conjugation or inversion. A pass
therefore counts with multiplicity at most 48 up to renaming
in size $30n$. For fixed $X,S$, two choices of $V$ equivalent
under simultaneous conjugacy of $X,V$ are related by a
permutation centralizing both $X,S$. This centralizer has order
at most $n$, since the image of one site determines the
permutation. This proves (3).

For extraction, take any passing balanced positive system with
connected plane turns, with $X$ advancing words and $V$ rotating
letter occurrences. Put $S=V^{-1} X V$. The cycle equality for
the turns gives $|S X^{-1}|=2g-2$. We check the transitivity
needed above. A binary function $w$ fixed by $X,S$ makes both
$w$ and $w\circ V^{-1}$ constant on $X$-cycles. Their sums agree
on each $V$-cycle. The square matrix of intersections of $X$
and $V$ cycles is invertible modulo two by abelianization.
It follows that $w=w\circ V^{-1}$, so $w$ is constant by
transitivity of $X,V$. We can therefore choose $U$ as above.

Each noncrossing permutation costs at most $4^n$ choices.
For example the tree of $X,A$ with cyclic orders and a marked
site gives this bound by the parenthesis code, rooting at the
$X$ endpoint of the marked edge. Naming the full product $U$
recovers the site names. The
[positive word reduction](positive-presentations-and-binary-planar-rotations.md)
therefore gives
$$
                 S_N^{(1)}\le
                 \sum_{k=0}^{N+1}16^{n_k} L_{n_k},
                 \qquad n_k=3(N+1)+2k .
$$
Together with the [one-vertex reduction](../sphere-reduction.md)
this proves the growth equivalence.

## A sufficient condition for constructing passes

One can work with the $r$ retained sites in any order. Start
with the partition into $F$-cycles. If $i$ and $V i$ are in
the same current part, merge the parts of $U i$ and $U V i$.
If the latter two sites are in the same part, merge the former
two. These deductions follow by cancellation in (2). If $r$
such steps connect the partition, the group is trivial. For
a simultaneous version choose one of the two endpoint pairs
of each retained site already equal modulo $F$, and require
the opposite pairs to be the edges of a tree on the $F$-cycles.

The equalities concern labels at sites. A test involving
conjugate products alone would lose their order in (2).

[Checks of the extraction, tree deletions and nonabelian substitutions](verify_noncrossing_conjugator.py)
