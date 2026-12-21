# Connecting both projections of a strict matching

Use the [strict matching problem](a-single-strict-matching-in-the-free-mother.md)
on $n=2m$ names. Fix a transitive plane pair $P,R$, and let
$Q$ be an unknown perfect matching. For a subset $J$
of the matching let $Q_J$ apply just those transpositions.
Assume
$$
   c(PQ_J)+c(RQ_J)-c(P)-c(R)<0
$$
for every nonempty proper subset, with equality on the whole
matching, and impose the positive group test
$\mathcal P(P,R,Q)=1$.

One may assume **both $P,Q$ and $R,Q$ are connected**, at
exponential cost. The matching $Q$ and the number of names
remain unchanged. The operation preserves the positive
presentation group whenever the two projections are plane,
even when this group is nontrivial, and preserves
the displayed difference for every subset.

In particular, let $L_m^{\mathrm{conn}}$ be the same maximum as
$L_m$ with both extra connectivity requirements. Then
$$
                 L_m^{\mathrm{conn}}\le L_m
                    \le 256^m L_m^{\mathrm{conn}} .
$$

## Why the two projections are plane

Put $\alpha=o(P,Q)$ and $\beta=o(R,Q)$, counting joint orbits.
The two Euler bounds are
$$
  c(P)+m+c(PQ)\le 2m+2\alpha,\qquad
  c(R)+m+c(RQ)\le 2m+2\beta .
$$
By the full-matching equality their sum gives
$c(P)+c(R)\le m+\alpha+\beta$.
On the other hand, after eliminating one name in each pair
of $Q$, the exponent rows on the $P$ side are the incidence
rows of the graph whose vertices are the $P$-cycles and whose
edges are the pairs of $Q$. Their rank is $c(P)-\alpha$.
The other side has rank $c(R)-\beta$. Triviality makes the
joint rank $m$, giving the reverse inequality. Consequently
both Euler bounds are equalities and the two pairs are plane
on their respective components. The rest of the proof uses
only this planarity and the connected plane hypothesis on $P,R$.

## One join

Let $D=P^{-1}R$. If $P,Q$ has several components, there are
$i,j$ in distinct such components on the same cycle of $D$.
Indeed $P,D$ are transitive together, whereas $P$ preserves
each of the components. Put $t=(i\,j)$ and replace $P$ by
$Pt$, leaving $R,Q$ fixed.

The $P$ cycles at $i,j$ merge, and the difference becomes
$tD$ with one more cycle. The pair $Pt,R$ remains transitive
since its generating cycle partitions coarsen the previous
ones, and the plane equality is unchanged. The pair $Pt,Q$
has one fewer component. For every $J$,
$$
                   (Pt)Q_J=(P Q_J)(Q_J t Q_J).
$$
The ends of $Q_J t Q_J$ are in distinct original $P,Q$
components and therefore in distinct cycles of $P Q_J$.
Consequently
$$
            c((Pt)Q_J)=c(PQ_J)-1,\qquad c(Pt)=c(P)-1.            \tag{1}
$$
This proves preservation of strictness and equality. For the
whole matching (1) also shows that $Pt,Q$ keeps the plane
equality, as the sum of cycle counts and twice the number
of components both drop by two.

If instead $R,Q$ has several components, take $i,j$ in
distinct ones on a common cycle of $D$. They exist since
$R,D$ are transitive together. Replacing $R$ by $Rt$ changes
the difference to $Dt$ and gives exactly the same assertions
on this side.

## Preservation of the group

In one connected plane pair $S,Q$, the positive cycle word
at any one $S$-vertex follows from all other $S$-words and
the $Q$-words of the component. Here is a direct free-group
check. The $Q$-words give inverse letters at paired names.
Use the plane graph with rotations $S$ and edges $Q$.
Choose a spanning tree rooted at the omitted vertex. From
the leaves up, solve each nonroot word for the letter on
its parent edge and use the inverse letter at its other end.
This concatenates the remaining cyclic words just as contracting
that tree edge concatenates the two rotations. At the root
the remaining ends are paired by a noncrossing matching, since
the graph is now plane with one vertex. Their letters cancel
in adjacent inverse pairs until the word is empty. Thus the
omitted word belongs to the normal closure of the others.

The two $P$-words affected by the join are separately redundant
because they belong to distinct $P,Q$ components. Their new
merged word is the concatenation of cyclic rotations of those
words. Therefore neither deleting the two old words nor adding
the merged one changes the normal closure. The same proof
applies to $R$. In particular triviality of the group is
preserved.

## Counting the choices of the changed pair

First connect $P,Q$ and then $R,Q$. Each join reduces the
target component count by one and leaves the other one fixed.
Write the final pair as $P'=PH,R'=RK$, with $H,K$ the two
products of the joining transpositions. Put
$D'=(P')^{-1}R'$. At every operation the current difference
splits a cycle. Hence
$$
  D=H D' K^{-1},\qquad |D|=|H|+|D'|+|K|,
$$
where $|\cdot|$ is transposition length. Indeed the number
of operations is the drop in difference length, so the
triangle inequality forces length additivity everywhere.
In particular $H$ is a prefix of the original $D$, and
$K^{-1}$ is a suffix. Each is specified by noncrossing
partitions of the original difference cycles in their
given orders. There are at most $4^{2n}$ choices for the
two products together.

Thus for fixed $P,R$ it suffices to supply $H,K$, then count
the matching for the known connected pair $P',R'$.
No join history or further matching data are needed. In the
reverse direction, if one starts with the final named pair,
then $P,R$ are prefixes of $P',R'$ respectively, since every
operation on a side merged two of its cycles. The same
exponential bound applies to the possible original pairs.

## A disconnected projection on an actual pass

On $0,\ldots,7$ take
$$
 P=(0\,2)(1\,3)(4\,6)(5\,7),\quad
 R=(0\,4\,6)(1\,2\,5)(3\,7),\quad
 Q=(0\,1)(2\,3)(4\,5)(6\,7).
$$
Here $P,Q$ has two components. The $P$ and $Q$ words leave
the list of letters
$$
              y,y^{-1},y^{-1},y,z,z^{-1},z^{-1},z .
$$
The first $R$ word kills $y$ and the second then kills $z$.
The graph on $P$-cycles has two parallel pairs. The graph
on $R$-cycles is a triangle with one doubled edge, and each
parallel pair from the first graph gives a two-edge path
in the second. For subsets of sizes one, two, three the
sums of graphic ranks are at least two, three, four respectively.
For all four edges the sum is four. By the plane equalities,
$c(PQ_J)-c(P)$ is $|J|$ minus twice the first graphic rank,
and likewise on the other side. This proves strictness.

In fact one may take $A=P,B=R$ and
$C=(0\,1\,7\,6)(2\,3)(4\,5)$. All four charts are connected
plane. Already the $P$ and two short $C$ words give the same
list of letters above, and $R$ again kills both. The equality
$C^{-1}=Q(0\,7)$ exhibits $Q$ as a minimal first tight jump.

[Checks](verify_contraction_Q.py) verify these cycle tests and
the join formulas on the example in both orders. Additional
plane fixtures with both projections disconnected test the
group-preserving operation without requiring triviality. The
script checks 22 joins, including the tree substitutions for
the omitted words, and 12,840 submatching values.
