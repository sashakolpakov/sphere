# Common trees for opposite pairs of the free mother

Take a contracted action of $F_3$ with matchings $1,A,B,C$ on
$n$ names and the six returns. Products act rightmost first.
For a passing action the three pairs are transitive with
$cX+cY+c(XY^{-1})=n+2$, and
$$
                    cA+cB+cC=n+2.
$$
Here $c$ counts cycles. For the existence argument the return
quotient need only have zero additive quotient over **one** field.
See the [contracted tests](removing-every-parallel-class-in-the-free-mother.md).

Put $F=BA^{-1}$, $D=CB^{-1}$ and $a=cA=cD$, $b=cB$, $d=cC=cF$.
Use $|X|=n-cX$ and write $U\le F$ for $|U|+|U^{-1}F|=|F|$.
Then there is a prefix
$$
                U\le F,\qquad |U|=a-1,\qquad
                UA,\ UD\text{ both full cycles}.                  \tag{1}
$$
The same conclusion holds after any permutation of the four
matchings followed by normalization. No enlargement of the action
or bound on cycle lengths is needed.

## A determinant on the opposite cycles

Form the $a$ by $a$ matrix $L$ with rows the cycles of $A$ and
columns the cycles of $D$. Acting on functions constant on $D$,
it gives
$$
                 (Lg)_I=\sum_{i\in I} (g(i)-g(Fi)).
$$
Its row and column sums vanish. Every cofactor is nonzero over
the field in the hypothesis. In particular every cofactor is
$\pm1$ over the integers for a pass of the full group test.

In fact the absolute cofactor agrees with the absolute determinant
of the pinned positive cycle matrix for the following change of
reference, including when that determinant is zero. Take $B$ as
reference and name sites at the target ends. This gives the triple
$B^{-1},AB^{-1},CB^{-1}$, that is $B^{-1},F^{-1},D$. The six returns
are unchanged up to basis, conjugation and direction. In its
[positive presentation](matching-layers-in-the-prism.md#relation-to-the-contracted-free-mother)
the first two lists have exactly the solutions
$$
               z_i=h_i h_{B^{-1}i}^{-1}=h_i h_{F^{-1}i}^{-1}
$$
for $h$ constant on $A$ cycles, modulo a common right multiplier.
Indeed the difference of the first two permutations is
$B^{-1}F=A^{-1}$, and the pair is transitive at equality. The third
list imposes the products of these $z_i$ on the $D$ cycles.
In additive notation these are exactly $L^\top h$.

For the integer determinant delete one cycle equation from each of
the first two lists. The deleted equations follow from the remaining
ones and the $D$ list by summing. Those retained from the first two
lists give a surjection onto their integer row coordinates, since
the incidence graph of the two lists is connected and a spanning
tree gives a unit minor after deleting just one vertex. Its kernel
with these **two** rows deleted has one extra coordinate, the sum
of all $z_i$. Replace one $D$ row by the sum of that list to impose
that coordinate. Now the first two complete lists have been imposed
with one redundant row dropped. They have a unit minor as above,
and the formula for $z$ gives an integral basis for their kernel by
setting one $h$ value to zero. What remains is $L^\top$ with one
row and one column removed. This proves the determinant equality.
Over any field the same elimination proves nonsingularity under
the additive hypothesis. For a full pass apply this at every prime.

## Choosing the same joins twice

Partition the cycles of $F$ arbitrarily into $S,T'$. Write
$r_A(S)$ for the rank of the graph on the $A$ cycles with all
within-cycle pairs of $S$ as edges, and similarly for $D,T'$.
Take $g$ invariant on $D$ and constant on each member of $T'$.
The vector $g(i)-g(Fi)$ is supported on $S$ and has sum zero
separately on each member of $S$. Summing on the $A$ cycles
therefore lands in a space of dimension $r_A(S)$. The domain
has dimension $a-r_D(T')$ and the only kernel is the constants.
Consequently
$$
                        r_A(S)+r_D(T')\ge a-1.                    \tag{2}
$$

Apply the [common tree and uncrossing argument](stabilizing-positive-cycle-words-in-the-middle-coefficient.md#a-simultaneous-tree-split)
with the $F$ cycles in their given order and projections to $A,D$.
For any partition of the chords into two classes at least one
class connects all sites on each cycle. Thus (2) supplies the
two graphic rank inequalities in sum for every partition of the
chords. The exchange argument gives a common spanning tree and
minimizing the sum of the weights $s(l-s)$ for separations $s$
on cycles of length $l$ removes all crossings. Rotating the
components of this selected forest in the order of $F$ gives
a prefix $U$. Both projected trees join at each step, proving (1).

## Two cyclic orders of the same pair of prefixes

This is the same pair of full orders as in the
[complementary selection for arbitrary cycles](two-orders-of-one-red-and-blue-matching-in-the-free-mother.md#arbitrary-cycle-lengths-and-complementary-choices)
after changing the reference. The proof above uses a single
opposite-cycle matrix, and below the remaining group is read
directly on the orbits of the two prefixes.

Write
$$
             R=U F^{-1},\qquad P=UA,\qquad Q=UD.
$$
Then
$$
 U,R\le P,Q,\qquad |R^{-1}U|=|R|+|U|,\qquad
                 |U|=a-1,\quad |R|=b-1.                          \tag{3}
$$
Indeed $U^{-1}P=A$, $U^{-1}Q=D$, $R^{-1}P=B$ and
$R^{-1}Q=F D$ conjugate to $C A^{-1}$. Their cycle counts
give all four prefix conditions. The length identity follows
from $R^{-1}U=F$ and $U\le F$.
The inverse is
$$
           A=U^{-1}P,\qquad B=R^{-1}P,\qquad C=U^{-1}Q R^{-1}P.
$$
When $P$ is the numerical order, $U,R$ together admit at most
$16^n$ choices by noncrossing partitions. Only $Q$ remains to
be chosen. To test it one can use (3), $cC=d$ and the following
single group condition. Give each orbit of $\langle U,R\rangle$
a group value $f(i)$. Require that in every group
$$
      \prod_{i\text{ along }J} f(i)f(Pi)^{-1}=1
         \quad(J\text{ a cycle of }C)
       \quad\Longrightarrow\quad f\text{ constant}.              \tag{4}
$$

To prove the equivalence, (3) makes the $F$ cycles precisely the
joint orbits of $U,R$. Expand $R^{-1}U$ in shortest transpositions.
Every step joins components since the length is additive. Thus
$A,B$ together preserve no proper nonempty set, since they generate
$F$ and any invariant set is then preserved by $U$ and $P=UA$.
Their pair equality follows from (3). In the positive presentation
on $A,B,C$ the first two lists therefore give exactly the edge
values $f(i)f(Ai)^{-1}$ on the cycles of $AB^{-1}=F^{-1}$, by
the [two-list elimination](matching-layers-in-the-prism.md#relation-to-the-contracted-free-mother).
These are the values in (4) since $U$ fixes $f$. This proves
necessity and gives triviality of the positive presentation in
the reverse direction.

In that direction the three lists have $n+2$ rows by $cC=d$.
Their binary rank is $n$, so every pair is transitive, since
a disconnected pair would give additional dependencies. The
other two pair equalities follow from $CB^{-1}=D$ and
$CA^{-1}=D F$, with cycle counts $a,b$. The contracted
dictionary now gives the full return test.

Let $J_n$ maximize the number of successful $Q$ at fixed $P,U,R$
as in (3),(4), with $P$ numerical. For $T_n$ contracted passes
up to simultaneous conjugacy we get
$$
                   J_n\le n T_n,\qquad T_n\le 16^n J_n.
$$
For the first inequality the fixed $A,B$ allow only $n$ renamings
by transitivity, and $C$ recovers $Q$. The second follows from
(1) and (3). One may restrict to $d\le\lfloor(n+2)/3\rfloor$ in
the maximum by putting the smallest of the initial three counts
at $C$, with an additional factor of at most six in the second
bound. Thus (4) needs at most $d-1$ free letters after one
normalization.

[Checks of the cofactors, common joins and two-order inverse](verify_opposite_common_trees.py).
