# Square relations in the seven-word mother

Use two nonempty sets of stations $I,J$ with $n=|I|+|J|$ and a set of
$d\ge2$ colours. A square $e=(i,j;\{c,c'\})$ uses $i\in I$, $j\in J$
and two different colours. Fix
$$
                        E=(n-1)(d-1)
$$
squares. Distinguish different occurrences, even when they have the same
four corners. At each of the $nd$ station and colour pairs $(u,c)$
give a cyclic order $\omega_{u,c}$ of the incident squares.

Use the following local tests. A pair of rotations $\alpha,\beta$ on
a nonempty set of $k$ symbols is **plane** if on each joint orbit of
size $l$ the three cycle counts of $\alpha,\beta,\alpha\beta$ restricted
to that orbit sum to $l+2$. Permutations compose rightmost first.

* At station $u$ join the two colours of each incident square. Require
  this graph on all colours to be connected and plane with the given
  orders. The permutations here are the cycles $\omega_{u,c}$ on
  incidence slots and the involution exchanging the two ends of each
  edge.
* At colour $c$ join the two stations of each incident square. Require
  this bipartite graph on all stations to be connected and plane using
  the given orders on $I$ and their reversals on $J$. On the incident
  squares write $\alpha_c$ for the product of the orders on $I$ and
  $\beta_c$ for the product of the orders on $J$, both before reversal.
  The tested pair is $(\alpha_c,\beta_c^{-1})$.

In particular all $nd$ incidences are nonempty. Use **both** of the
following presentations over ordinary groups.

1. Give $(u,c)$ a variable $V_{u,c}$. Set the variables on any spanning
   tree of the complete bipartite graph between stations and colours to
   one. Impose one equation per square
   $$
              V_{j,c}V_{i,c}=V_{j,c'}V_{i,c'}.                      \tag{1}
   $$
2. Give the two colour occurrences of $e$ inverse values
   $z_{e,c}=z_{e,c'}^{-1}$. Use the equations
   $$
                 \prod_{e\in\omega_{u,c}}^\longrightarrow z_{e,c}=1
                       \qquad\text{at every }(u,c).               \tag{2}
   $$

Call the system successful if both presentations give the trivial group.
The first presentation has $E$ unpinned variables and $E$ relations.
The second has $E$ variables. It may have redundant relations.

Let $D_E$ count successful systems up to arbitrary renaming within each
of the four sets $I,J$, colours and squares, preserving the orders.
Then
$$
                 D_E\ \le\ 2^{6E}\,1152\,54^{96E}\,
                                       S_{20736E}.                 \tag{3}
$$
In particular, unbounded $\log(1+D_E)/E$ suffices for a superexponential
lower bound. No common cyclic order on the stations or on the colours
is part of the input.

## A common extension of the two rotations

Let $\alpha,\beta$ be permutations of $k$ symbols with transitive
joint action and
$$
            c(\alpha)+c(\beta)+c(\alpha^{-1}\beta)=k+2 .
$$
There is a full cycle $L$ satisfying
$$
           c(\rho)+c(\rho^{-1}L)=k+1
                  \qquad(\rho=\alpha,\beta).                      \tag{4}
$$
Here $c$ counts cycles, including fixed points. The displayed
hypothesis holds at each colour since $\alpha^{-1}\beta$ and
$\alpha\beta^{-1}$ have the same cycle count.

Start $\gamma=\alpha$. While $\gamma$ has more than one cycle,
choose two symbols in a single cycle of $\gamma^{-1}\beta$ but
different cycles of $\gamma$. They exist since otherwise $\beta$
would preserve each $\gamma$ cycle. Joint transitivity persists
because each new $\gamma$ partition coarsens the old one. Multiply
$\gamma$ on the right by their transposition. This merges two cycles
of $\gamma$ and splits one of $\gamma^{-1}\beta$. At the end put
$L=\gamma$. The number of steps is $c(\alpha)-1$, so $L$ is at
transposition distance exactly $c(\alpha)-1$ from $\alpha$ by the
cycle-count lower bound. Also
$c(L^{-1}\beta)=c(\alpha^{-1}\beta)+c(\alpha)-1=k+1-c(\beta)$.
This proves (4).

For either $\rho$ a shortest transposition sequence from $\rho$ to $L$
consists entirely of joins. Consequently if the products of assigned
letters around all $\rho$ cycles are one, the product around $L$ is
one too. A join concatenates two cyclic shifts of the old words, which
works without assuming commutativity.

## Local permutations

Use four slots per square, written $x_{e,c},r_{e,c}$ for each of its
two colours. On these $4E$ slots define $H,P,Q$ as follows.

* $H$ exchanges $x_{e,c},r_{e,c}$.
* $P$ has the $\omega_{i,c}$ cycles on the $x$ slots at $i\in I$
  and the $\omega_{j,c}$ cycles on the $r$ slots at $j\in J$.
* $Q$ exchanges the two $x$ slots of each square. On the $r$ slots at
  colour $c$ it uses $L_c^{-1}$ for a common extension (4) of
  $\alpha_c,\beta_c$.

Write $P'=HPH^{-1}$. The pair $(P,Q)$ is plane. On the $x$ slots
its orbits are the station graphs at $I$. On the $r$ slots it has
one orbit per colour, with rotations $\beta_c,L_c^{-1}$. Likewise
$(P',Q)$ is plane with the station graphs at $J$ and the colour
orbits with rotations $\alpha_c,L_c^{-1}$. This is the reason for
the opposite senses at the two sides in the colour test.

## The group calculation on two layers

Here is a general calculation for permutations $P,Q,H$ of any finite
slot set with $(P,Q)$ and $(P',Q)$ plane. Write $\mathcal A(i)$ and
$\mathcal B(i)$ for the respective orbits of slot $i$. Form a
bipartite graph on the two sets of orbits, with edges directed from
the first side to the second. Use the following edges and names.

* Each $Q$ cycle supplies $U_i:\mathcal A(i)\to\mathcal B(i)$.
* Each $P$ cycle supplies $V_i:\mathcal A(i)\to\mathcal B(H i)$.

The subscript can be any slot in the indicated cycle. Assume the
graph is connected. This is equivalent to transitivity of $P,Q,H$.
Indeed a path using the $V_i$ edge and the reverse of $U_{H i}$
connects the first-side orbits of $i$ and $H i$. Each orbit on
either side is contained in one joint $P,Q,H$ orbit.

On two layers numbered 0 and 1 take the following action of the
[seven-word mother](all-finite-quotients-of-the-commuting-register-mother.md#independent-permutations-on-the-two-sheets-of-the-sign).
The permutations $a,b$ are $P$ on layer 0 and $Q$ on layer 1
respectively, fixing the opposite layer pointwise. Use $h=H$ on
both layers, interchange layers by $T$, and set $y=h^{-1}T$.
This is a transitive action with $[h,y]=1$. Its return quotient
for
$$
             a,\ b,\ h,\ T b,\ T a,\ T b a,\ h a h^{-1}T b
$$
is trivial if and only if both systems below force all values one.

* Pin the edges of a spanning tree of the orbit graph to one and
  require
  $$
       \prod_{i\in D}^\longrightarrow V_i^{-1}U_{H i}=1
                                    \qquad(D\text{ an }H\text{ cycle}).       \tag{5}
  $$
* With $z_i$ constant on $H$ cycles, require all forward $P$ products
  and all backward $Q$ products of the $z_i$ to be one.

To prove the criterion use arrow labels in any group, multiplying
in traversal order. As in the
[based label calculation](dual-equations-for-the-commuting-registers.md#based-arrow-labels),
triviality means every admissible assignment can be made trivial
by changes of coordinates. A label $l$ on $i\to j$ changes to
$d_i^{-1}l d_j$. One may fix the coordinate at one site because
a common conjugation preserves the all-one assignment.

The $h$ products allow all $h$ arrows to be made trivial. Since $T$
commutes with $h$, labels on $T$ from either layer are now constant
on $H$ cycles. Use the remaining coordinates to make the forward
layer change $0\to1$ trivial. Write $z_i$ for the return label
$1\to0$. Further coordinate changes preserving this normalization
are the same on the two layers and constant on $H$ cycles.

Write $A_i$ for the label on $P$, $B_i$ for that on $Q$, and
$D_i=B_i z_{Q i}$. The fixed arrows of $a,b$ have trivial labels.
The other returns impose the following products, in forward order.

| Word | Cycles on slots | Factor at $i$ |
|---|---|---|
| $a$ | $P$ | $A_i$ |
| $b$ | $Q$ | $B_i$ |
| $T a$ | $P$ | $A_i z_{P i}$ |
| $T b$ | $Q$ | $D_i$ |
| $T b a$ | $QP$ | $A_i D_{P i}$ |
| $h a h^{-1}T b$ | $P'Q$ | $D_i A_{H^{-1}Q i}$ |

The last four words swap the layers, so their squared first steps
on a chosen layer give exactly the displayed cycles and factors.
For example the last word starts on layer 1, takes $Q$ and the
return layer change, then applies the transported $P$ on layer 0.
Its second step starting on layer 0 has trivial label.

The $a,T b,T b a$ products give potentials $f_i$ with
$A_i=f_i^{-1} f_{P i}$ and $D_i=f_i^{-1} f_{Q i}$. The $P'$
products of $A_{H^{-1}i}$ follow from $a$, so the second plane
pair gives $g_i$ with $A_{H^{-1}i}=g_i^{-1}g_{P'i}$ and
$D_i=g_i^{-1}g_{Q i}$. This uses the
[two-permutation normalization](dual-equations-for-the-commuting-registers.md#fixing-the-two-permutations)
on each orbit. In brief, a potential on each separate cycle exists
by the pure products. The discrepancies form edge labels on the
bipartite graph of cycles. The mixed products are the face products.
After normalization on a spanning tree, its complement is a dual
tree by the plane count, so leaf removal kills all discrepancies.

Consequently $U_i=g_i f_i^{-1}$ is constant along $Q$ and
$V_i=g_{H i} f_i^{-1}$ along $P$. The equation
$$
                         f_{H i}=U_{H i}^{-1}V_i f_i
$$
gives (5) by iterating and inverting. Independent left factors on
$f$ and $g$ in their respective orbits change each edge value $W$
to $\beta_{\rm end} W\alpha_{\rm start}^{-1}$. This permits all
spanning-tree pins, uniquely up to simultaneous conjugation.

If the first test succeeds, take $U=V=1$. Now $f=g$ is $H$-invariant.
Change coordinates by $f_i^{-1}$ on both layers, making $A=D=1$.
The remaining $T a$ and $b$ products are precisely the second test
since $B_i=z_{Q i}^{-1}$. This proves sufficiency.

Conversely a solution of (5) supplies $f$ by the displayed recurrence
and $g_i=U_i f_i$. Their differences supply $A,D$. With $z=1$ and
$B=D$ every product in the table holds. A change making all labels
one would allow constant potentials on each orbit, so the original
$U,V$ could have been made one by the orbit factors. For pinned
values this forces them all one. A solution of the second test
alone gives an assignment with $A=D=1$, $B_i=z_{Q i}^{-1}$.
The return label of $T^2$ is $z_i$, which can only change by
conjugacy. Thus both tests are necessary.

## Specializing the two tests

For the square system the two sides of the orbit graph consist of
$I$ and one left vertex per colour, and $J$ and one right vertex
per colour. Its edges are
$$
 \begin{array}{ll}
 U_e:i\to j, & U_c:c_{\rm left}\to c_{\rm right},\\
 V_{i,c}:i\to c_{\rm right},&
 V_{j,c}:c_{\rm left}\to j .
 \end{array}
$$
The $U_c$ together with any tree of the station and colour incidences
form a spanning tree, proving connectivity. The $H$ pair at $e,c$
gives
$$
                    V_{i,c}^{-1} U_c V_{j,c}^{-1} U_e=1.
$$
With the indicated pins this is $U_e=V_{j,c}V_{i,c}$, so eliminating
$U_e$ gives (1). This also proves independence of tree choice.

The second test uses one $z_{e,c}$ per $H$ pair. The $x$-slot
transpositions of $Q$ impose the inverse condition. The $P$
products are exactly the $\omega_{u,c}$ products. The remaining
backward $Q$ products on the $r$ slots follow from the $\beta_c$
products by (4). This proves (2).

## Recovery and the entropy test

There are $8E$ sites. From an unlabelled action mark layer 0 using
one choice per $T$ pair and recover $P,Q,H$ by the layer
identification. Mark the $x$ slots using one choice per $H$ pair.
These two sets of marks have at most $2^{6E}$ possibilities.
The $Q$ cycles on the $r$ slots recover the colours and those on
the $x$ slots recover the squares. The $H$ pairs match these two
types of occurrence. The station sets are recovered as the orbits
on $x$ of $(P,Q)$ and $(P',Q)$ respectively. Their first rotations
give exactly the input cyclic orders. Applying the seven-word count
with $m=8E$ proves (3).

One simple sufficient construction uses two three-vertex paths.
Use stations $0,1,2$ with $1\in J$ and colours $a,b,c$ in that
order. Take the four squares
$$
 (0,1;ab),\quad(0,1;bc),\quad(2,1;ab),\quad(2,1;bc).
$$
At $(1,b)$ use the order $(1,2,4,3)$ on these four occurrences.
All other orders have size at most two. The local graphs are paths
or paths with doubled edges. Pin every incidence at station 1 and
the other two incidences of colour $b$. Each equation (1) kills
one of the four remaining variables. In (2) the four corner orders
of length one already suffice.

The [checker](verify_square_relations_seven_words.py) constructs
the common cycles, both plane pairs and the action. It verifies
the two small presentations and the original based return words
by reversible group eliminations on the example. It also checks
an interlaced order that fails planarity and a system with a repeated
square that passes the two plane tests but has nonzero binary
nullity. The elimination routine supplies certificates when it
succeeds. Its failure alone would give no conclusion about a group.
The entropy test requires a growing family of inequivalent systems.
