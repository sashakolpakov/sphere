# Two changing turns suffice for all positive presentations

Use the free mother on $x,y$ and the three words, in traversal order,
$$
                     x,\qquad y,\qquad x y x^{-1} y^{-1}.
$$
Compose permutations rightmost first and multiply labels in traversal
order. The [lift at turns](sheet-permutations-at-the-turns-of-a-free-mother.md)
will change only the closing turn of $x$ and the turn from $y$ to
$x^{-1}$ in the commutator. The first change is a matching and the
second is one full cycle. Every transposition splits a current return
in the sense of the [excess test](excess-sheet-changes-and-the-first-return-group.md).
The group after the changes can be any group presented by the positive
systems below, with its given presentation recoverable.

## Input

Take $n\ge1$ occurrences. Let $X$ advance each positive cyclic word,
and let $V$ rotate the occurrences of each letter at its source.
Use the opposite order at the target. Set $C=XVX^{-1}$.
Require
$$
               \langle V,C\rangle\text{ transitive},\qquad
               2c(V)+c(CV^{-1})=n+2.                          \tag{1}
$$
Here $c$ counts cycles including fixed points. Index each turn by
the occurrence it enters. The turn graph then has source rotations
$V$ and target rotations $C^{-1}$, since the turn entering $i$
leaves $X^{-1}i$. Thus (1) says exactly that this rotation is
connected and plane.

The input group has one letter $z_{[i]_V}$ per $V$-cycle and
one product of these letters in each $X$-cycle. There is no
balance or degree assumption. Put
$$
                    r=n+1-2c(V),\qquad q=n+r .
$$
Here $r$ is the cycle rank of the turn graph and $n\le q\le 2n-1$.

## From the turn graph to a full commutator

Choose any spanning tree of the graph of $V,C$ cycles, with one
edge $i$ between the two cycles containing $i$. For each of the $r$
edges $i$ outside the tree, add a new site $i'$ fixed by $X$ and
$V$. Extend $C$ accordingly. On the $q$ sites put
$$
 \begin{split}
         a&=\prod_{i\text{ outside the tree}}(i\ i'),&
         U&=a X,\\
         B&=U V U^{-1}=a C a^{-1},&
         D&=B V^{-1}=U V U^{-1} V^{-1}.
 \end{split}                                                   \tag{2}
$$
The incidence graph of $V,B$ is a tree. Each removed edge now
gives two leaves, one at each old endpoint. Consequently $D$ is
a full cycle. Indeed, expanding the stars of the two rotations into
trees of transpositions gives a connected graph of $q-1$
transpositions on $q$ sites, so every multiplication joins two
cycles.

Write $|P|=q-c(P)$. We have
$$
                        |a|+|a^{-1}D|=q-1.                     \tag{3}
$$
In fact $a^{-1}D=C a^{-1} V^{-1}$. Deleting each $i'$ simply
undoes its insertion between the old $V^{-1}$ and $C$ steps
through $i$. The number of cycles is the **old** $c(CV^{-1})=r+1$
by (1). Thus $a$ is a noncrossing matching in the full order $D$.

Let $x,y$ act by $U,V$, respectively. They are jointly transitive
since they generate $D$. Take the two changes
$$
  \delta_{\text{pure }x}=a^{-1},\qquad
  \delta_{y\text{ to }x^{-1}}=D,                               \tag{4}
$$
all others identity. In particular the commutator change is
**after** the positive $y$, before following the inverse $x$.
The three modified word actions are
$$
              a^{-1}U=X,\qquad V,\qquad
              V^{-1} U^{-1} D V U=1.                          \tag{5}
$$
Before the change the last action is $V^{-1}U^{-1} V U$,
conjugate to $D^{-1}$ by $V^{-1}U^{-1}$. Thus it was full.
The first action $U$ inserts each $i'$ before $i$ in its old
$X$-cycle. The two changes increase the number of return cycles
by $r$ and $q-1$, respectively. Their total transposition length
is $r+q-1$, so every step splits, and the excess is $j=r$.

## Explicit plane calculation

Write $x^-,x^+$ for source and target, likewise for $y$.
Number the six occurrences from zero in the displayed word list.
Use source orders $(0,2,4)$ and $(1,5,3)$ and reverse target
orders. The base is a plane rotation of $K_4$.

Change names at $x^+$ only, taking old $i$ to $a^{-1}i$.
Now both pure links are identities. Contract all their copies.
At the contracted $x$ vertex the remaining four turns, in rotation
order, are the ones after $y^{-1},x^{-1},y,x$ in the commutator.
The $y$ vertex has the opposite order. Read each matching **from**
$x$ **to** $y$, reversing a turn when necessary. The four resulting
permutations are
$$
                       1,\quad 1,\quad D^{-1}a,\quad a .
$$
The consecutive differences $M_{k+1}^{-1}M_k$, including the closing
difference, have lengths
$$
                    0,\quad |a^{-1}D|,\quad q-1,\quad |a|.
$$
The third is full since it is a conjugate of $D^{-1}$. Thus the
graph is connected. Following a rotation circuit over to $y$ and
back gives exactly a consecutive difference or its inverse. The
circuit count is therefore $4q-2(q-1)=2q+2$ by (3), as needed
for $2q$ vertices and $4q$ edges. The contractions removed only
nonloop edges, preserving connectivity and Euler sum. This
checks the prescribed lift before contraction as well.

## Exact group on the arrows

Use the general fixed lift, so the changes have identity labels.
Equivalently, gauge the turn graph along a spanning tree, use
its remaining link letters with the rotation circuit returns,
and then eliminate those link labels as in the
[general lift proof](sheet-permutations-at-the-turns-of-a-free-mother.md#general-fixed-lifts).
This uses the circuit returns for the coefficients, beyond
minimum total length.

In the original coordinates let $u_i,v_i$ be the labels of the
$x,y$ arrows leaving $i$. The pure words give products of $u$
on $X$ and of $v$ on $V$. By (5), $D V U=U V$, so each commutator
gives
$$
                 u_i v_{U i} = v_i u_{V i}.                    \tag{6}
$$
Iterate (6) around a $V$-cycle. The product of the $v_i$ there is
one, hence the product of the $v_{U i}$ in the same order is
also one, by cancellation of the initial $u_i$. These are exactly
the $B$-cycle products. The tree of $V,B$ forces all $v$ to one
by removing leaves. Equation (6) now identifies $u_i=u_{V i}$.
The $X$-fixed new sites give $u_{i'}=1$, and the remaining pure
products give precisely the input presentation. Conversely every
solution of that presentation assigns these $u$ and $v=1$, so
these eliminations give an isomorphism over arbitrary groups.

## Recovery and the growth question

Let $P_q$ count passing input pairs $(X,V)$ up to simultaneous
renaming with the indicated value of $q$. Here passing means
that the input group is trivial. Choose one tree per input.
Then
$$
                          P_q\le 576q\, S_{24q}.                 \tag{7}
$$
Indeed the [walk transfer](a-single-walk-group-in-the-three-layer-action.md)
uses $6q$ occurrences in the one-vertex convention and allows
at most 48 readings. For each reading choose the image of one
specified lifted incidence among $12q$ incidences. This determines
the projection onto the base $K_4$ by following rotations and
turn reversals in the connected lift. The coefficients need
not be supplied.

Identify the $x^-$ and $y^-$ sites using the unchanged turn after
$y^{-1}$. Following a generator pairing from its source and then
its pure turn gives $X$ and $V$ on this same set. The added sites
are precisely their common fixed points if $q>1$. Indeed an old
common fixed point would be an isolated edge in the connected
input graph. For $q=1$ no site is added. Deleting the added sites
therefore recovers the input up to renaming, proving (7).

In the other direction, the
[positive presentation reduction](positive-presentations-and-binary-planar-rotations.md)
supplies a subset of these inputs sufficient for all one-vertex
counts. A system with $g=N+1$ letters of degree three and $k$
of degree two there has $n=3g+2k$, $r=g+1$, and $q=4g+2k+1$.
Choosing compatible rotations for each word list therefore gives
$$
                S_N^{(1)}\le \sum_{k=0}^{N+1}P_{4(N+1)+2k+1}.
$$
Together with the [one-vertex reduction](../sphere-reduction.md)
this shows that the full exponential versus superexponential
question persists when (4) are the only changing turns, all
changes split, and the original commutator acts transitively.

[Permutation, rotation, group and inverse checks](verify_two_turn_positive_systems.py)
