# Computing a noncrossing matching with one moving return

Use the [one moving return](imprimitive-registrations-in-the-klein-square-mother.md#one-moving-return-of-the-common-rotation)
of the Klein mother $\Gamma=(C_2\times C_2)*\mathbb Z$.
A fixed base of eleven squares realizes the equation
$$
                 T M^{-1} T M^3=(M F)^3                         \tag{1}
$$
on $m$ sheets. Here $F,T$ are bare, $T F$ is full and
$|T|+|F|=m-1$ in transposition length. Require that over every
group, assigning labels to the arrows of $M$ subject to (1)
forces all labels to be one. Products of permutations act
rightmost first. Labels multiply in traversal order.

This equation has a solution with trivial labels for every
trivalent tree in the construction below. With a linear increase
in the number of sheets the numerical $M$ can therefore contain
any prescribed noncrossing partial matching. The coefficient
$T$ records the fixed sites of the enlarged matching. This
construction does not give an unbounded count at fixed $F,T$.

## The base and the exact test

Number the blocks from zero through 43. Use $A$ and $Z$ given
by bitwise XOR with $1$ and $2$ respectively. The twelve cycles
of $H$, in order from zero, are
$$
\begin{array}{llll}
 (2,42,39,38,36,26,24)&(0,30,27)&(6,3,25,28)&(1,4,34,31)\\
 (10,7,29,32)&(5,8,35)&(9,12,33)&(14,11,13,16)\\
 (18,15,17,20)&(22,19,41)&(23,43)&(21,37,40).
\end{array}
$$
The two pairs $H,A$ and $H,Z$ are transitive, and $H A,H Z$
have twelve cycles each. These are direct small permutation checks.
Use trivial transports except
$$
         h_{24}=T F,\quad z_{24}=F,\quad z_{26}=F^{-1},
                 \quad z_{36}=T,\quad z_{38}=T^{-1}.
$$
Both lift pairs are transitive since $h_{24}$ gives the full
return on cycle zero. The only possibly moving returns of $H Z$
are on the singletons $24,36$. Indeed the other two changed steps
lie at the end of the cycle
$$
                  (2,30,6,34,10,35,9,13,17,41,23,37,38,26)
$$
and contribute $(T F)F^{-1}T^{-1}=1$. The returns of $H$ and
$H A$ are identity except for one full cycle each. Thus (3) of
the one-moving-return calculation holds for all three rotations.

Let $g_i$ denote the registration on $H$ cycle $i$, normalizing
$g_0=1$. The root labels are killed by one pin since the root
return is full. The following list gives the equation directly,
also for labelled permutations. Read a circular sequence from
left to right, naming its twelve positions from zero:
$$
  M^{-1},F^{-1},M^{-1},F^{-1},M^{-1},F^{-1},
                   M,M,M,T,M^{-1},T .                           \tag{2}
$$
Position $i$ goes between turns $i$ and $i+1$ modulo 12.
Use the forward direction for a positive letter and the reverse
direction for a negative letter to give the directed edge of
the underlying generator. Add two reference edges $12,13$ at
turn zero, both loops, with transports $F,T$ respectively.
All edges of (2) have transport one.

The squares compare consecutive entries of the following linear
lists, taking the lists in this order:
$$
 \begin{array}{c|l}
 M&0,2,4,6,7,8,10\\
 F&12,1,3,5\\
 T&13,11,9 .
 \end{array}
$$
In square $j$, starting at $j=0$, slots $4j,4j+1$ are the
tails of its two edges, $4j+2,4j+3$ the heads. This reads
exactly the turns in the displayed $H$ cycles. Choosing the
second edge of every square gives the tree of positions $1$
through $11$. On an edge $a\to c$ of transport $z$, commutation
in the lifted square compares the value $g_c^{-1} z g_a$ with
that of the other edge. Hence the value is common to each list.
It is $F,T$ on the last two lists by the reference loops. Denote
its value on the first list by $M$.

If the signed entry of (2) is $X_i$, its turn equation is
$g_{i+1}=g_i X_i^{-1}$. Thus all $g_i$ are determined from turn
zero and conversely they exist exactly when $X_{11}\cdots X_0=1$.
This is (1). The substitutions are inverse over arbitrary
label groups. The base itself passes, as $F=T=1$ reduces
(1) to $M^2=M^3$. At fixed $F,T$ the
[forgetting bound](imprimitive-registrations-in-the-klein-square-mother.md#the-cost-of-forgetting-the-blocks)
therefore bounds the number of passing $M$ by
$48(44m)^2 S_{88m}$.

## An explicit family of solutions

Take $3q$ sites in one $F$ cycle, $q\ge1$. On them take an
involution $M$ with $Q=M F$ consisting of triples, and suppose
the graph with those triples as vertices and the two-cycles of
$M$ as edges is a tree. A site fixed by $M$ is called a leaf.
There are $q+2$ leaves since $q-1$ pairs are used. Add one
auxiliary site $i'$ per leaf $i$, fixing it in $M,F$.
Let $T$ exchange each $i,i'$ and fix all other sites.
Then $T F$ is full, $|T|+|F|=m-1$, and (1) holds since $T$
commutes with $M$, both are involutions and $Q^3=1$.

Write $h_i$ for the label on the $M$ arrow starting at $i$.
At $i'$ relation (1) reads
$$
                       h_{i'}^3 h_i^{-1}=h_{i'}^3 .
$$
Thus all leaf labels are one. At a moving main site $i$, the
left label is $h_i h_{M i}$, as the next two factors cancel.
The right label, using $F=M Q$, is
$h_{M Q i}h_{M Q^2 i}h_{M i}$. Setting $v_i=h_{M i}$ gives
$$
                      v_{M i}=v_{Q i}v_{Q^2 i}.                 \tag{3}
$$
For each tree edge use either direction starting at a triple.
The value at its destination end is the product of the other
two values at the starting triple. These values are either
leaves or values arriving from smaller subtrees on that side
of the edge. Induction on the size of that side gives identity
at every destination end. This treats both directions and
never interchanges two factors. At a leaf $i$ the remaining
equation has left label $h_i^3 h_{i'}^{-1}$ and right label
one, giving $h_{i'}=1$. This proves the full group test.

## Any prescribed noncrossing matching

Let $F_0$ be a full order on $q$ original names and $M_0$ a
noncrossing partial matching, treated as an involution. Put
$Q_0=M_0 F_0$. Insert two fresh sites $a_i,b_i$ after every
original $i$ in $F_0$, forming $F$. Start $M$ with $M_0$
and fix all fresh sites. At this stage $M F$ has, in place
of each $Q_0$ cycle $(i_1,\ldots,i_d)$, the cycle
$$
                    (i_1,a_{i_1},b_{i_1},\ldots,i_d,a_{i_d},b_{i_d}).
$$
For this cycle write $a_j^*=a_{i_j}, b_j^*=b_{i_j}$. Add the
following $d-1$ pairs to $M$, indexed from $t=1$ through $d-1$:
$$
 \begin{array}{ll}
   (a_j^*,a_{d+1-j}^*)&t=2j-1,\\
   (b_j^*,b_{d-j}^*)&t=2j .
 \end{array}                                                   \tag{4}
$$
They are nested in the displayed order, with endpoint distances
$3(d-1),3(d-2),\ldots,3$. Each successive left multiplication
of $M F$ splits off a triple and retains the shorter nested
interval in the other cycle. Thus all final cycles are triples,
also for $d=1$ with no insertion.

Noncrossing gives $c(Q_0)=1+|M_0|$. Hence the number of pairs
in the resulting $M$ is $|M_0|+q-c(Q_0)=q-1$. The graph on
the $q$ triples is connected since $M,Q$ generate $F$ on the
main sites, so it is a tree. The preceding solution uses
$4q+2$ sheets in total and restricts to $M_0$ on the original
ones. For using (1) as a word equation, further sheets fixed
by $F,T,M$ give only $h_i^2=h_i^3$ there. The full-return
hypothesis on the entire sheet set is needed separately when
applying the counting inequality.

[Checks of the fixed base, the word substitutions and the tree solution](verify_noncrossing_klein_generator.py)
