# Two perfect involutions and three active roles in the free fibre

Use the [free fibre on twelve modular blocks](a-free-fibre-on-the-twelve-modular-blocks.md)
with generators $x_0,x_1,x_2$, cyclic indices, and
$$
       r_i=(x_i x_{i-1})x_{i+1}(x_i x_{i-1})^{-1},\qquad
       L=r_0r_1r_2 .
$$
The group $W$ of a transitive action is a point stabilizer modulo
all based first returns of $x_0,x_1,x_2,L$. Permutations compose
rightmost first. In a table of paths we list the steps and multiply
group labels **in traversal order**.

**Theorem.** A connected plane signed system of total word length
$u>0$ with opposite orders at each letter has a transfer to
$48u$ names preserving its presented group exactly. In the free
fibre $X_0,X_1$ are perfect matchings and $X_2$ is an involution
moving precisely half the names minus two. There are six equal roles in a
regular $S_3$ quotient as in the
[cycle divisor test](cycle-divisors-in-the-free-modular-fibre.md).
The action of $X_2$ is nontrivial on just three roles.
For native signed lists every component of the two perfect
matchings has exactly 72 sites.

Let $D_n$ count triples of this form up to simultaneous renaming,
requiring $W=1$. With $g=N+1$ the transfer gives
$$
                 S_N^{(1)}\le D_{144g}.
$$
Here $S_N^{(1)}$ counts unmarked one-vertex spheres up to
combinatorial isomorphism. In the other direction $D_n$ is
bounded by the whole passing free-fibre inventory in the linked
theorem. Thus the two perfect matching restriction still includes
the one-vertex lower-bound problem at linear cost.

## Signed slots and even multiplicities

Write $\lambda$ for rotation at the signed poles of the letters,
$\mu$ for pairing the slots of each occurrence and $p$ for the
turns joining each exit to the next entry. Each pole is one cycle
of $\lambda$. The involution $\mu$ exchanges distinct opposite
poles, with $\mu\lambda\mu=\lambda^{-1}$. To read a signed word,
start at an entry, read its pole, cross $\mu$ then $p$ and repeat.
The other direction gives the inverse word up to cyclic order.
The input requires $p,\lambda$ transitive and plane.

Double each occurrence with copies 0 and 1, keeping both matchings
within each copy. Replace each entry in its pole by copies in order
$0,1$ and its mate by copies in order $1,0$. This works also when
the occurrence is negative. The opposite orders persist. Every
turn has opposite orders of its copies at its two ends, so it adds
one two-cycle of the face permutation while keeping the old face
successors on the other copies. Connectivity persists and the
rotation remains plane. Each old word has simply been repeated.
Use $p,\lambda,\mu$ henceforth for this system on $m=4u$ slots.
All cycles of $\lambda$ have even length and
$$
             c(p\lambda)=m/2+2-c(\lambda).                       \tag{1}
$$

Take an involution $q$ pairing the slots noncrossingly within each
$\lambda$ cycle, except for two fixed slots, so that $p,q$ form
one alternating path. To construct it, start with any such local
noncrossing matchings without fixed slots. If there is more than
one alternating circuit, some consecutive slots of one rotation
lie on distinct circuits by transitivity of $p,\lambda$. Pair
these slots together and pair their former mates together.
This merges two circuits and preserves noncrossing. Indeed the
new short chord has consecutive ends, and any remaining chord
separating the two former mates would have separated one from
its old partner. Continue to one circuit and delete one $q$ pair.
Hence
$$
             c(q\lambda)=m/2-1+c(\lambda).                       \tag{2}
$$
In (2) each chord of a noncrossing matching splits one cycle of
the local rotation. This follows by removing an innermost chord
first, allowing fixed slots between its ends.

## Three matchings on two layers

On two copies of the $m$ slots take
$$
   A(i,e)=(i,1-e),\qquad B=p\oplus q,\qquad
   C=\mu\oplus\nu,\qquad \nu=\lambda\mu .
$$
The two parts of $C$ pair opposite poles and are involutions
without fixed points. The $A,B$ edges, omitting fixed sites,
form a path since contracting the $A$ pairs gives the $p,q$ path.
Consequently $R=AB$ is full. Put $P=CAC$. From layer zero to
one $P$ acts by $\lambda$, and on the way back by $\lambda^{-1}$.
Therefore
$$
     c(RP)=c(q\lambda)+c(p\lambda^{-1})
           =c(q\lambda)+c(p\lambda)=m+1 .                      \tag{3}
$$
The second equality uses that $p$ is an involution.

## The six roles

Use roles $0,1,2$ and $3,4,5$, each holding the $2m$ names
of the preceding construction. Let $X_0$ pair $i$ to $3+i$
for $0\le i<3$ by the identity transport. Let $X_1$ pair
$i$ to $3+((i+1)\bmod3)$ by the identity except for the
step from 2 to 3. Its transport $H$ is the path $C,A$, that
is $H=AC$ in permutation notation. Reverse transports are
inverses. Finally $X_2$ acts within the roles by $A,B,C,1,1,1$
respectively. This action is transitive because the five bare
role pairs connect the copies and $A,B$ are transitive.
There are exactly two fixed sites of $B$ and none of $A,C$.
The components on the first two colours follow the six-role
cycle with transport $H$ or its inverse. Since $H$ exchanges
layers and $H^2=AP$ restricts on layer zero to $\lambda$,
a pole of original degree $d$ gives an $H$ cycle of length
$4d$ and a component of size $24d$. Native letters all have
degree three.

For the group calculation impose the pure returns first.
Fixed slots then carry trivial labels, and across every
transposition the two labels are inverse. Pin the five bare
role pairs over every name. This leaves the labelled matchings
$A,B,C$ and independent labels on the transport $H$. In the
table write $h$ for traversal of this transport. Reading $L$
from the indicated role gives the following paths, with
identity steps omitted.

| Role | Path | After eliminating $h$ |
| --- | --- | --- |
| 0 | $A C h$ | empty |
| 1 | $B h h^{-1} h A$ | $B C$ |
| 2 | $C h B$ | $A B$ |
| 3 | $h^{-1} B C A$ | $A C B C A$ |
| 4 | $h^{-1} C h A h^{-1} B$ | $A C A C B$ |
| 5 | $A B h^{-1} C$ | $A B A$ |

The role-zero action is the identity, so its individual returns
force the labelled $h$ to equal the path $C,A$. The other rows
reduce using only inverses. The rows conjugate to a single
matching are already pure. The product $A B$ also has
trivial returns since the $A,B$ edges form a path. The remaining
paths are $B,C$ and $A,C,A,C,B$. The latter has permutation $B P A$ and gives the
same returns as $R P=A B P$ by cyclic shift. Conjugating, inverting
or cyclically shifting a word changes only access paths and
orientation in these first-return tests.

## The exact group

Pin the remaining tree, namely the $A,B$ path. The labelled
$R$ is now bare. The returns of $R P$ force all the labelled
$P$ arrows to be bare. To see this, make one vertex for each
$R P$ cycle and one edge per $P$ pair joining the cycles of
its ends. This graph is connected since $R$ is full, and by
(3) it has $m+1$ vertices and $m$ edges. Each cycle equation
reads the incident $P$ labels once, with inverse readings at
the two ends. Leaf elimination on this tree proves the claim.

Write $z_v$ for the label on $C$ from $v$, with
$z_{Cv}=z_v^{-1}$. Bare $P=CAC$ says $z_v z_{ACv}=1$,
equivalently $z_v=z_{Pv}$. Applying this also at $Cv$ gives
$z_v=z_{Av}$. Conversely these constancies and the inverse
rule suffice. Thus the labels agree across layers and are
constant precisely as required on the $\lambda$ cycles,
with inverse values at opposite poles.

The returns of $BC$ on the first layer are now exactly the
signed words, with each occurrence reading the pole of its
entry slot. The returns on the second layer have permutation
$q\nu$. Here $q$ stays within each pole and $\nu$ changes
to its opposite. The labels alternate between a letter and
its inverse around each cycle of even length, giving the
identity. These are all the equations. The eliminations use
only trees and free word operations, so they give an isomorphism
of groups.

## Inverse and count

An equivariant projection to the fixed regular six-role action is
unique with the prescribed role pattern. Indeed two projections
differ by a permutation of the roles commuting with the action.
One can send the image of a chosen name to any other role by
such a permutation by regularity, and that one image determines
the projection by transitivity. But role 1 alone has exactly two
$X_2$-fixed sites. Roles 0 and 2 have none, and the other
roles each have $2m>2$. Thus the commuting permutation fixes
role 1 and is the identity.

The five bare pairs now identify the roles canonically with role
zero and recover $A,B,C$ as the first three $X_2$ actions.
Require $A$ to switch layers and $B$ to preserve them. The two
$B$-fixed sites belong to layer one, so the $A,B$ path determines
the layers uniquely. Identify layer one with layer zero by $A$.
This gives $p,q,\mu,\nu$ and $\lambda=\nu\mu$.

With $\lambda$ supplying the poles and $\mu$ pairing them,
following $p\mu$ recovers the signed cyclic words
up to inversion, cyclic shifts and signed permutations of the
letters. Each multiplicity is twice the original one, so
halving multiplicities recovers the input list, even if old
words repeated. No choice of copies or of the construction
history of $q$ needs to be stored. If the original rotations
are required as well, $(1,0)$ versus $(0,1)$ need not be
guessed. On each even pole there are at most two ways to divide the
cyclic order into consecutive pairs. Mark the correct one by
a bit per pole and collapse the pairs.

For the count only the list is needed. Use the
[native signed list and inverse](../sphere-whitehead-presentations.md)
after choosing one tree per input. Its total length is
$3g$ and the connected plane pole orders are opposite. The
calculation gives $6\cdot2\cdot4\cdot3g=144g$ sites and
at most one input list per triple. This gives the
stated bound.

[Checks of the role paths, words, two matchings and inverse](verify_three_active_roles.py)
