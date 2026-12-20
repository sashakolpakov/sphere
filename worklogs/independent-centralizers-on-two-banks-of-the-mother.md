# Independent centralizers on two banks of the mother

Use rightmost-first permutation composition and put
$$
  \Gamma=\langle a,A,b,B\mid [a,A]=[b,B]=1\rangle.
$$
On $n$ names take any jointly transitive permutations $a,b$.
Choose $A\in C(a)$ and $B\in C(b)$ independently. They may
permute cycles of the same size arbitrarily, with independent
rotation shifts. This specifies a transitive action of $\Gamma$.

For a point stabilizer $H$ use the quotient $G$ by the normal closure
in $H$ of all based first returns of
$$
                  a,\quad b,\quad Ba,\quad bA,\quad bBaA.        \tag{1}
$$
Equivalently, use all cycles at all starting names and all access paths.
The normal generation test uses the commuting relations in $\Gamma$
even when the permutation $A$ or $B$ acts as a cyclewise power.

**Transfer.** The number of these actions with $G=1$, up to
simultaneous renaming, is at most
$$
                             48 S_{40n}.
$$
The size is independent of the shifts and permutations of cycles.
The construction preserves the entire group. When both $A,B$
preserve their respective cycles
individually, triviality requires the cycle lengths of $a$ to have
gcd one and the same for $b$.

## The group on a tree complement

Write $j(i),k(i)$ for the cycles of $a,b$ containing $i$.
Take a spanning tree $T$ of the bipartite multigraph with edges
$i:j(i)\! -\! k(i)$, connected by transitivity. Use a letter $x_i$
per name with $x_i=1$ on $T$, and one letter $C_j,D_k$ per cycle of
$a,b$ respectively. The following are all the remaining relations.
Take the product of the indicated factors in forward order on
every cycle of the indicated permutation.

| Permutation | Factor at $i$ |
| --- | --- |
| $Ba$ | $x_i x_{ai}^{-1}D_{k(ai)}$ |
| $bA$ | $x_i C_{j(i)}x_{Ai}^{-1}$ |
| $bBaA$ | $x_i C_{j(i)}x_{aAi}^{-1}D_{k(aAi)}$ |

To verify the presentation, multiply arrow labels in traversal
order. The pure $b$ returns let us put all $b$ labels at one.
The pure $a$ returns write its labels as $x_i x_{ai}^{-1}$.
Here $x_i$ may be changed by a common right factor on each
$a$-cycle and the remaining site gauge acts by a common left
factor on each $b$-cycle. Rooting at one $b$-cycle and setting
the tree values to one removes both freedoms uniquely.
The commuting squares now say exactly that $A$ labels are
$x_i C_{j(i)} x_{Ai}^{-1}$ and $B$ labels are $D_{k(i)}$.
Reading the three paths gives the table. These are reversible
changes of generators over arbitrary groups.

## The four matchings

Use matchings $1,F,M,R$ between two copies of a set of slots.
On the slots $F,M$ are fixed-point-free involutions. The cycles
of $R$ will be called vertices, and their entries are ordered
cyclically. Each name $i$ gives two vertices $X_i,Y_i$ with
four slots each, ordered $0,1,2,3$. A slot numbered $h$ with
name $i$ at a vertex of type $X$
is written $X_{i,h}$, and similarly at hubs where $i$
is an element of the indexing cycle. Each $a$-cycle has two hub vertices
$L_j,H_j$ and each $b$-cycle another two $L'_k,H'_k$.

Use the following construction twice.

| $r$ | $s$ | lower hub $P$ | upper hub $Q$ | $U$ | $V$ |
| --- | --- | --- | --- | --- | --- |
| $a$ | $A$ | $L$ | $H$ | $X$ | $Y$ |
| $b$ | $B$ | $L'$ | $H'$ | $Y$ | $X$ |

On each $r$-cycle use the order of pairs $(P_{i,1},P_{i,0})$
in $r^{-1}$ order, and $(Q_{i,1},Q_{i,0})$ in $r$ order.
A hub slot is paired as follows.

| Slot | $F$ partner | $M$ partner |
| --- | --- | --- |
| $P_{i,0}$ | $U_{i,0}$ | $V_{i,0}$ |
| $P_{i,1}$ | $U_{i,1}$ | $V_{ri,3}$ |
| $Q_{i,0}$ | $U_{i,2}$ | $V_{rsi,2}$ |
| $Q_{i,1}$ | $U_{i,3}$ | $V_{si,1}$ |

For each $i\in T$ add two edges common to $F,M$, inserting a
new slot at each end.

* Edge $e_i$ goes between $L_{i,1},L_{i,0}$ and between
  $X_{i,0},X_{i,1}$.
* Edge $f_i$ goes immediately after $L_{i,0}$ and between
  $Y_{i,3},Y_{i,0}$.

Both $(R,F)$ and $(R,M)$ are connected plane rotations.
Before the additions, each component of $F$ on the vertices
is a pair of hubs joined through the vertices $U_i$, each
connection doubled on both sides. Each double edge contributes
a digon by the opposite slot orders. Removing the duplicates
and suppressing the intervening bivalent vertices gives two
oppositely ordered lists of the same links. This also works
with just one name. For $M$ the lower pair is
$(P_{i,0},P_{r^{-1}i,1})$ at $V_{i,0},V_{i,3}$ and the upper
pair is $(Q_{i,0},Q_{ri,1})$ at $V_{rsi,2},V_{rsi,1}$. The
upper hub of an $r$-cycle $J$ now pairs with the lower hub of
the cycle $sJ$. The orders are still opposite because $s$ sends
one cyclic order to the other by commutation with $r$. The
components of $M$ are thus still indexed by their lower hubs.
The same digon and list count applies.
In $F$ each $e_i$ adds a digon next to slot $L_{i,0}$ and
each $f_i$ joins components along $T$. In $M$ the roles are
reversed. In either case adding a digon increases the edge and
face counts by one each. A bridge joins two components and
decreases the face count by one. This proves both assertions.

## Checking the quotient and the inverse

Use [plane pair elimination](a-double-star-of-four-element-orbits-in-the-free-mother.md#recovering-the-unrestricted-count)
after contracting the matching $1$. Trivialize $R,M$ arrows.
The $R,F$ chart then writes the $F$ arrow from a slot at vertex
$v$ to a slot at $w$ as $h_v^{-1}h_w$, for one potential per
vertex with one common left factor pinned. The remaining returns
alternate $F$ and $M$ steps. Each alternating circuit gives two
readings inverse up to cyclic order, since the $F$ edges have
inverse labels on reversal. We read the $F$ steps from $X,Y$
towards the hubs, including on the common edges.

Write $x_i=h_{X_i}^{-1},y_i=h_{Y_i}^{-1}$ and write the hub
letters with the same names as their hubs. The slot-zero circuits
say
$$
                    x_i L_{j(i)} y_i L'_{k(i)}=1.
$$
The common edges say $x_i=y_i=L_{j(i)}^{-1}$ on $T$.
Thus $L_{j(i)}=L'_{k(i)}$ on that tree. Pinning one lower hub
sets every lower hub to one. Now $x_i=1$ on $T$ and $y_i=x_i^{-1}$
everywhere. Rename the upper hubs $C_j,D_k$.

The first two steps $MF$ from an $X$ slot $1,3,2$ go to
$Y_{ai,3},Y_{Ai,1},Y_{aAi,2}$ respectively. The next two
return to the same slot number at $X$ with index
$Bai,bAi,bBaAi$ respectively. Reading both $F$ labels gives
exactly the three factors of the table. This establishes
the claimed isomorphism.

There are $16n+4|T|$ slots. Since $|T|=c(a)+c(b)-1$, this is
at most $20n$. To count at a single size, one can instead
put $e_i,f_i$ only on the tree and pad the two rotations to
$20n$ slots as follows. For each $i\notin T$ add one parallel copy
of each of $e_j,f_j$ for some fixed $j\in T$, using opposite
orders at the two ends of each bundle. Each
added edge contributes a digon to each chart and repeats an
existing equation. The common parallel bundles are recognizable
by their endpoints and can be reduced to one edge apiece.

Here is the inverse using named colours and shores only. After
contracting $1$ and suppressing any padding, the edges on which
$F,M$ agree form disjoint stars with centres $L_j$ of degree
at least two and ends of degree one. They identify all $L_j$
because $T$ spans. Remove those edges and their slots. The
$F$ neighbours of the $L_j$ are the $X$ vertices and the $M$
neighbours are the $Y$ vertices. At each $X$ vertex the two
consecutive slots going to $L$ by $F$ are $0,1$ in that order.
Thus at every lower hub the $F$ partners identify slots
$0,1$ of each pair and the $M$ partner of slot zero identifies
$Y_i$ and its slot zero from $X_i$. This reads all local
numbers, both permutations $a,b$ from the lower hubs, and
both $A,B$ from the $M$ partners of the upper slots numbered
one. The unpadded input also recovers $T$. The
[four-colour criterion](mother-group-permutation-coordinates.md#the-exact-sphere-subset)
and the 48 choices of colours and shore prove the stated bound.
With $|T|=t$ fixed the unpadded bound is $48 S_{32n+8t}$.

For $|G|=d<\infty$ the four-colour graph has a regular
$d$-sheet lift obtained by multiplying by the based group labels
in $G$. The lift is connected because based walks give all of
$G$. Each two-colour return lifts with the same length. Its
lifted quotient is trivial, since the kernel downstairs consists
exactly of products of conjugates of these returns, all of which
lift. Recovering the base coloured graph requires the deck group.
On a connected coloured graph an automorphism preserving colours
is determined by one image, so there are at most $(40nd)^d$
choices for its $d$ elements. Thus the number of actions with
$|G|=d$ is at most $48(40nd)^d S_{40nd}$.

## Scalar obstruction and a passing class

Put $g=\gcd\{|J|:J\text{ an }a\text{-cycle}\}$. Map $a,B$
to $1,-1$ respectively in $\mathbb Z/g$ and $A,b$ to zero.
Every return in (1) vanishes. If $B$ moves a $b$-cycle
through an orbit of length $d$, at a name there one has
$B^d=b^p$ for some $p$. The loop $B^d b^{-p}$ maps to $-d$.
With all access paths allowed, the image of $G$ thus contains
the subgroup generated by these residues. In particular if $B$
fixes even one $b$-cycle, $G$ surjects to $\mathbb Z/g$.
Interchanging $a,A$ with $b,B$ gives the other obstruction.

For an example with no restrictions on the individual degrees,
take an incidence tree admitting a perfect matching, use any
cyclic orders at its vertices for $a,b$, and put $A=B=1$
as permutations. All $x_i$ are pinned. The first family of
products now reads the neighbouring $D$ letters at each $a$
vertex, and the second reads the neighbouring $C$ letters at
each $b$ vertex. Contracting the perfect matching gives a tree.
For the first family orient each nonmatching edge from its
$a$ end to its $b$ end after contraction. At a sink the unique
remaining letter is the matched $D$ and dies. Delete sinks in
succession. Reverse orientations to do the same for $C$.
This kills the whole group.

[Direct permutation, cycle, label and inverse checks](verify_commuting_banks.py)
