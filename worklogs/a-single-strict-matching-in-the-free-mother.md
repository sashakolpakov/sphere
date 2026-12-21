# A single strict matching in the free mother

Work with rightmost-first permutations in the free mother $F_3$.
Let $c(T)$ count cycles including fixed points and write
$|T|=d-c(T)$ on $d$ names. Call $P,R$ connected plane if
they are transitive together and $c(P)+c(R)+c(P^{-1}R)=d+2$.

On $2m$ names fix a connected plane pair $P,R$. Count
fixed-point-free involutions $Q$, identified with their $m$
unordered pairs. Write $Q_J$ for the product over $J\subseteq Q$
and put $s(J)=c(PQ_J)+c(RQ_J)$. Use just two tests.

1. $s(Q)=s(\varnothing)$, and $s(J)<s(\varnothing)$ for
   **every nonempty proper subset** $J\subset Q$.
2. Assign one free generator per pair, with its two ends carrying
   opposite powers $+1,-1$. Read the cyclic words of $P$ and of
   $R$ in those letters. The group with these words as relators
   must be trivial.

Call the first test strictness. Let $L_m$ be the maximum count
over fixed named $P,R$. Then
$$
  L_m\le 96m\, S_{4m},\qquad
  \sup_m \frac{\log(1+L_m)}m=\infty
  \quad\Longleftrightarrow\quad
  \sup_N \frac{\log(1+S_N)}N=\infty.                           \tag{1}
$$
At a fixed connected plane pair $A,B$ on $n$ names the number
of contracted passing partners $C$ is bounded by
$$
        K^n\left(\max_{1\le j\le n}(1+L_j)^{1/j}\right)^n       \tag{2}
$$
for an absolute $K$. Thus a product of smaller factors can only
supply unbounded normalized log counts if single strict factors
already do. Both directions use the nonabelian group test.

## Two choices of the moving matching

For $U,V,W$ let $\mathcal P(U,V,W)$ have one generator per name
and the positive relators around the cycles of the three
permutations. Use the [positive presentation of the stabilizer modulo returns](one-colour-sphere-switch-action.md#the-full-positive-presentation-in-the-rooted-anchor)
on the four arrows $I,U,V,W$. When $U,V$ are connected plane,
choosing $W$ as the moving arrow gives
$\mathcal P(U^{-1}W,V^{-1}W,W)$.
If $U^{-1}W,V^{-1}W$ are connected plane too, choosing $I$
as the moving arrow gives $\mathcal P(U,V,W)$ for the same
group. Indeed the three permutations in that convention are
the inverses, which amounts to inverting every generator and
every relator.

Replacing a cycle in a positive list by its split under a
transposition gives a quotient of the old group. The two new
cyclic words are consecutive intervals of the old cycle. Killing
them kills the old relator. The rule works on either side of
the permutation and iterates over a sequence of splits.

For the first bound of (1) the word test is
$\mathcal P(P,R,Q)=1$, after eliminating one name per pair.
Then $PQ,RQ$ are transitive together. Indeed let $f$ be constant
on their orbits. Since $f_{Pi}=f_{Ri}=f_{Qi}$ the vector
$f_i-f_{Qi}$ sums to zero on every $P,R,Q$ cycle. The word test
forces this vector to vanish and $P,R$ are transitive, so $f$
is constant. By inversion and conjugacy $P^{-1}Q,R^{-1}Q$
are transitive together as well. Their difference has the cycle
count of $P^{-1}R$. Their two counts sum to $c(P)+c(R)$ by
the endpoint equality, so the pair is connected plane. The
two presentations agree. The [fixed anchor transfer](one-colour-sphere-switch-action.md)
gives the bound, with 24 choices of initial colour assignment,
two choices of bank and at most $2m$ choices of initial name.

## Cutting out any interval between tight prefixes

Take a contracted pass $A,B,C$. At a prefix $\tau$ of $C^{-1}$
in absolute order, $A\tau,B\tau$ are transitive together and
the sum of their cycle counts is at most $c(A)+c(B)$.
A prefix is tight when equality holds, or equivalently the
two products are connected plane. See the
[intermediate prefix calculation](all-parallel-classes.md#every-intermediate-prefix-of-genus-zero).
Let
$$
     C^{-1}=\tau M\rho,\qquad
     |C|=|\tau|+|M|+|\rho|
$$
with $\tau$ and $\tau M$ tight. Put $U=A\tau,V=B\tau$,
$W_0=C\tau$ and $W=M^{-1}$. Then
$$
                          \mathcal P(U,V,W)=1.                 \tag{3}
$$

Indeed $U^{-1}W_0,V^{-1}W_0$ are the original opposite pair
$A^{-1}C,B^{-1}C$ conjugated together by $\tau^{-1}$. Thus both
choices of moving matching work. On conjugating back we obtain
$$
    \mathcal P(U,V,W_0)\ \cong\
    \mathcal P(A^{-1}C,B^{-1}C,\tau C)=1 .
$$
The right side is a quotient of the original trivial group
since $\tau C$ comes from $C$ by $|\tau|$ splits. Now
$W_0=\rho^{-1}M^{-1}$ shortens to $W$ by $|\rho|$ splits.
This proves (3).

## Keeping only the names that move

Take consecutive tight prefixes in a maximal tight chain.
Thus $M\ne1$ has no nonempty proper prefix $T$ with $\tau T$
tight. On $S=\operatorname{supp}(M)$ take first returns
$U_S,V_S$ of $U,V$. The singleton relators of $W$ off $S$
set the corresponding letters equal to one. Deleting them
from the other relators gives
$$
                \mathcal P(U_S,V_S,W|_S)=1 .                  \tag{4}
$$
For a permutation $T$ supported in $S$, first return commutes
with right multiplication by $T$. Cycles missing $S$ are
unchanged. Consequently
$$
 c(U_S T)+c(V_S T)-c(U_S)-c(V_S)
 \begin{cases}
   =0 &\text{for } T=M,\\
   <0 &\text{for every nonempty proper prefix } T<M .
 \end{cases}                                                   \tag{5}
$$
Here we also read permutations supported in $S$ on $S$ alone.

The restricted pair is connected plane. Restricting a plane
pair gives plane equality on each component by the
[edge deletion calculation](all-parallel-classes.md#orders-visible-from-either-side).
For connectivity use the other endpoint. On the full set
$U^{-1}W,V^{-1}W$ are connected plane by inversion and conjugacy
from $U M,V M$. Thus the alternative presentation also gives
the trivial group. After deleting the singleton letters of $W$
off $S$ it gives
$$
             \mathcal P(U_S^{-1} W,V_S^{-1}W,W)=1 .
$$
If $f$ is constant on components of $U_S,V_S$ the vector
$f_i-f_{Wi}$ sums to zero on these three cycle lists, so $W$
preserves the components. If there were more than one component,
restricting $M$ to each alone would give a nonempty proper
prefix. The negative changes from (5) would add to zero,
a contradiction.

## A matching with the same strict inequalities

Put $m=|M|$. For each cycle $(i_1\,\ldots\,i_k)$ of $M$ use
the path factorization
$$
           (i_1\,i_2)(i_2\,i_3)\cdots(i_{k-1}\,i_k).
$$
Replace each site by one name per incident transposition,
in **reverse** order of appearance. Thus an internal site has
two consecutive names, the others one. Do this in both $U_S$
and $V_S$, giving $P,R$ on $2m$ names. These are known as soon
as we specify which sites are doubled. They are connected plane.
Each duplication inserts consecutive copies in both permutations,
preserving transitivity and adding a fixed point to the difference.

Let $Q$ pair the two names representing each transposition.
For a subset $J$ let $M_J$ be the corresponding subword in
the original order. Then
$$
                     c(PQ_J)=c(U_S M_J)
$$
and likewise on the other side. Follow $P Q_J$ from the first
name at a site. At a selected transposition cross to its other
end, and otherwise stay. The following $P$ step advances to
an earlier occurrence at that site or takes the original
$U_S$ arrow. Until it takes such an arrow the transposition
indices strictly decrease. Thus every cycle meets a first name,
and the return there is precisely $U_S M_J$. This also handles
an unselected transposition at a doubled site.

Every subword is reduced and is a prefix in absolute order.
Move the selected factors to the front unchanged by the
exchanges $tu=u(utu)$ and use equality of total lengths.
Now (5) proves strictness for every subset.

For the group calculation orient the edge from $i_j$ to
$i_{j+1}$ and use $y_j$ at the first end. In both old positive
lists the replacement for the symbol at $i_j$ is
$$
                 x_{i_j}=y_j y_{j-1}^{-1},\qquad y_0=y_k=1 .
$$
The word $x_{i_k}\cdots x_{i_1}$ telescopes, exactly the
$W$ relation for that cycle. Conversely set
$y_j=x_{i_j}\cdots x_{i_1}$ for $1\le j<k$ and use the
relation for the last letter. This proves the signed group
test by (4), with inverse substitutions over every group.

## Counting without a new labelling factor

Use the [layer code for tight jumps](jumps-between-tight-prefixes-in-the-free-mother.md)
with the path words above. Each jump has at most two appearances
at a given site. Thus the dart positions, the identification of
appearances across the two sides and their local orders together
cost $O(n)$ bits over all layers. Before encoding which darts
are paired, the components of the graph $J$ in that code give
the physical support of each jump. The supports are disjoint
within a layer. Read them by least site.

Each jump can be put first in its assigned layer, and (5)
continues to hold in this position. Here is the point about
maximality. On each side the binary incidence columns of the
path edges on the starting coarse blocks have the same linear
relations before and after reordering the jumps. The marked
forest edges still form a basis and every other edge has the
same basis path after contracting the earlier edges, by the
[predecessor rule](jumps-between-tight-prefixes-in-the-free-mother.md#dependencies-and-layers-of-jumps).
For any alternative factorization, a transposition within a
cycle of $M$ has column equal to the binary sum on the path
between its endpoints. Hence every prefix of every such word
has the same two rank increments in either order. The cycle
count formula proves the assertion. In particular the group
argument applies afresh at the two reordered endpoints.

Thus for each known support and duplication list, the decoder
knows $P,R$ in their actual names. At most $L_m$ choices remain
for $Q$. Its edges project to the paths on the old names, and
at a shared site the two appearances specify their relative
order. Disjoint transpositions commute, so this recovers $M$.
The products in the layer determine the new permutations for
the next layer. Since the jump lengths sum to $|C|\le n$,
multiplying these bounds proves (2). The
[contracted reduction](one-colour-sphere-switch-action.md)
now proves (1).

## What strictness says about the two graphs

Make one graph on the $P$-cycles and another on the $R$-cycles,
with an edge per pair in each. For $J\subseteq Q$ write
$r_P(J)=c(P)-o(P,Q_J)$ for the first graphic rank, with $o$
counting joint orbits. Define $r_R$ in the same way.
Abelianizing the signed word test gives the two oriented incidence
matrices stacked on top of each other, of joint column rank $m$.
In particular $r_P(Q)+r_R(Q)\ge m$. On either side the
permutation Euler inequality gives
$$
                  c(PQ)\le c(P)+m-2r_P(Q).
$$
The endpoint equality forces equality in both Euler bounds and
$r_P(Q)+r_R(Q)=m$. Thus both graphs with their indicated rotations
are plane componentwise. Deleting edges preserves these equalities
with the corresponding number of edges and ranks. Equivalently
one can order the transpositions of $J$ first. Each time a
coarse component is joined a cycle merges, and the final equality
forces all other steps to split.

Consequently the strictness test is exactly
$$
  r_P(Q)+r_R(Q)=m,\qquad
  r_P(J)+r_R(J)>|J| \quad(\varnothing\ne J\subsetneq Q)
$$
on these plane pairs. For $m>1$, a singleton $J$ excludes loops
in both graphs, and deleting a single edge excludes bridges in
both. In particular each generator appears with opposite signs
in two distinct words on each bank.

The [two projection joins](connecting-both-projections-of-a-strict-matching.md)
allow both graphs to be taken connected at a cost of $256^m$.
In these coordinates $c(P)+c(R)=m+2$ and $c(P^{-1}R)=m$.
Every valid $Q$ admits a partition into a spanning tree on each
side by expanding a nonzero incidence determinant. The strict
inequalities also exclude any proper nonempty set on which
the two rank capacities are both exhausted.

[Word and submatching checks](verify_strict_matching.py) use all
consecutive tight intervals on 28 recursive inputs and on all
24 orders of the [twelve-name action](forcing-double-merges-in-every-order-of-the-four-arrows.md).
They verify both free substitutions, the two lists of splits and
5,736 submatching cycle identities on 844 intervals, including
24 with duplicated sites.
