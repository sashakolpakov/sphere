# Free subgroup coordinates for the two orders of the mother

Use the free mother $F(t,p,q)$ and the six first returns of
$t,p,q,pt,qt,qp^{-1}$, with all access paths. The
[signed words between two orders](signed-words-between-two-orders-with-neutral-letters.md)
give a direct subgroup interpretation of a free product identity.
It allows **arbitrary conjugators**, including the identity, and
preserves the whole group of the action.

Take words $A_i,u_i$ in any free group, $1\le i\le m$, $m\ge1$.
For a permutation written as a list $\pi$ require
$$
    \prod_{j=1}^m A_{\pi_j}
                =\prod_{i=1}^m u_i A_i u_i^{-1} .               \tag{1}
$$
Put $K=\langle A_i,u_i\rangle$. Use the two conditions
$$
            \operatorname{rank}K=m,\qquad
            K/\langle\!\langle A_1,\ldots,A_m\rangle\!\rangle_K=1 .
                                                                    \tag{2}
$$
In particular a free basis $A_i$ with $u_i\in\langle A_1,\ldots,A_m\rangle$
suffices. Normal generation in (2) is tested in the subgroup itself.

Write $u_{m+1}=1$ and use the additional words
$$
        B_i=u_i^{-1}u_{i+1},\qquad
        Z=(B_1\cdots B_m A_{\pi_1}\cdots A_{\pi_m})^{-1}.
$$
Charge
$$
        d=|Z|+\sum_i(|B_i|+|A_i|),\qquad M=8m+2+d.              \tag{3}
$$
Lengths are ordinary reduced word lengths. The cost of a long
common left prefix of successive conjugators disappears in $B_i$.

At fixed $m,d$ count distinct pairs of $\pi$ and the kernel of
the map from the named free group on $2m$ letters to $K$
specified by $A_i,u_i$. For the number $D_{m,d}$ so obtained,
$$
                      D_{m,d}\le48M\,S_{2M}.                    \tag{4}
$$
The kernel distinguishes solutions independently of changes of
free coordinates. It is sufficient to count just the permutations.
The proof also gives a converse for the signed test with the
particular orders below. In this converse the price in (3)
can only decrease.

This is the [two-product formula](free-word-certificates-and-cut-tree-disk-exchanges-for-portal-spheres.md)
in subgroup language. The proof below uses matchings, free
groups and permutations throughout. Even before applying the
normal generation test, the stabilizer quotient is the group
in (2). For the [special case](a-free-identity-for-the-two-block-orders.md)
$u_i=x_i$ a free basis, it suffices to spend
$d\le 2\sum |A_i|+2m$, giving size at most
$4\sum|A_i|+20m+4$.

## The two permutations and their alternating words

The two cyclic orders of symbols are
$$
\begin{array}{ll}
 P & Z,\ B_1,\ldots,B_m,\ A_{\pi_1},\ldots,A_{\pi_m},\\
 Q & Z,\ A_1,B_1,\ldots,A_m,B_m .
\end{array}                                                       \tag{5}
$$
The two products are one by (1), since $B_i\cdots B_m=u_i^{-1}$.
Expand each symbol into its word using the same ordered slots
in both lists. Use free cancellations to match the slots in each
list. This gives noncrossing involutions $p_*,q_*$ on the same
$d$ slots, paired letters inverse. The symbols $Z,B_i$ are neutral.
The variables at $A_i$ in the signed test are denoted $y_i$.

Let $G$ be the group of the alternating words of $p_*,q_*$.
One relation per component uses the successive symbols at its
slots with alternating signs, erasing neutral symbols. The
signed test gives $G$ as the stabilizer quotient in degree $M$,
since there are $m+1$ neutrals. We prove the group identification
for **any** such matchings and lengths, even zero lengths,
starting without labels on the slots.

## The free group read from the matched slots

A corner of a symbol is a gap in its list of slots, including
the initial and final gaps. A zero-length symbol has one corner.
In either order join consecutive symbols by identifying the end
corner of one with the start corner of the next. Within this
order, for each matched pair identify the corner before each
slot with the corner after its mate. The resulting gap classes
number $d/2+1$, by successively removing adjacent matched pairs,
each of which removes one class. Call these classes the $P$ or
$Q$ vertices, respectively.

Form a bipartite graph $T$ between these two vertex sets with
one edge per corner, joining its containing classes. Thus
$$
              |V(T)|=d+2,\qquad |E(T)|=d+2m+1 .
$$
The components of $T$ record the gap classes when using **both**
orders and both matchings. In particular all symbol endpoints
are in one component $o$. Indeed the endpoint identifications
alone form a circuit on the ends. Before $A_i$ go to the end
of the previous neutral in $Q$, then to the start of $B_i$
in $P$, then to the end of $A_i$ in $Q$, and continue in $P$.
At the last active in $P$ this also passes the start of $Z$
and the end of $B_m$ before returning to the first active.

Define a graph $L$ on the $v$ components of $T$. For each
alternating component choose its two-colouring and create one
oriented edge of $L$. At its positive slots read this edge from
the component of the preceding corner to that of the following
corner. At negative slots read the inverse. This is consistent
because either matching interchanges these ends. Write $h$ for
the number of these edges. Each symbol now reads a loop based
at $o$, and every vertex is visited, so $L$ is connected. Write
$H$ for its based free group. Both products in (5) reduce freely
by noncrossing. Use hats to denote these formal words, with
$\widehat u_i=(\widehat B_i\cdots\widehat B_m)^{-1}$.

The symbol loops generate $H$. Indeed in the free group on the
$h$ edges let $U$ be the subgroup they generate. Assign to a
corner in each symbol the right coset of $U$ reached by reading
the preceding slots of that symbol. All symbol endpoints have
coset $U$. Matched slots have equal cosets at opposite corners,
since the intervening slots in the respective order cancel.
Consequently the coset is well defined at each vertex of $L$.
Following any based loop returns to $U$, proving $H=U$.
In particular $\widehat A_i,\widehat u_i$ generate $H$.

The class-two calculation of the
[free identity](a-free-identity-for-the-two-block-orders.md#a-subgroup-lemma)
applied to (1) within $H$ shows that $h-v+1\le m$. It only uses
that these $2m$ elements generate. Their abelianized columns
span, and the row space is isotropic for a nonsingular skew
form on $2m$ coordinates. When the matching came from (1),
labelling each edge by the letter at its positive slots gives an
epimorphism $H\to K$. Thus the rank hypothesis in (2) forces
equality. In fact $H\to K$ is an isomorphism, since free groups
of finite rank are Hopfian. For a direct argument free groups
are residually finite by extending the partial permutations
along a nonempty reduced path with distinct vertices. A surjective
endomorphism acts injectively, hence bijectively, by precomposition
on the finite set of maps to any given finite group. Its kernel
is therefore trivial.

Conversely a pass $G=1$ also forces equality without assuming
letters on the slots. The signed exponent matrix of its $h$
relations has rank $m$. Its columns, up to choices of row signs,
are the edge counts with signs of the $m$ loops $\widehat A_i$
in $L$. They have rank at most $h-v+1$, as required.

## Integrating the alternating words

For each alternating component make two closed walks in $T$.
One uses the corner before every positive slot and after every
negative slot. The other uses the remaining corners of the same
slots. Traverse the corners in alternating order, crossing each
edge of $T$ from $P$ to $Q$ or back. The matchings ensure that
successive edges meet at the required vertex. Add the endpoint
circuit described above. Every edge of $T$ occurs twice on
these $2h+1$ walks, counting repetitions, since an internal
corner meets two slots and an endpoint has the endpoint circuit
on the other side. For a zero-length symbol its only corner
occurs twice in that circuit.

Make a graph on the walks, joining the two uses of each edge of
$T$. It has exactly $v$ components.
Indeed, any two corners at the same $P$ vertex are linked by
a chain of defining identifications. Each identification makes
two corners consecutive on a walk. The same holds at the $Q$
vertices, proving the component assertion. Deleting the edges of a
spanning forest of $T$ from the walk graph cannot split a
component. Such a split would give a nonempty cut supported
on the forest, whereas its edges are the binary sum of the
closed walks on one side and have even degree in $T$. Thus
$$
              2m-1+v\ \ge\ 2h+1-v .
$$
The left side counts remaining edges and the right side is
the number needed for a spanning forest on the walks. From now
on use $h-v+1=m$, so these edges form a forest.

Assign elements $y_i$ of an arbitrary group satisfying the
alternating words. Write $y_D=1$ for neutral symbols and $y_{A_i}=y_i$.
There are vertex values with
$$
                     F_Q=y_D^{-1} F_P
$$
at every corner of $D$, where the subscripts denote its two
vertices in $T$. Indeed the products of transports around both
walks of each alternating component are trivial. Starting with a crossing from $P$ to $Q$
and following the $q_*$ step, the left multipliers in traversal
order are $y_{D_1}^{-1},y_{D_2},\ldots,y_{D_k}$. Their composite
is left multiplication by the inverse of the alternating word.
The endpoint circuit also gives identity transport since each
active start and end are traversed oppositely with only neutrals
between them. Propagate values on the spanning forest of $T$.
At each leaf of the remaining forest on walks the only unchecked
transport is now forced. This gives all values, unique up to
common right multiplication in each component.

Normalize the value before $Z$ in $P$ to one. In $Q$ the values
on either side of $A_i$ coincide. Indeed they transfer along the
endpoints of the neighbouring neutrals to the same gap immediately
before $B_i$ in $P$. The $P$ values on either side of $A_i$
therefore coincide as well. All these active endpoints in $P$
have value one since the actives are consecutive, ending just
before $Z$. Thus the value before $B_i$ in $P$ is $y_i^{-1}$.

For every slot take the value before it inverted times the value
after it, using $P$ vertices. The same result is obtained on $Q$
vertices because left factors cancel. Matched slots have inverse
values, so this gives labels on the edges of $L$. Reading around
loops defines a homomorphism
$$
          H\longrightarrow G,\qquad
          \widehat A_i\longmapsto 1,\qquad
          \widehat u_i\longmapsto y_i^{-1}.
$$
Indeed along $B_i\cdots B_m$ in $P$ the value changes from
$y_i^{-1}$ to one, with product $y_i$. Choice of right factors
away from $o$ does not affect based loops.

Conversely take the quotient of $H$ by the $\widehat A_i$.
Label the edges of $L$ in this quotient using paths from $o$
along a spanning tree, so that all based loops have their
prescribed products. For $P$ and $Q$ separately take the prefix
product from just before $Z$. It is well defined at every vertex
of $T$ because matched slots have inverse values and the entire
intervening product cancels. The neutral endpoints have equal
values in both readings because all $\widehat A_i$ have value
one. For active $A_i$ the prefix in $P$ is one and that in $Q$
is $\widehat u_i$, using $Z B_1\cdots B_m=1$ in the quotient.
The same left differences hold at all internal corners since
the slots are the same. Thus $y_i=\widehat u_i^{-1}$ satisfies
every alternating word. The two homomorphisms are inverse on
generators, proving
$$
               G\ \cong\ H/\langle\!\langle
                               \widehat A_i\rangle\!\rangle_H .
$$

## Counting

For (2) the isomorphism $H\to K$ gives the required pass.
The two orders have fixed list sizes in the signed test.
The first names the variables by their order of appearance.
Their positions in the second identify the original indices
$i$, so one recovers $\pi$ with no permutation factor. The same
data recover the kernels by reading the symbol loops of $L$.
The signed bound now gives (4). Conversely every pass at these
list sizes gives (1) and (2) in $H$. Read the loops in a basis
from a spanning tree of $L$. Discarding the tree edges and
freely reducing only lowers (3).

[Checks of the free coordinates and the noncommutative sign convention](verify_free_subgroup_order_coordinates.py)
