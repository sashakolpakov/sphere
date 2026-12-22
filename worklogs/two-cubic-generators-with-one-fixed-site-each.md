# Two cubic generators with one fixed site each

For $h\ge1$ take $U,V$ of type $3^h1$ on $3h+1$ sites. Products act
rightmost first. Put $B=V^{-1}UV$ and impose

* $U,B$ are transitive together, with $c(UB^{-1})=h+1$.
* Give the $U$ cycles one letter each. The positive products
  around the $V$ cycles, including the pin, present the trivial
  group.

Write $J_h$ for simultaneous conjugacy classes. These are actions
of $C_3*C_3$ with two prescribed generator cycle types. By the
[pinned basis comparison](an-exact-basis-of-pinned-triples-in-the-flag-mother.md)
there are absolute constants such that
$$
     J_h\le C^h S_{8(3h+1)},\qquad
     S_N\le C_1^N \max_{0\le k\le12N} J_{3k+1}.
$$
Indeed the first comparison is the restriction of the pinned
basis to $q=h+1$, for $h\ge1$. We prove the second below. In the [positive return mother](free-mother-actions-with-one-list-of-positive-returns.md)
the action is passing precisely when the stabilizer is generated
by the specified returns, namely its intersections with conjugates
of the cyclic subgroups of $u,v,u^{-1}v^{-1}uv$. Passing from the
free mother to the free product of the two order-three groups is
legitimate because generator cubes are already among the powers
of those returns.

## The data to expand

Start with the pinned basis $a,W$ on $3k+1$ slots. There are
$q=k+1$ cycles of $a$, called names. The $q$ cycles of $W$,
called words, are $k$ triples and one pin. Write $O$ for the
name at the pin. The pair $a,W^{-1}aW$ is connected plane.
The name-by-word incidence matrix is square of full rank. We
use the type hypothesis available for the unrestricted comparison.
Each nonanchor name has one of three types, and every word
avoiding $O$ has one letter of each type. Also no nonanchor
letter occurs twice in a word meeting $O$. In fact the
[construction before taking a basis](a-universal-order-three-conjugator-with-one-fixed-site.md#combining-two-tree-letters-into-a-single-fixed-point)
uses three types of slots, advancing on the triples, and only
$O$ can join more than one type. This property persists on
retaining whole words.

For a permutation $P$ on these slots use the following bipartite
graph. Its vertices are the words and the cycles of $P$, and its
edges are the slots, joining the word and $P$ cycle containing
the slot. Call this graph $H(P)$. Fixed sites of $P$ give leaves.

**Selection.** One can choose $R$ acting separately within each
name, with $R\le a$ (that is $|R|+|aR^{-1}|=|a|$ in transposition
length), such that both graphs
$$
                          H(aR^{-1}),\quad H(R)
$$
are trees. We give the proof first.

## The two ranks needed for the selection

Work over the rationals. For each name $v$ of degree $d_v$
let $E_v$ be its $(d_v-1)$-dimensional space of sum-zero slot
vectors. Map $\bigoplus E_v$ to the sum-zero vectors on words
by the map $D$ adding entries within each word. The target
dimension is $k$ and the source dimension $2k$.

For every set of names $I$ we have
$$
                 2\dim\sum_{v\in I}D(E_v)
                        \ \ge\ \sum_{v\in I}(d_v-1).               \tag{1}
$$
Consider the incidence graph restricted to those names and all
words they touch. Add over its components. In a component with
$p$ names and $m$ words the image has dimension $m-1$, by
following paths of differences. If the pin belongs to this
component there are only $3m-2$ slots in the words. At most $p$
words are internal by independence of their exponent columns,
so at least $m-p$ slots are outside, leaving at most $2m+p-2$
inside. If the pin is absent and $p\ge2$, there are at most
$p-2$ internal words. Indeed if any exist, all three types
occur, giving two independent linear relations on their rows
by taking differences of type totals. This again leaves at
most $2m+p-2$ slots. For $p=1$ without the pin, the one name
occurs only once in each incident word, so $d_v=m$. This
proves (1).

Choose $d_v-1$ independent representatives for each $v$ from
the union of the two copies of $D(E_v)$ in the doubled target,
all representatives independent jointly. This is possible by
(1). For completeness, for any list of sets of vectors one
can select one independent representative per set whenever
every sublist spans at least its size. Induct on the list
length. A proper nonempty tight sublist can be solved first,
then contracted by taking the quotient by its span. In the
absence of such a sublist, choose any nonzero vector in one
set and quotient by that vector. The inequalities persist.
Apply this to the requested number of copies of each union,
where it suffices to test sublists containing all copies of
the sets they meet.

Thus there are dimensions $l_v$ summing to $k$ such that
for some $l_v$-planes $L_v\subset E_v$ the map $D$ is invertible
on $\bigoplus L_v$. This also holds separately for dimensions
$d_v-1-l_v$, by the representatives on the other side. Equip
each $E_v$ in cyclic order $1,\ldots,d_v$ with the nonsingular
bilinear form
$$
           \langle e_i-e_j,z\rangle=\sum_{i\le t<j}z_t
                          \quad (i<j).
$$
Take right orthogonal complements for this form. For generic
$L_v$, the two determinants of $D$ on $\bigoplus L_v$ and
$\bigoplus L_v^\perp$ are simultaneously nonzero. Indeed
complementation is a bijection on the respective Grassmannians
and transforms the exterior coordinates linearly up to scale,
by complementary minors after applying the nonsingular form.
The product is a polynomial quadratic in each list of exterior
coordinates. On substituting generic basis matrices it is a
product of two nonzero polynomials.

## Interpolation by noncrossing partitions

We spell out the [noncrossing selection argument](two-orders-of-one-red-and-blue-matching-in-the-free-mother.md#a-noncrossing-selection-lemma)
to specify exactly how it applies to the two copies.

For one cyclic order $Z=(1\ldots d)$ put $E=E_v$. For $P\le Z$
write $E(P)$ for the span of differences inside its cycles.
These cycles are the blocks of a noncrossing partition in
forward order. We have
$$
                        E(P)^\perp=E(P^{-1}Z).
$$
Indeed for successive members $i<j$ of a block the half-open
interval $[i,j)$ is invariant under $P^{-1}Z$, by noncrossing.
These differences span $E(P)$ and the dimensions add to $d-1$.

Every quadratic polynomial in the exterior coordinates of
$l$-planes vanishing on all such $E(P)$ of dimension $l$
vanishes on every $l$-plane. Use the consecutive-difference
basis $e_i-e_{i+1}$ of $E$. Write $p_I$ for the minor on
the increasing $l$-set $I$. Products $p_I p_J$ with
$I\le J$ componentwise span all quadratics on these planes.
Here is a direct proof. Sort the two lists lexicographically
with $I$ first. If $i_s>j_s$, alternate the $l+1$ columns
$i_s,\ldots,i_l,j_1,\ldots,j_s$ across the two determinants,
keeping the other columns fixed. The shuffle sum vanishes
by alternation of $l+1$ vectors of dimension $l$. In every
term other than the original, the first minor has a strictly
smaller sorted index in lexicographic order or vanishes.
Induction proves the span assertion.

For each $I\le J$ open an arc at each $i\in I$, closing one
at each $j+1$ for $j\in J$, by a stack. At a shared position
close before opening. This gives a noncrossing partition
whose consecutive block differences have interval supports,
with left endpoints $I$ and right endpoints $J$ in the given
basis. All nonzero minors have index between $I$ and $J$
componentwise, and both extreme minors are nonzero by
triangularity. Evaluating the spanning products on these
partitions gives a triangular matrix with nonzero diagonal
by inclusion of the intervals $[I,J]$. The assertion follows,
including dimension zero.

Applying this one variable at a time to the nonzero determinant
product gives $L_v=E(P_v)$ for noncrossing $P_v$ at every name.
Set $P=\prod P_v$ and $R=P^{-1}a$. Then $D$ is invertible on
$E(P)$ and $E(R)$. For either permutation the differences span
all differences of words precisely when the graph $H$ is
connected. Since its rank in transposition length is $k$,
the number of edges is the vertex count minus one. This proves
the selection.


## The new permutations

Triple each slot $i$, using consecutive positions $1_i,2_i,3_i$
in its old name rotation. Start with $V$ acting as $W$ on
each of the three copies. Split each enlarged name rotation
into the triples
$$
                      U:\quad(3_i,\ 1_{ai},\ 2_{Ri}).             \tag{2}
$$
These triples are noncrossing in the enlarged rotation. Indeed
shrink each adjacent pair $3_i,1_{ai}$ to a gap after the middle
position $2_i$. The matching of gap $i$ to $2_{Ri}$ on this
alternating circle is noncrossing precisely for $R\le a$. On
one name of degree $d$ the matching times the alternating
rotation has $c(R)+c(R^{-1}a)=d+1$ cycles on these positions,
so every one of the $d$ transpositions splits. The order in
(2) is the inherited order.

Write $o$ for the old fixed slot of $W$. Add one new site
$z$ fixed by $U$ and replace two singleton cycles of $V$ by
$(1_o,2_o,z)$, retaining the pin at $3_o$. We now have both
permutations of type $3^{3k+1}1$.

For the plane condition draw the incidence graph of the name
rotation and its conjugate by $W^{-1}$, with the second rotation
inverted. Equivalently slot $i$ joins its name on the first
shore to the name of $Wi$ on the second, in the indicated
orders. The initial tripling replaces every edge by three
parallel edges. Before splitting rotations, changing the two
pins and adding $z$ replaces the first two parallel pin edges
by one edge and two leaves, still plane. Now split each vertex
according to (2), and on the other shore use the same splitting
under its identification by $V$. A noncrossing partition into
inherited rotations is realized inside a neighbourhood of the
vertex without crossings. Thus $U,B$ satisfy the plane equality
on every component.

## The positive products and connectivity

Name each $U$ triple by its middle slot index. On the three
copies of old slot $i$ the letters in order are
$$
                       x_{Ra^{-1}i},\quad x_i,\quad x_{Ri}.
$$
Compare first and second copies of the nonpin words. In
$H(aR^{-1})$ root the tree at the pin word. The comparisons
force equality around every $aR^{-1}$ cycle. To see this,
remove singleton cycle leaves, which already have equal
values. At a word leaf all corresponding letters except at
most one are equal. Since the two products are both one,
the remaining letters are equal too, in any group. Removing
that slot shortens the incident permutation cycle, using
this equality to bypass the removed slot. Continue toward
the root. Equivalently, at a cycle whose child edges already
have equality, the one remaining equality follows by going
around the cycle. The argument compares no words at the root.
The second and third copies give the same assertion for $R$
by $H(R)$.

Since $(aR^{-1})R=a$, all letters within each old name are
now equal. The nonpin words and the pin at $3_o$ impose
exactly the old group. The letter at $z$ is determined by the
single extra triangle and has no other occurrences. Conversely
the old assignments so extended satisfy all equations, proving
the full group assertion.

This also gives connectivity. The bipartite incidence graph
on $U$ and $V$ cycles is connected. Otherwise the generator
comparisons just made still show all three copies of every
old letter are in the same component. One may see this by
carrying along the component labels instead of group elements
in the leaf argument. At a nonpin word comparison the two
copies have at least two matching component labels by then,
so the components of the remaining positions agree. Thus
the old connected graph gives one component, and $z$ joins
it. To pass to the two shores of the $U,B$ incidence graph,
let $u_X,v_X$ be binary or ternary potentials on the two copies
of each new name, satisfying $u_{[j]}+v_{[Vj]}=0$ for all slots.
Summing around each $V$ cycle puts $u+v$ in the kernel of the
positive exponent test, which is zero because the group is
trivial. Hence the potentials agree up to negation across copies
of each name, so are constant on each shore by the incidence
connectivity just proved. This establishes transitivity and
finishes the two tests.

## Inverting without marks

Undo the new pin triangle by recognizing the unique $U$-fixed
site $z$. Its two successive $V$ images before undoing the
triangle identify $1_o,2_o$ in that order. Remove $z$.
The remaining pair is transitive by the very same comparison
of the three copies (the root now has three pins). Alternatively
the two trees already give transitivity between the words in
each consecutive pair of copies. The copy coordinate modulo
three is preserved by $V$ and advanced by $U$, so the single
known slot $1_o$ determines all three copies. Between
copies one and two, put an arrow from each first slot to the
second slot in its $U$ triple. This is a bijection and on the
original indices it is $Ra^{-1}$. Between the second and third
do the same with the bijection $R^{-1}$.

In either case recover the pairing of copied words by the
following procedure. When two arrows agree in their source
word and target word, these words must be copies of one
original word. Otherwise two different permutation cycles
would join the same two words, or one cycle would meet the
same word twice. Both are forbidden by the tree property.
Furthermore each such arrow connects copies of the **same
slot**. On the original indices no cycle of the permutation
can visit two different slots of the same word, even after
taking first returns. Hence one arrow fixes the entire cyclic
shift between these two copies. Delete that word on both sides,
bypassing the known identification to get the new bijection.
On the old indices this takes first returns. Its incidence
graph is still a forest, obtained by deleting edges of the
tree and empty cycle vertices.

While any nonpin word remains, some nonpin word has at most
one incidence with nonsingleton permutation cycles. Indeed
discard leaf cycle vertices. The remaining cycle vertices
have degree at least two, and at most one word is the pin.
Thus some nonpin word is isolated or a leaf and supplies at
least two matching arrows. The remaining pin is identified
uniquely. Use any deterministic order of available steps,
so no schedule is needed. This identifies the three copies
of every slot and recovers $W$ and then $a$ from $U(3_i)=1_{ai}$.
Thus different pinned input classes have disjoint sets of
unmarked outputs. The claimed count follows by the pinned
basis comparison.

[Checks of the selection, permutations, comparisons and inverse](verify_cubic_generator_expansion.py)

## The imprimitive version at one fixed pair

Omit the extra site and keep all three pins. This gives an
alternative universal restriction in the **same mother**
$C_3*C_3$. Put $d=3k+1$. The $3d$ cosets have three equal blocks.
The first generator advances the block coordinate on triples
and the second acts within the blocks by
$$
                    Q,\qquad QA,\qquad QB .
$$
Here fix one pair $A,B$ on $d$ names generating transitively with
$$
                     c(A)=c(B)=c(A^{-1}B)=k+1.                  \tag{3}
$$
Count $Q$ such that all three entries have type $3^k1$ and
their positive cycle words on the $d$ names present the trivial
group. Let $M_k$ be the maximum over fixed named coefficient pairs.
Then
$$
 M_k\le 1728 d\, S_{72d},\qquad
 S_N\le C^N\max_{0\le k\le12N} M_k.                             \tag{4}
$$
This has the [same multiplier form](three-equal-cycle-types-in-the-imprimitive-mother.md#a-single-variable-at-fixed-coefficients)
as the three-block comparison but no transpositions in any generator.

Indeed the three copies before the pin change preserve the
group by the same leaf proof. The incidence graph is connected
as above. Taking the middle copy first, the two others act
on its names by
$$
          P^{-1} Q P,\qquad R Q R^{-1},
          \qquad Q=W,\quad P=aR^{-1}.
$$
Each pair among the three permutations is transitive. One can
also see this directly from rank. The $d+2$ positive word rows
have rank $d$ and two dependencies from the three equal totals.
If a pair had more than one orbit, summing within an orbit
would give a third dependency. Thus each of the three differences
has at most $k+1$ cycles by the permutation cycle inequality.
Their sum is $d+2$ by the plane equality for the tripled data,
as in the three-block comparison. Hence (3) holds, using
transitivity of the differences from that comparison. The
inverse works with the coordinate given by the ordered blocks.

Conversely (3) is the transitive plane equality for the fixed
coefficients. Thus any passing $Q$ gives the indicated action
by the same three-block calculation. The block coordinate is
intrinsic up to translation, since the character sending
$U$ to one and $V$ to zero modulo three vanishes on the
stabilizer. The joint centralizer of $A,B$ has order at most
$d$, and there are at most $16^d$ coefficient pairs up to
conjugacy by a common full order. Applying the positive return
comparison gives (4).

In fact one can also fix $P,R$ in the reverse count up to
exponential cost. Both have length $k$. The identities
$$
           A=(Q^{-1}P^{-1}Q)P,\qquad B=(Q^{-1}RQ)R^{-1}
$$
are shortest products by (3). Thus $P,R^{-1}$ are prefixes
of $A,B$ respectively (right factors of shortest products
are prefixes too by conjugating the other factor). They
cost at most $4^{2d}$ possibilities. In these coordinates the
unknown $Q$ conjugates two fixed factors to two fixed factors
simultaneously, and both $H(P)$ and $H(R)$ are trees.
