# Ordered pair products on three matchings of Euler characteristic one

Take a set $X$ of size $2k+1$ and add a distinguished name $*$,
for $k\ge1$. Take three perfect matchings $M_1,M_2,M_3$ on the
resulting set. Their union must be connected. Write $p_j=M_j(*)$
and orient each of the other $k$ edges of each matching. Write
$b_{ij}=o(M_i,M_j)$ for their alternating component counts,
including doubled edges as single components. Require
$$
                  b_{12}+b_{23}+b_{13}=k+2 .                    \tag{1}
$$
At fixed such data the only choice is a partition of the
ordinary edges into triples, one edge per matching. Call them
rainbow triples. Take one group letter $x_i$ per $i\in X$ and
use the following products:

* in every rainbow triple, the three ordered products $x_i x_l$
  on its oriented edges $(i,l)$ must be equal,
* $x_{p_1}x_{p_3}=x_{p_2}$.

Require these equations to present the trivial group.

There is also a numerical permutation test. Add one new name
$y$ for each rainbow triple. On three copies of all $3k+1$
names and two extra sites $z,w$, take $U$ to cycle the copies
$1,2,3$ of each name, together with $(z\,w)$. For each ordinary
edge $(i,l)$ of $M_j$ with rainbow name $y$ give $V$ the
cycle $(j_i,j_l,j_y)$. Finish it by
$$
                 (1_{p_1},3_{p_3},z),\qquad(2_{p_2},w).
$$
The test is $c(UV^{-1}U^{-1}V)=3k+3$.

For the maximum $Q_k$ of passing partitions at fixed matching
data,
$$
 Q_k\le576 S_{24(9k+5)},\qquad
 S_N\le C^N \max_{1\le k\le12N}(1+Q_k).                          \tag{2}
$$
Thus the unrestricted question persists on a graph with a
distinguished vertex, a specified alternating cycle count and
no freedom of relabelling. A further restriction to just one
partial matching is given below.

## The two exact covers

The action just defined has the two intersecting transpositions
of the [sixth-power comparison](two-intersecting-transpositions-in-the-sixth-power-mother.md).
On $U$ cycles give the extra transposition the letter $Y$.
Eliminating the new letters $y$ gives exactly the three-way
product equations. The two exceptional rows read
$x_{p_1}x_{p_3}Y=x_{p_2}Y=1$. Thus the positive group is
precisely the stated group. The actions are transitive by
connectedness of the three matchings, and full incidence rank
implies joint transitivity of $U,V^{-1}UV$ by the
difference-of-functions argument in that comparison.

In the incidence graph of $U$ and $V$ cycles there is a set of
$U$ vertices meeting every $V$ vertex once with multiplicities.
Take the extra $y$ letters together with $Y$. In the reverse
direction take the ordinary copy-two words and the binary word.
Each set is unique since its characteristic vector solves a
square nonsingular linear system with right side all ones.
In particular the incidence matrix after putting these two
sets first has an identity block of order $k+1$ and an opposite
square block of order $2k+1$ with every row and column sum two.

Recover $w$ as the common endpoint, $z=Uw$, then recover the
three exceptional copy positions from $V$. On the regular
positions, $U$ advances the copy index and the ordinary $V$
words preserve it. These indices propagate uniquely. Indeed
the three matching union on $X$ with $*$ deleted has every
component meeting some $p_j$, and the rainbow names attach
to these edges. The first exact cover identifies the $y$ letters
and the cyclic words recover every orientation and rainbow
triple. A colour-preserving automorphism of the matching graph
fixing $*$ is trivial by connectivity. This gives the first
inequality of (2).

There are at most exponentially many possible fixed data up to
names. The cubic graph on $2k+2$ vertices has $3k+3$ edges.
If bipartite, taking opposite cyclic orders of the colours at
its two shores gives a rotation whose face count is exactly
(1). This is impossible by parity since vertices minus edges
plus faces equals one. Thus the bipartite double is connected.
In the double the same rule gives twice the face count of
(1), hence the plane equality. The rooted coloured plane
rotation costs $O(k)$ bits by a spanning tree, contour slots
and noncrossing pairs. The involution exchanging lifts is
specified by the image of one vertex by connectivity. Mark
$*$ and the orientations at linear cost as well.

## Three copies from the typed basis

Use the actual unbounded-degree typed basis in the reverse
direction of the sixth-power comparison. Denote its rotations
by $a,W$ and its slot set by $D$, of size $3k+1$. The $k$
nonpin words are $(A_i,B_i,C_i)$ where the letters here denote
slots, one of each type. The pin is $o$. The name permutation
$a$ acts within the three types except that a distinguished
first-type and second-type cycle are joined with $o$ as
$(o,\text{first cycle},\text{second cycle})$. This holds
after the [basis restriction](an-exact-basis-of-pinned-triples-in-the-flag-mother.md)
by first return. All third-type cycles have size at most two
in this construction.

For clarity, no original name disappears on either side of
the joined anchor. Separate the first and second types again,
allowing for the moment a degree-zero anchor part. Call the
permutations of the $k$ word indices induced by the three
types $\alpha,\beta,\gamma$. Include the possible empty parts
in the name counts temporarily. The $k$ columns on the three
types are independent since deleting both anchor rows leaves
the square independent system after the pin. There are $k+2$
rows. The complete space of dependencies between rows consists
therefore of the two differences of type totals. In particular
each pair of types has connected incidence. A disconnected
pair would give an extra dependence by taking the difference
of the two shores on one component. This excludes any empty
anchor part. Also $\alpha,\beta$ give a connected plane pair
by restriction of the old plane incidence to its first-to-second
turns. Thus
$$
                    c(\alpha\beta^{-1})=k+2-c(\alpha)-c(\beta)
                                      =c(\gamma).               \tag{3}
$$

Choose $a=PR$ with $R\le a$ as in the
[two rooted trees](two-rooted-trees-with-disjoint-parent-incidences.md).
Both $H(P),H(R)$ are trees on the words and permutation cycles.
Use the [intersecting-transposition construction](two-intersecting-transpositions-in-the-sixth-power-mother.md#the-construction).
Name a regular $U$ letter by its copy-two index. The names
used on the three copies of slot $i$ are, respectively,
$$
                         P^{-1}i,\quad i,\quad R i .
$$
In particular the third-type slots and their complement
are separately invariant under $P,R$. Take those $k$
third-type slots as the new $y$ letters and put
$X=D\setminus\{C_i\}$. Thus the ordinary matchings in the
three layers are the ordered pairs
$$
       (T_j A_i,T_j B_i),\qquad (T_1,T_2,T_3)=(P^{-1},1,R).
$$
Their partners of $*$ are $T_j o$. Grouping by the $y$
letter gives exactly the new test.

## Alternating components involving the middle matching

Use the restrictions $P_0,R_0$ to $X$ and set
$$
          p=|P|_{\{C_i\}},\qquad r=|R|_{\{C_i\}},
          \qquad p+r=k-c(\gamma),
$$
where the bars mean transposition length on the indicated
set. Then
$$
             b_{12}=1+p,\qquad b_{23}=1+r.                       \tag{4}
$$
For $T=P,R$, delete the third-type slots from $H(T)$, keeping
the words and the cycles of $T_0$. This is a forest with
$1+|T|_{\{C_i\}}$ components by counting edges, since $|T|=k$.
Its word vertices have degree two except for the pin of degree
one. Identify those words with the cycles of the partial
matching $m$ on $X$ having transpositions $(A_i,B_i)$ and
fixed point $o$.

The joint orbits of $m,T_0$ equal those of $m,T_0^{-1}mT_0$,
and likewise with $T_0$ inverted. Indeed a function constant
under $m,T_0^{-1}mT_0$ has both $f(i)$ and $f(T_0^{-1}i)$
constant separately on each word. Remove degree-one cycle
vertices, where these values agree automatically. At a
remaining leaf word of original degree two one incidence has
already been identified, so both values agree on the other
as well. Remove that word and bypass the slot in its permutation
cycle. The equality just obtained makes the bypass valid.
Continue toward the pin, or toward any word in components with
no pin. At the last word every remaining permutation vertex
is a leaf. Thus $f$ is constant also on the $T_0$ cycles.
The reverse containment is immediate. Adding $*$ at the two
fixed points of the two partial matchings does not alter the
component count, since $o,T_0^{-1}o$ are in the same component.
This proves (4).

It also proves that the full matching union is connected,
since $P_0,R_0$ generate the orbits of $a$ on $X$, and with
$m$ these connect all slots by the first two types' incidence.


## The two outside matchings

We have $b_{13}=c(\gamma)$. Here is the effect of the joined
anchor explicitly. Make a vertex per ordinary word in copies
three and one, on opposite shores. A letter indexed by an old
slot $i\in X$ in copy three also occurs at $a i$ in copy one.
Use it as an edge between their word vertices. Identify the
two pin vertices, corresponding to joining the two unmatched
ends through $*$. Components of the resulting degree-two graph
are exactly the alternating components of $M_1,M_3$.

Before the anchor join and omitting $o$, the bipartite graph
would have the two edge systems
$$
                  i^-\longrightarrow(\alpha i)^+,\qquad
                  i^-\longrightarrow(\beta i)^+.
$$
Its cycles correspond to the cycles of $\alpha\beta^{-1}$
on the plus shore. Write $j_A,j_B$ for the initial word
indices of the two anchor cycles in the joined order. These
two indices are on the same cycle of $\alpha\beta^{-1}$.
Indeed in the old first-to-second plane incidence, also keep
the pin edge. It is inserted into the gaps just before $j_A$
and $j_B$ in the respective name orders. The two gaps must
lie on the same face of the connected plane incidence before
insertion. Faces use rotation $\alpha$ on one shore and
$\beta^{-1}$ on the other, so these are precisely the
$\alpha\beta^{-1}$ cycles at $j_A,j_B$.

In the bipartite graph we therefore switch the targets of
an $\alpha$ edge and a $\beta$ edge on the same cycle,
respectively the edges into $j_A^+,j_B^+$. The two arrows
point in opposite directions along that cycle. Switching
their targets keeps a single cycle, which follows also by
tracing the two remaining paths. The edge from the end of
the second anchor to the start of the first moreover acquires
one intermediate vertex from $o$. Thus just one component
has odd size after counting the unselected letters, with all
other sizes even. The number of components is unchanged, as
claimed by (3). Now (4) gives (1), finishing (2) by the
unmarked inverse of the sixth-power comparison.

## One additional partial matching suffices

At exponential cost we can impose the following restriction
in the reverse bound. Supply $P_0,R_0$ first. Extend them by
fixing $*$. We have
$$
             M_1=P_0^{-1} M_2 P_0,\qquad M_3=R_0 M_2 R_0^{-1}.
$$
In particular $P_0^{-1}$ is a prefix of $M_1 M_2$ in
transposition length. Indeed $|M_1 M_2|=2k+2-2b_{12}=2|P_0|$
and the remaining factor $M_2 P_0 M_2$ has the same length.
Similarly $R_0$ is a prefix of $M_3 M_2$. There are only
exponentially many choices by noncrossing partitions on the
cycles of the respective products. Keep only the choices
transporting the indicated oriented edges and unmatched names.

Use the ordinary edges of $M_2$ as indices in all three
matchings via these transports. The remaining datum consists
of disjoint partial matchings $\sigma,\tau$ on these indices,
of sizes $p,r$. The triples now have indices
$$
                          (\sigma i,\ i,\ \tau i).
$$
Indeed these permutations are just the restrictions of $P$
and $R^{-1}$ to the third type via the word indices. They
partition the transpositions of $\gamma$, since $PR=a$
is length-additive and the third-type cycles have size at
most two.

Moreover $\sigma$ joins the $M_1,M_2$ components as a tree,
using an index's ordinary $M_2$ edge to specify its component.
The analogous tree assertion holds for $\tau$ on the
$M_2,M_3$ components. In fact these are exactly the two
forests used in the proof of (4) reconnected by the deleted
third-type incidences, with singleton leaves removed and
degree-two third-type vertices suppressed. The connected
trees $H(P),H(R)$ prove the assertions. Thus for all these
fixed data at most $k-c(\gamma)\le k/2$ pairs remain to be
assigned, with a tree constraint on each part.


[Checks of the two covers, alternating components, tree choices and group equations](verify_rainbow_cubic.py)
