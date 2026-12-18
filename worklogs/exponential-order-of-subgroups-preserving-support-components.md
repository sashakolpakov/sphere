# An exponential order bound for subgroups preserving support components

The [free quotient for two pole bijections](a-free-quotient-for-changes-of-the-pole-bijection.md)
gives an order bound for **every** permutation subgroup of changes
that pass simultaneously. The group need not be transitive, and
its systems of imprimitivity are unrestricted.

**Permutation theorem.** Let $G$ be a simple graph on $k$ points
with $e$ edges. Suppose $H\le S_k$ and for every $h\in H$ each
cycle of $h$ of length greater than one lies inside one connected
component of the induced graph on $\operatorname{supp}(h)$. Then
$$
                        \log |H|\le C(k+e) .                     \tag{1}
$$
Here $C$ is absolute. The permutations need not be graph
automorphisms.

**Application in $\Gamma=A_4*_{C_3}S_3$.** Fix a passing bijection
$P$ in the [negative-letter criterion](one-negative-letter-and-a-bijection-between-the-two-sets-of-poles.md).
Suppose $P h$ passes for every $h\in H$. Join all pairs of letters
appearing together in one of the augmented rows $i,W_i$ of $P$.
The free quotient gives the hypothesis of (1), so
$$
              \log |H|\le C\left(k+\sum_i {|W_i|+1\choose 2}\right).
$$
In particular when all word lengths are bounded the entire coset
has exponential stock. The theorem concerns one coset lying in the
solution set. It imposes no closure assumption on the complete set
of solutions.

## Primitive actions and the block forest

Use the following estimate for primitive permutation groups of
degree $a$ not containing $A_a$. Their order is at most
$a^{\max(\sqrt a,25)}$ by the base-size estimate of
[Halasi, Liebeck and Maróti, Corollary 1.3](https://arxiv.org/pdf/1802.06972#page=2).
A base of that size determines an element by the images of its
points.

Make a rooted tree on each orbit of $H$. At every internal node
take a maximal proper system of blocks for the transitive action
of its setwise stabilizer, using singletons if the action is
primitive. Transport the choice equivariantly across the nodes
in the same orbit. Thus the group permutes the forest, and at
each internal vertex $v$ with $a_v$ children its setwise
stabilizer induces a primitive group $J_v$ on the children.
All children have equal numbers of leaves. Write $w_v$ for
the number of descendant leaves. Then $\sum_v a_v\le2k$ over
internal vertices.

Process nodes in decreasing $w_v$, one size at a time, fixing
their children setwise. At the start of a stage each vertex
being processed is already fixed setwise. Each kernel is normal
in $H$ and the successive quotient embeds into the product of
the $J_v$ at this size, projecting normally at each coordinate.
One can further filter a stage by the individual coordinates.
At the step for $v$ the new image is
normal in the original stage image at $v$, itself normal in
$J_v$. This subnormality suffices.

The total logarithmic contribution from coordinates without
$A_{a_v}$ is $O(k)$ by the primitive estimate. So is that from
bounded degrees. At every remaining coordinate the stage image
and its subnormal subgroups can contribute at most a factor two
besides one copy of the simple group $A_{a_v}$. It remains to
count these large alternating composition factors with their
multiplicities. We use that composition factors across a normal
subgroup and quotient add as multisets.

## Isolating a scale

Fix a sufficiently large dyadic $t$ and consider degrees
$t\le a_v<2t$. Put $X=2t^{3/2}$. The nodes of these degrees
with $w_v>X$ have
$$
                  \sum_v a_v\le 4kt/X .
$$
Indeed on each root path the sizes at least double upwards.
Charge $a_v/w_v$ to each descendant leaf. This part costs
$O(k\log t/\sqrt t)$ in the logarithm.

Let $K$ be the kernel remaining just before processing the nodes
with $w_v\le X$. It acts within the subtrees at the maximal nodes
of size at most $X$. It suffices to bound all composition factors
$A_a$ of $K$ with $t\le a<2t$.

Select within those subtrees **all** nodes with $a_v\ge t$ and
$J_v$ containing $A_{a_v}$, including degrees above the current
range. These nodes form an antichain since $X<t^2$. Each child
of any selected node has size at most $2\sqrt t$. At every
unselected node of the subtrees the local action has order
strictly less than $|A_t|$. This follows from $(t-1)!<|A_t|$
at small degrees and the primitive estimate at the rest, since
$\sqrt X\log X=o(t\log t)$.

A group acting in a forest with all local orders below $|A_t|$
has no section isomorphic to any $A_a$ with $a\ge t$. Indeed
every subgroup admits the same filtration by pointwise kernels
on child sets, and the individual quotients have orders below
$|A_t|$. This applies even when the group acts simultaneously
on several trees.

Let $N$ fix every selected node setwise within $K$. It is normal
in $H$. The action above those nodes uses only unselected nodes,
so $K/N$ has no such section. Project $N$ to its simultaneous
action $J$ on the selected child sets. The kernel again has no
such section, by restricting to the smaller child subtrees and
the complement. Each projection of $J$ is normal in $J_v$, so
it is trivial or contains the alternating group. Its commutator
subgroup $J'$ projects onto the alternating group at each
nontrivial coordinate.

Intersect $J$ with the product of the alternating groups.
This intersection contains $J'$ and is subdirect on the
active coordinates. Every such subdirect product is a product of
diagonal copies on disjoint sets of coordinates. To see this,
add coordinates one at a time. The kernel of forgetting the
last coordinate is either the whole last simple factor or trivial
by normality. In the latter case the last coordinate is a
surjective homomorphism from the preceding product, and exactly
one simple factor maps onto it since their images are commuting
normal subgroups. Thus the intersection is perfect and equals
$J'$. The alternating factors still to count are exactly the
diagonal factors of $J'$ of the degrees in question.

Moreover, **each diagonal factor can be realized while fixing all
leaves outside the selected nodes**. The image of $N$ on these
outside leaves has no section of the indicated orders, by the same
forest filtration. The kernel of that action therefore has image
in $J$ containing $J'$. Otherwise some simple factor of $J'$
would inject into the quotient by that normal image.

## A short cycle supported on separate child sets

Consider one diagonal $A_a$ with $t\le a<2t$. Number the children
at each of its nodes so the permutations are identical. Here is
one justification for the simultaneous numbering at these large
degrees. Any automorphism of $A_a$ sends a point stabilizer to
a subgroup of order $(a-1)!/2$. Such a subgroup cannot be
primitive by the primitive order bound. It cannot be transitive
imprimitive either. A system of $j$ equal blocks of size $u$,
with $j,u\ge2$, has more than $a$ images under $A_a$ for large
$a=ju$. If $u\ge3$, there are already $\binom{a-1}{u-1}$ choices
for the block of a fixed point. For $u=2$ there are $(a-1)!!$
pairings. Odd permutations stabilizing the system ensure these
counts also apply to $A_a$. An intransitive subgroup of index $a$
must fix a point, since preserving a set of size $2$ through
$a/2$ costs index at least $\binom a2$. Thus the automorphism
permutes the point stabilizers and acts by conjugation in those
labels.

Combine the children at a given label across all nodes of this
diagonal factor into a packet. Make a graph on the $a$ packets,
joining two when $G$ has any edge between them. Choose a prime
$2\sqrt t<p\le 2\lceil2\sqrt t\rceil$ by Bertrand's postulate.

An independent set of $p$ packets is impossible. Take the
$p$-cycle on them in the diagonal factor and the identity on all
other factors. Lift it to $N$ fixing the outside leaves as above.
Raise this lift to $\lfloor2\sqrt t\rfloor !$, which fixes all
leaves in every stationary child since each child has at most
$2\sqrt t$ leaves. The exponent is coprime to $p$, so the
moving packets still cycle. The support is now the union of the
chosen packets, without edges between them. This contradicts
the hypothesis on $G$.

A graph on $a$ vertices with $E$ edges has an independent set
of size at least $a^2/(a+2E)$, by taking vertices preceding all
their neighbours in a random order and applying Cauchy–Schwarz.
Thus the packet graph consumes $\Omega(t^{3/2})$ edges of $G$.
These charges are disjoint at this scale since the diagonal
factors use disjoint nodes of one antichain. There are at most
$O(e/t^{3/2})$ such factors. Their total logarithmic contribution
is $O(e\log t/\sqrt t)$. Together with the large-node term this
gives $O((k+e)\log t/\sqrt t)$ per dyadic scale. The series
converges, proving (1).

## All subgroup cosets in a universal equation

For the [universal twisted square](universality-of-the-pure-twisted-square-in-the-flag-mother.md)
fix $Y,Z$ on $n$ indices. Among the answers to
$$
       D^2=YDZ,\qquad \langle x_i\mid x_i x_{Di}=x_{Zi}\rangle=1
$$
**every contained left or right coset of any subgroup of $S_n$
has size at most $C_0^n$** for an absolute constant. Even vanishing
rational first Betti number in the second test suffices. The
constants are independent of $Y,Z$ and no prefix restriction is
needed for this bound.

Indeed take $n$ incoming and $n$ outgoing vertices each of degree
three. Use these three edge families in the notation of the
negative-letter criterion:
$$
    M_i\ \longleftrightarrow\ L_1(Z^{-1}i),\qquad
    R_1(i)\ \longleftrightarrow\ L_2(i),\qquad
    R_2(Y i)\ \longleftrightarrow\ N_i .
$$
For a pole bijection $D$ the row from $M_i$ visits $Z^{-1}i$
and $DZ^{-1}i$, ending at $N_{Y^{-1}D^2Z^{-1}i}$. This uses every
port. Thus the two tests are literally the endpoint and group
tests. In particular the component argument works directly on
this graph whether or not its rotations are planar.

Fix one answer $D$ in the coset and write the coset $DH$. The
support graph for the theorem joins the three indices in each
triple $j,Dj,Zj$. There are at most $3n$ edges. Applying (1)
gives the claim. In contrast, an arbitrary set of answers need
not be closed under any coset operation. The bound does not
control a union of superexponentially many such cosets.


## Dependence on edge density

In fact the proof gives the stronger estimate
$$
                    \log |H|\le C' k\log(2+e/k).                 \tag{2}
$$
Choose the first dyadic scale $T$ above both the absolute
threshold in the proof and $(2+e/k)^2$. All alternating
coordinates below $T$ together cost at most $2k\log T$ in the
logarithm. The tail is $O((k+e)\log T/\sqrt T)$ and all
other coordinates cost $O(k)$. This proves (2). The dependence
is sharp up to absolute constants for disjoint equal cliques
with independent symmetric actions.


## A local degree estimate

Even $\log|H|\le C''\sum_x\log(1+\deg_G x)$ holds. Delete isolated
vertices first since they are fixed. In the dyadic proof each
diagonal factor being charged to edges has at least half its
packets of packet-degree at least $c\sqrt{t}$ for a sufficiently
small absolute $c>0$. Otherwise greedy colouring on the other
half gives an independent set of size at least
$a/(2(1+c\sqrt{t}))\ge p$ for large $t$. Pay $O(\log t)$ per
high-degree packet. If it contains a vertex of degree at least
$t^{1/4}$ charge the payment to one such vertex. Otherwise the
sum of the original degrees within the packet being at least
$c\sqrt t$ forces at least $ct^{1/4}$ vertices there. Spread
the payment uniformly. These spread payments sum to $O(k)$
over all scales by disjointness within each scale.

For a single vertex the nodes charging it directly are nested.
The same node can charge at only one scale because its degree
belongs to $[t,2t)$. Below a node charging at $t$, the next
charging node has scale at most $2\sqrt t$ by the child-size
bound. Thus the sum of the logarithmic charges to this vertex
is bounded by a constant times the largest one, hence by
$O(\log(1+\deg_G x))$. The other terms of the proof are $O(k)$
on nonisolated vertices, proving the assertion.


## Why closure is a real restriction

For example take permutations in zero-based image notation
$$
\begin{aligned}
 Y&=(1,5,4,3,2,0), &Z&=(0,2,3,4,5,1),\\
 D&=(2,0,4,1,5,3), &Q&=(4,3,5,0,2,1).
\end{aligned}
$$
Both coefficients are prefixes of the numerical full cycle and
together are transitive. Both $D,Q$ pass the twisted square and
group tests. For $D$, the equations at indices $0,4,2,3,1,5$ force
the letters at $2,4,3,1,0,5$ to be one in that order. For $Q$,
the equations at $0,5,4,2,3,1$ force the letters at $4,5,2,3,0,1$
to be one. The full substitutions can
also be checked in the [verifier](verify_pole_change_quotient.py).
But $QD^{-1}Q$ fails the permutation equation, so the full set
of answers here is not one coset.
