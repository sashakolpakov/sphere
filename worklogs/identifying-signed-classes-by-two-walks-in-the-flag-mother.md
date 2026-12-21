# Identifying signed classes by two walks in the flag mother

In $\Gamma=A_4*_{C_3}S_3$ use the
[transposed flag action](binary-components-of-ternary-returns-in-the-flag-mother.md#transposition-on-the-original-flag-count).
The supplied permutation $\sigma$ has two cycles per letter, the poles.
The turns $\kappa$ pair their ports. We seek the matching $\lambda$
reversing the orders on paired cycles. The alternating words have
length at most three and the signed exponent matrix has full column
rank after the initial disclosures. The argument below also works
with arbitrary supplied turns and cyclic alignments. All signs refer
to the direction of crossing.

We can require that **every two distinct remaining triples meet in
at most one letter** before choosing a letter to disclose. This is
the linearity condition on a 3-uniform hypergraph. It holds for
the entire list of different supports, even when the rows are
dependent. It results from additional identifications in a code
for $\lambda$. The original permutation is recovered exactly.

## Two moves on the poles

Work with $n$ letters and $O(n)$ ports. A current class consists
of a disjoint set of as yet unknown letters, with one pole of
each letter assigned to the positive side and one to the negative
side. Initially each letter is a class. On disclosure of a class
learn every pair in it. For the following moves one may use a
shortened turn passing through already disclosed pairs. It uses
at most three original turns. Make a graph on the two sides of
each remaining class with an edge per shortened turn.

* If there is a path between the two sides of a class, we may
  disclose that class by a walk.
* Given two classes, if we have paths connecting corresponding
  sides under either bijection of their sides, we may join them
  into a single class using this correspondence. The paths may
  overlap and pass through other classes.

We will price these moves for paths of bounded length. In particular
the second move works even when the two letters are **not** equated
by any retained binary word. These are allowed restrictions of
a full-rank matrix. If $M$ has trivial kernel, the restrictions
$M U$ still have trivial kernel for every injective $U$. Deleting
a disclosed column or replacing two coordinates by $(x,\pm x)$
are such restrictions, over every field. No equation for the
identification has to follow from the others. In group language
one can also impose $x_i=x_j^{\pm1}$ or $x_i=1$ on an already
trivial group.

## Reduction to linear triples

Apply both moves with paths of length at most two until neither
applies. Each application decreases the number of classes.

A word with a single visit gives a turn between the two sides.
A word with two visits in distinct classes identifies the classes
by its two turns. Two visits in just one class either cancel in
the projected exponent row or give a turn between the sides.
For a triple with a repeated class, take two consecutive visits
there in cyclic order. If the projected signs agree there is
a turn between opposite sides. Otherwise the two remaining turns
join the opposite poles of the third visit through a common side.
This includes triples with only one class.

Consequently the nonzero projected rows visit three distinct
classes. Consider two of these triples containing $x,y$. In each
there is one turn between a side of $x$ and a side of $y$.

1. If exactly one end changes side, there is a path of length two
   to its opposite side.
2. If both ends change sides, those two turns join the two classes
   by the second move.
3. If neither end changes side, compare the remaining visits $z,w$.
   One side of each is adjacent to the same opposite side of $x$,
   and the other sides to the same opposite side of $y$. For
   distinct classes $z,w$ these are two paths of length two giving
   an identification. For the same class they give a disclosure
   if the sides disagree. Otherwise the two triples agree up to
   cyclic order and inversion.

Thus after repetitions are suppressed, the remaining supports are
linear. They still span the dual on the $r$ remaining classes.
For $t$ distinct triples,
$$
                        r\le t\le r(r-1)/6 .
$$
In particular each class of degree $d$ co-occurs with $2d$
different classes. Disclosing it gives $d$ disjoint binary
identifications, with no sign conflicts. It removes $1+d$
dimensions, without selecting a row basis or computing a cofactor.
Some such choice removes at least $1+\lceil 3t/r\rceil$ when
$r>0$. The same proof works when we allow longer paths in addition.

## A code for the two moves

Give a letter whose pole has degree $a$ weight
$1+\lceil\log_2(1+a)\rceil$. Total weight is linear.
Use a threshold $L\ge1$ and disclose any class of weight above $L$
by an explicit mate before searching for paths. All such classes
over the calculation are disjoint. Count $s$ other explicit
disclosures. Let $f$ count walk disclosures and identifications
except for the binary identifications specified below. For paths
of length at most a fixed $h$ we need at most
$$
       s\log_2(2n)+O_h\big(n+(n/L)\log(2n)+L f\big)             \tag{1}
$$
bits. In particular we can take $L=\varepsilon\log_2(2n)$ and
charge arbitrarily little of a mate index for each of these $f$
moves, with a linear remainder depending on $\varepsilon,h$.

Here is a way to avoid recording the sequence, the final membership
lists or the names of any intermediate classes. Maintain a forest
on the letters. Each identification adds one edge between a
chosen member of each class. Lift this to **two** auxiliary edges,
one on each of the corresponding sides. Each class side then
has its own tree, and the hidden pole pairing is an isomorphism
between those trees.

Number the poles and their ports from the supplied record. Give
the alignment information at each pole and all explicit pairs as
in the [walk decoder](a-fifth-from-preserving-a-high-degree-in-the-flag-mother.md#charging-and-decoding).
Give the auxiliary edges local names of two kinds.

* For a binary word on two distinct classes choose the actual
  letters at the visits. The two auxiliary edges are exactly
  the two shortened turns. Name the edge at each end by the
  starting port. These ports are disjoint across binary
  identifications since the words used are different. The names
  correspond across paired poles by the original alignments.
  Give one mark per such port and the number of intervening
  crossings, at linear total cost.
* Order the other edges at each pole by time of addition.
  These ordinals correspond identically at the paired poles.
  Give a walk to the endpoint for each ordinal at each pole,
  thus in both directions on both sides.

At one pole of each class disclosed by a walk give a walk to
its actual mate. Mark the existence of these extra walks and
the list lengths at linear cost.

In making a nonbinary identification, lift the two paths through
the existing trees of sides. At the two ends also use the trees to
reach exactly the chosen members, so the new edges on the two
sides correspond. For a disclosure do the same to connect one
pole to its precise mate. Each tree passage is a simple path.
The following instructions suffice.

* Take a turn by local port ordinal. Follow it through a specified
  number of known alignments, using the forced next turn after
  each crossing. Give the number explicitly in $\{0,1,2\}$.
* Follow an auxiliary edge by its local name.

Give all positive integers self-delimiting codes of length logarithmic
in one plus the integer, and include an end symbol. Along a tree
passage each port ordinal costs at most a constant times the weight
at the pole. Each nonbinary ordinal is at most the degree of the
pole in its tree **at that time**. Thus the future degree does not
enter the price. The degree sum of the tree is linear in its size,
so each passage costs $O(L)$. Each chosen turn also costs $O(L)$
by the weight bound. This proves the $O_h(L)$ cost per counted move.

Install all explicit pairs. Evaluate any instruction with its inputs
available, waiting for the necessary alignment or auxiliary endpoint
otherwise. At a known pair, whenever the endpoints of corresponding
auxiliary edges are available, install those endpoints as a pair.
By induction every installation is correct. In the proof order each
new auxiliary edge can be evaluated from previous data, including
both its orientations. Once a class representative is disclosed,
the isomorphism between the two trees propagates to every member.
So the computation always finishes, proving (1). Inverting the
transpose recovers the original coset action.

## Stopping at a prescribed state

The procedure may stop with $d$ unknown classes. Mark the
remaining poles. Even without their mates, the decoder finishes
all auxiliary instructions and hence knows the $2d$ individual
side trees. Shorten through disclosed letters. Choose one root
on each side, at corresponding members across paired sides.
Order each side by traversal of its rooted tree in local name
order, using corresponding orders of original ports at paired
poles. Such orders are available by giving a starting port
and orientation at each pole. The aggregate port correspondence
is now the identity by ordinal. This also proves that recovering
the paired sides suffices to recover the original $\lambda$.

With $O(n)$ ports in total the
[fifth bound](a-fifth-from-preserving-a-high-degree-in-the-flag-mother.md)
therefore finishes at cost $(d/5)\log_2(2n)+O(n)$ bits.
Its proof uses the number of variables for the dimension loss
and the number of ports only for the auxiliary linear costs.
In that proof take the threshold a small constant times
$\log_2(2n)$, even if $d$ is much smaller than $n$.
All crossing ordinals used in the remaining graph are the
known aggregate ones.

[Verifier with shuffled instructions and no row data at replay](verify_two_walk_classes.py).
