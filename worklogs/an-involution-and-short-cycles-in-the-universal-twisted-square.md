# A single unknown matching suffices in the flag mother

In the [pure square theorem](universality-of-the-pure-twisted-square-in-the-flag-mother.md)
one can simultaneously impose $Y^2=1$ and exclude all cycles of $Z$
except 2- and 3-cycles. The only unknown is then a partial matching.
Here is the resulting growth criterion, entirely on permutations
and free words.

Take two prefixes $Y,Z$ of the numerical full cycle on $n$ names,
with these cycle restrictions and $\langle Y,Z\rangle$ transitive.
Count the involutions $B$ (fixed points allowed) satisfying
$$
              B Y B= Z B Z^{-1} .                              \tag{1}
$$
Require the cycle lengths of $BZ$ to belong to
$\{12,13,14,15,16,18,19,20,21\}$. Assign a free letter to one end
of each pair of $B$, its inverse to the other end and 1 to fixed
points. Denote the values by $a_i$. Impose **one relation per pair**,
reading either end first,
$$
               a_i a_{Zj}=a_{Zi}\qquad (j=Bi\ne i).             \tag{2}
$$
Keep only matchings for which (2) presents the trivial group.
If $b_n$ is the maximum count over the specified fixed pairs of
prefixes (zero if none), there is an absolute $K$ with
$$
      b_n\le48n S_{6n}\quad(n\ge3),\qquad
      S_N\le K^N \max_{360N\le n<420N} b_n .
$$

Indeed $D=BZ$ and $Y=DBD^{-1}$ give (1) and are equivalent to
$D^2=YDZ$ with $Y$ involutive, since $B=DZ^{-1}$ is conjugate
to $Y$. In the square words set $a_i=x_{Z^{-1}i}$, obtaining
$a_i a_{ZBi}=a_{Zi}$. This kills every fixed letter and at a
pair the two equations give $a_j=a_i^{-1}$ and just (2).
Thus the first bound is the three-block reading bound at $6n$
tetrahedra. For the converse we refine the two-tree argument so
every insertion fixes a new name in $B$.

## Changing the witnesses of the complementary matching

Use the notation, node labellings and dart numbers of the pure
square theorem. Choose $(a,b,c,d)$ in rank order $(3,0,2,1)$.
Choose trees on the AC and BD graphs, and match their respective
non-tree edges by the complementary tree lemma. Each matched pair
has a witnessing chamber on one of the two shores.

We can arrange that **every witness is white**, changing the
AC tree in the process. Indeed $\mathsf C$ is a rank-two
residue, an old triangle. It has exactly two incident AC edges
counted with multiplicity, the two occurrences of the triangle in
the tetrahedra. This is also true for paired faces of the same
tetrahedron. The $b,d$ moves run through all six orders in a
single occurrence, and $a$ switches occurrences.

Suppose a black chamber witnesses a match of a non-tree AC edge
with a non-tree BD edge. At the corresponding $\mathsf C$ vertex
the other AC edge must belong to the tree, making this vertex a
leaf. Move the witness across $a$. This preserves BD and
$\mathsf C$, changes AC to the other incident edge and changes
the shore. Exchange the two AC edges in the tree, reattaching
that leaf. At most one witness uses each such $\mathsf C$
vertex, and an AC edge has just one $\mathsf C$ endpoint, so the
exchanges are independent. The new matching still has a witnessing
chamber for each pair. The parity condition was only needed to
find the initial matching.

## Insertion I throughout

The table specifies the index at which to apply insertion I of
the pure square proof. Its letter and row indices coincide.
The endpoints follow from the node labels by taking the heads and
tails, respectively, of $i$ and $Di$.

| Use | Dart | Letter | Row |
|---|---:|---|---|
| Every AB | 23 | C, AB | AB, B |
| Every CD | 11 | A, CD | D, CD |
| Each BD tree edge | 5 | CD, BD | D, B |
| Each AC tree edge | 8 | A, C | AC, CD |
| Each matched pair, at its white witness | 26 | BD, A | D, AC |

In the letter graph the AC tree is unchanged. The AB and CD
vertices each attach to it once by 23 and 11, then each BD
vertex attaches once by 5 or 26. In the row graph the BD tree
is unchanged. The AB and CD vertices attach by 23 and 11 and
every AC vertex then attaches by 8 or 26. Thus these are both
spanning trees. By row deletion and the insertion argument the
new square has a transitive pair of prefixes and trivial group.

Choose the $b$ paths used for 11 and 8 disjointly. Each CD label
occurs on two $b$ paths since $a,b$ commute, and each AC label
occurs on three since $b,d$ change ranks 0 and 1. Each path
belongs to at most two requested sets, so Hall's condition holds.
Every insertion is after a dart at a degree-two node, at most
once there. Indeed the positions after which names are inserted
in $C$ are the partners by reversal of the chosen darts, hence
$22,10,4,9,27$ in table order. The only two which could use
the same node are 10 and 9 on a single $b$ path. This proves
the restrictions on $Z$, conjugate to the new $C$. The reversal
$B$ only acquires fixed names.

The [four old $D$ circuits](universality-of-the-pure-twisted-square-in-the-flag-mother.md#a-fixed-list-of-permitted-cycle-lengths)
project to $ad,ab,bc,cd$ with return lengths on a shore
$2,2,2,3$. Both 23 and 26 occur in the first circuit.
Its two white chambers carrying 26 have the same $\mathsf C$
label, since $a,d$ preserve that label. At the corresponding
face the final AC tree uses at least one of the two incident
edges. Distinct 26 witnesses use distinct non-tree AC edges.
Thus there is at most one insertion of type 26 on the whole
circuit. Even allowing both 23 slots gives length at most 21.

One may in fact choose at most one 23 per $ad$ circuit. Each
$\mathsf{AB}$ label occurs on three black $d$ paths by the
$cd$ return, each offering one 23 slot. Any $h$ requested
labels therefore meet at least $3h/2$ different $ad$ circuits,
since each circuit contains just two such slots. Hall's theorem
gives the choice. It does not interfere with the earlier choices
since 22 has its own subdivision node. The $ad$ length is then
18 to 20. The $ab$ circuit can receive 8 and 5 on each of its
two traversals, giving length 12 to 16. The $bc$ circuit receives
at most one 11 per traversal, giving length 18 to 20. The $cd$
circuit has no insertion and length 18.

The same $o-1$ new indices are used. The inverse still marks
only a bounded number of types on $O(N)$ names, so the upper
inequality for $S_N$ follows by exactly the prefix count in the
pure square proof. In fact there are precisely $180N$ pairs in
the matching $B$, one per original reversal in the thirty-dart
substitution on $12N$ black chambers.

[Checks of both trees, the matching equation and the two
presentations](verify_involution_square_trees.py)
