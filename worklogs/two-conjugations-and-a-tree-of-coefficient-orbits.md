# Two conjugations and a tree of coefficient orbits

Work in the free mother and its subgroup
$$
      \Gamma=F(C,V,W),\qquad
      L=\langle C,R,S\rangle,\qquad
      R=VWV^{-1},\qquad S=W^{-1}CVC^{-1}W .
$$
These also arise from the [two permutation chains](one-relator-mothers-from-two-permutation-chains.md)
of length two. Here $C$ can have **any cycle type**. Compose
permutations rightmost first and write $c$ for cycle count.
For a transitive action of $L$ on $n$ names require
$$
              c(R)+c(S)+c(RC^{-1})+c(CS)=2n+2.                 \tag{1}
$$
Count its extensions to $\Gamma$ with point stabilizer $H$ satisfying
$$
                       H=\langle\!\langle H\cap L\rangle\!\rangle_H.
                                                                    \tag{2}
$$
Write $E_n$ for the maximum count for one fixed named coefficient
action, **restricting $R,S$ to involutions**, with fixed points
allowed. For an absolute $K$,
$$
 E_n\le 576n S_{24n},\qquad
 S_N\le K^N\max_{360N\le n<630N} E_n.                            \tag{3}
$$
The first inequality holds without the involution restriction.
The second can even require one of the two operations on matchings
below to act as the identity on the incoming labelled matching.

## Two triangles on each name

Give $V,W$ outgoing labels $x_i,y_i$ multiplying in traversal order.
After pinning a Schreier tree in $L$, killing all arrows of $C,R,S$
gives the quotient in (2). In fact their based loops generate
$H\cap L$ since $L$ is transitive. The labels of $C$ are one and
the remaining relations are exactly
$$
                   y_i x_{Wi}=x_i,\qquad
                   y_i x_{C^{-1}Wi}=y_{Si}.                    \tag{4}
$$
These follow from $VW=RV$ and $CVC^{-1}W=WS$.

Use the [signed word count](a-single-walk-group-in-the-three-layer-action.md#arbitrary-words-and-triangles)
in the six-return mother $F(t,p,q)$ at length $6n$. Read the
two left sides of (4) followed by the inverse right sides. At the
source of $x$ take its occurrences in order
(first row positive, first row negative, second row positive).
At the source of $y$ take (first row positive, second row positive,
second row negative). Reverse both orders at the targets.

For the turn graph write $A_i,B_i$ for the target and source of
$x_i$, and $F_i,G_i$ for the target and source of $y_i$. The links
in traversal order are
$$
 \begin{array}{lll}
 F_i B_{Wi},& A_{Wi} A_i,& B_i G_i,\\
 F_i B_{C^{-1}Wi},& A_{C^{-1}Wi}F_{Si},& G_{Si}G_i .
 \end{array}
$$
Contract $B_iG_i,F_iB_{Wi},A_{C^{-1}Wi}F_{Si}$. Every name
of a $B$ now gives one vertex, with $G_i,F_i,A_i$ at
$i,Wi,CVi$ respectively, since $WSW^{-1}=CVC^{-1}$.
Deleting the contracted ports and concatenating their remaining
orders gives the following rotation, where inverse names denote
incoming ports.
$$
       (U,U^{-1},C^{-1},S,S^{-1},C),\qquad U=CRC^{-1}.
$$
Here the $U$ step is $A_i$ to $A_{Wi}$. The link followed by
rotation has two single-type returns of counts $c(R),c(S)$
and two double-type returns of counts $c(C^{-1}U),c(CS)$.
This proves connectivity and the plane equality by (1).

In the recovery choose the image of one specified incidence out
of $12n$. The contracted graph with its six port types is fixed
by the coefficients. Its expansion before matching the opposite
ends of the letters is also fixed. At each vertex the three
contracted links join the four types in the same tree with the
displayed rotations. Thus one incidence identifies the whole graph.
Pairing $G_i$ with $F_i$ reads $W$ and pairing $B_i$ with $A_i$
reads $CV$. The signed word count allows at most $48$ readings
before choosing the incidence. This proves the first inequality.

## Two operations on a matching

Now take $R,S$ involutive. Set
$$
       Q=RSR,\qquad D=C^{-1}SR,\qquad C=RQD^{-1}.
$$
For an involution $P$ define
$$
                   \Theta_P(B)=P B P B P .
$$
Use this on matchings with labels as well. A matching has
inverse labels at paired names and identity labels at fixed names.
Coefficients have identity labels throughout. For
$J=\Theta_P(B)$ its outgoing label at $i$ is
$x_{Pi}x_{PJi}^{-1}$, where $x$ denotes the labels of $B$.
Indeed $PJ=B P B P$.

The entire test is one unknown matching $V$ with
$$
             D^{-1} V D=\Theta_Q(\Theta_R(V)),                   \tag{5}
$$
followed by the requirement that (5) forces every label to be one
over every group. To see this, the two original conjugations
force both labelled $W,V$ to be matchings, since they are
conjugate to bare involutions. Thus $W=V R V$ and
$C V C^{-1}=W S W$. Conjugating the latter by $RS$ gives (5)
since $\Theta_R(V)=R W R$. The argument reverses, and all the
relations among labels are retained.

An equivalent coefficient test uses a tree. Make one class of
vertices out of the joint orbits of $D,R$, and a second class out
of those of $D,Q$. Give each $D$ cycle an edge between its two
orbits. Require the graph to be a tree and each of these pairs
to have plane equality on every orbit.

Indeed $C,R,S$ and $D,R,Q$ generate the same group, so connectivity
is transitivity. Also $C^{-1}R=DQ$, $C^{-1}S=DR$.
Writing $o_P$ for the number of orbits of $D,P$, (1) becomes
$$
                    \sum_{P=R,Q}(c(P)+c(DP))=2n+2.
$$
Each summand is at most $n-c(D)+2o_P$, while connectivity gives
$o_R+o_Q\le c(D)+1$. Equality is required throughout and suffices.

## Embedding every twisted square with involutory coefficient

Start from the [one matching theorem](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
on $m$ names, with $Y$ an involution, $Z$ given and $B$ the
unknown matching. Its exact condition is
$$
                           BYB=ZBZ^{-1}
$$
on permutations and then on labels. At the start $Zi$ the
label equality is $x_{Zi}x_{ZBi}^{-1}=x_i$, as in that theorem.
Set $R=Y,\ D=Z^{-1}Y,\ V=B$. The equation is
$J=D^{-1}VD$ with $J=\Theta_R(V)$. The pair $D,R$ is connected
and plane, since $c(Y)+c(Z)+c(Y^{-1}Z)=m+2$.

Choose one end of each transposition of $J$ and add one fresh
fixed name per chosen end, fixed under $D,R,V$. Let $Q$ swap
the chosen ends with their fresh names and fix the rest. Then
$\Theta_Q(J)=J$ even for arbitrary labels on $J$. On each
three-name path the labels on the exchanged ends of $J$ are
unchanged by the formula above, and all other labels are one.
The coefficient tree has one central $D,R$ vertex and one
$D,Q$ vertex per original $D$ cycle. Each fresh name gives a
leaf at the corresponding $D,Q$ vertex. Each $D,Q$ component
is plane by deleting those leaves. Hence (1) holds.
Equation (5) on the given matching reduces to the original
equation on labels with all fresh names fixed.

The number of added names is at most $m/2$. For fixed $Y,Z$
there are at most $2^m$ choices for the subset of selected
ends. Within each choice, number the new names in order of
the selected ends. This fixes $D,R,Q$ and hence $C,R,S$.
Restriction recovers the entire original matching. Applying
the converse of the one matching theorem proves (3).

## Pairing cycles in the order-three case

Impose $(RV)^3=(QV)^3=1$. Then $\Theta_R(V)=\Theta_Q(V)=V$
as permutations, so (5) means exactly $DV=VD$. One can therefore
choose $V$ by pairing equal-length $D$ cycles with one offset per
pair. On a cycle left alone one can take the identity or, at even
length, a shift by half its length.

For $P=R,Q$ the components of $P,V$ are singletons, common
pairs, paths on three names, or alternating circuits on six names.
Give each $V$ pair one coordinate and use its negative on the mate.
Let $M$ have a column for each common pair and each six-name
circuit of either type. Use the signed coordinate of the pair
in the first case, and the signed sum on one $PV$ triple of
the circuit in the second. Thus $M^t x$ is the list of these
linear forms. Let $A$ be the signed permutation taking $x_i$
to $x_{Di}$ on pair representatives.

The full real character space of (4) is exactly
$$
                        Ax=x,\qquad M^t x=0.                  \tag{6}
$$
In fact the label update by $\Theta_P$ is the identity on paths.
On a common pair it multiplies by $-2$. On a circuit orient
the pairs by picking the three names of one $PV$ triple. Then
the output at each name is minus the sum at the other two.
The update preserves the perpendicular space to the all-ones
vector pointwise and multiplies that vector by $-2$.
Thus neither update can decrease norm. Equality with $Ax$
forces both updates to preserve norm, proving (6).

The same calculation over arbitrary groups gives a quotient with
one letter per exchanged pair of $D$ cycles, and one involutory
letter per half-turn. Use constant labels along each $D$ cycle,
inverting on its paired cycle. Impose a cube relation at each
common pair, and one product of the three labels in $PV$ order
on each circuit. Indeed at $i$ the output is
$x_{(PV)^{-1}i}^{-1}x_{PV i}^{-1}$, so these relations make both
updates fix the labels. They suffice even if the two types use
different orientations of some pairs. A half-turn then uses
a constant equal to its own inverse.

## The second tree and the number of independent triples

Let $d=c(D)$ and suppose $h$ pairs of its cycles are exchanged.
On the $o_P$ vertices of type $P$ in the coefficient tree form
a graph $B_P$ with an edge per exchanged pair of cycles, joining
their two $P$ endpoints. Write $o'_P$ for its component count,
including isolated vertices. Orient each edge by the chosen
order of the two cycles, the same on both sides. On identifying
each pair in the coefficient tree, merge its endpoints of like
type. The graph that remains has $o'_R+o'_Q$ vertices and
$d-h$ edges.

If (2) holds, **this graph too is a tree**. The six-name circuits
of each type must span the full cycle space of $B_P$ over
$\mathbb F_3$, of dimension
$$
                     h-o_P+o'_P=o_{\bar P}-o'_{\bar P},          \tag{7}
$$
where $\bar P$ denotes the other type. The two spaces in the
same $h$ coordinates must be complementary.

Indeed, in the preceding quotient take values in $\mathbb F_3$.
The half-turns vanish and common pairs give no constraints.
A $PV$ triple reads a closed walk on $B_P$, since $P$ steps
remain at a vertex. Steps within a single $D$ cycle contribute
zero. The two sets of walks must have joint rank $h$. But
the graph after identification is connected, giving
$o'_R+o'_Q\le d-h+1$. Thus
$$
          h\le \sum_{P=R,Q}(h-o_P+o'_P)
             =2h-d-1+o'_R+o'_Q\le h .
$$
All equalities follow. In particular one can test candidate
pairings by their two orbit graphs before solving any equations
in a nonabelian group.

### Splitting the quotient over groups

Suppose there are no half-turns and the second tree condition
holds. For each $P$ use $B_P$ with its circuit walks and common
pair cubes. Pin a spanning forest, and call the resulting group
$G_P$. The constant-label quotient above is exactly
$$
                               G_R * G_Q.
$$
To prove this, take the disjoint union of $B_R,B_Q$ and add all
the original tree edges between their vertices. For every exchanged
pair impose the square going along the $R$ edge, across the second
tree edge, back along the $Q$ edge and back across the first tree
edge. Keep all circuit and cube relations in both graphs.

Pinning the original tree just identifies like edge labels, giving
the stated quotient. Instead pin the two spanning forests and
one tree edge per edge of the second tree. This is a spanning
tree by contraction. Pin changes preserve the group by multiplying
edge labels on the left and right with inverse changes of vertex
coordinates along the new tree, which conjugates closed products.
Every square now solves for its own single unpinned tree edge.
Those edges occur nowhere else, leaving the indicated free product.

[Checks of the rotations, labelled operations, character space and embedding](verify_two_conjugations.py)
