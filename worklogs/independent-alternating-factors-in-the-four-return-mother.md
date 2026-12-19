# Independent alternating factors in the four-return mother

The [five-occurrence equation](five-occurrences-and-the-fourth-power-clock.md)
has a description entirely by subgroups of one free group. It gives
a restriction on where a superexponential family can occur even
when there are arbitrarily many block systems and no prescribed
full cycle.

Use the following mother, coefficient subgroup and four returns.
Products act rightmost first.
$$
 F=\langle y,s,a\rangle_{\rm free},\qquad
 z=a^{-2}y^{-1}a^2s^{-1}a^{-1},\qquad L=\langle y,s,z\rangle,
 \qquad \mathcal P=(s,z,y^{-1},yz^{-1}s^{-1}).
$$
A named degree-$n$ action fixes the images $Y,\sigma,Z$ of
$y,s,z$. Require $L$ transitive and $\sum_{p\in\mathcal P} c(p)=2n+2$.
Call the action passing if at one point stabilizer $H$,
$$
     H=R_H,\qquad
     R_H=\langle\!\langle H\cap g\langle p\rangle g^{-1}
                  :g\in F,\ p\in\mathcal P\rangle\!\rangle_H .    \tag{1}
$$
The remaining choice is the permutation of $a$. Write $F_n^{(5)}$
for the maximum number of passing choices with one fixed coefficient
action, as in the linked comparison.

## Which lifts need counting

For $n=dq$ with $q\ge7$ prescribe also one system of $d$ blocks of
size $q$ on these names and the entire $F$ action on the blocks.
Let $K$ be its kernel. This includes $d=1$, with $K=F$. For each
block let $D$ denote its setwise stabilizer in $F$.

Let $J(d,q)$ maximize the number of **pairwise nonisomorphic**
passing lifts over such fixed data, subject to both conditions below.

1. On the selected block $D\cap L$ acts nonregularly. Its action
   is transitive by transitivity of $L$ on all names.
2. For a family of $m$ lifts, the simultaneous image of the
   commutator subgroup $K'$ on all $dm$ fibres is exactly
   $$
                             A_q^{dm}.                            \tag{2}
   $$
   The coordinates are the permutations on the individual blocks,
   separately for every lift.

**Theorem.** For an absolute $C$,
$$
   J(d,q)\le F^{(5)}_{dq}\le 576dq\,S_{24dq},\qquad
   \log\max(1,F_n^{(5)})\le Cn+
           2n\max_{\substack{dq\le n\\q\ge7}}
             \frac{\log\max(1,J(d,q))}{dq}.                       \tag{3}
$$
Use a zero maximum for an empty index set. Consequently unbounded
$\log S_N/N$ is equivalent to unbounded $\log\max(1,J(d,q))/(dq)$.
It requires $q$ unbounded. A family with this property itself
gives the lower bound. In fact [two blocks already suffice](two-block-actions-of-one-involution-and-one-shift.md)
for this equivalence. The general estimate here also controls
arbitrary block structures.

## The return test and all block quotients

Adjoin $z$ to the free presentation, so the only relation is
$a^2=y a^2 z a s$. In the Schreier graph use a spanning tree
of the coefficient arrows $s,z,y^{-1}$. Kill the four families
of first returns from (1). Then **all coefficient arrows have
identity labels** in the tree gauge.

Here is the verification. Use the cycles of $s,z,y^{-1}$ and
the alternating traversals of $y z^{-1}s^{-1}$ as vertices of
an auxiliary graph. Each coefficient arrow joins its single-letter
cycle to its alternating traversal, with opposite directions in
the two readings. This graph is connected. For a component,
membership of an $s$ arrow propagates along its cycle, to the
$z$ arrow entering the same name by the next inverse step, along
its $z$ cycle, and in the same way to $y$ and back to $s$. Thus
connectivity follows from transitivity. Deleting the edges for
the chosen spanning tree leaves the graph connected. A cut
supported on them would give a nonempty even subgraph of the
tree by summing the indicated traversals modulo two. There are
now $2n+1$ edges on $2n+2$ vertices, hence a tree. Peeling leaves
forces the remaining arrow labels to be one. In particular
$$
              R_H=\langle\!\langle H\cap L\rangle\!\rangle_H .    \tag{4}
$$
For the inclusion from left to right, an access path to a
return can be chosen in $L$ by its transitivity. The opposite
inclusion follows from the identity labels.

Read labels in traversal order and denote the label on $a$ at
$i$ by $X_i$. Equating the two paths for $a^2$ starting at
$\sigma^{-1}i$ leaves exactly
$$
               X_i X_{Za i} X_{aZa i}
                     = X_{\sigma^{-1} i} X_{a\sigma^{-1} i}.
$$
These are all remaining relations by Schreier rewriting.
This proves the claimed identification with the five-occurrence
test, including the abstract group quotient.

For any $H\le D\le F$, put $d=[F:D]$ and $q=[D:H]$.
The degree-$d$ coefficient action is still transitive. Its four
cycle counts sum to at most $2d+2$ because the four permutations
can be ordered with product one and their joint action is
transitive. Indeed in a concatenation of minimal transposition
factorizations of this product, at least $d-1$ steps join
components seen so far and therefore join cycles. The same
number of cycle splits is needed to return to the identity.
On the other hand the sum downstairs is at least
$(2dq+2)/q>2d$, since every cycle has at most $q$ lifts.
Parity gives equality. Now $R_H\le R_D$ by projection, and
$D=H(D\cap L)$ by transitivity of $L$. Thus if $H$ passes
then $D=R_D$ by (4). This works through every chain of blocks.

The regular case is especially rigid. If the image of $D\cap L$
is regular on the block, then $H\cap L$ fixes the entire block.
By (4) the same holds for $H$, so $H$ is normal in $D$ and
$$
                 H=\langle\!\langle H\cap L\rangle\!\rangle_D.
$$
The fixed coefficient action and the fixed action on the blocks
therefore determine $H$. The lift on the given names is unique,
since one prescribed base name and the transitive $L$ action
determine the naming.

## Independent alternating actions

Consider a **minimal** $F$-invariant partition strictly above the
partition into singletons, allowing the one-block partition.
The action of $D$ on that block is primitive, since a proper
block refinement for $D$ transports to all the other blocks.
Suppose $q\ge7$ and this local group contains $A_q$.
Use the simplicity of $A_q$ and the identification
[$\operatorname{Aut}(A_q)=S_q$ by conjugation](https://webspace.maths.qmul.ac.uk/r.a.wilson/FSG/notes1.pdf).
In particular its centralizer in $S_q$ is trivial.

Suppose first $K$ acts nontrivially. Its image on each block
is normal in the local group and nontrivial by transitivity
between blocks. It therefore contains $A_q$, and $K'$ has
image exactly $A_q$ there. Let $N_i$ be the kernel in $K'$
on block $i$. Conjugation by an element of $F$ carries $N_i$
to the kernel for the image block.

If $N_i=N_j$ on two different blocks of this action then
$M=N_F(N_i)$ properly contains the stabilizer $D$ of block $i$.
Indeed an element carrying $i$ to $j$ normalizes $N_i$.
The conjugation action of $M$ on $K'/N_i$ supplies a homomorphism
$M\to S_q$ extending the given action of $D$. For $D$ the two
actions agree by construction of the quotient and triviality
of the centralizer. Write $E$ for the stabilizer of our chosen
name in the extended action. Then
$$
       E\cap D=H,\qquad [F:E]=q[F:M]\le n/2,\qquad [F:D]=d\le n/2.
$$
Thus two proper block quotients determine the original action.
In particular this case cannot arise if the minimal partition
above singletons is unique.

Suppose next all $N_i$ in a lift are distinct. Then their
normalizers in $F$ are exactly the corresponding $D_i$.
Take such lifts with fixed block quotient, one per isomorphism
class. Equality of two coordinate kernels even **between** lifts
implies equality of their normalizers. The two actions of that
common block stabilizer are conjugate, since both arise by
conjugation on the same quotient of $K'$ and every automorphism
of $A_q$ is inner in $S_q$. Thus the two actions of $F$ are
isomorphic, by transporting the block bijection to all blocks.
This excludes the equality between distinct lifts.

Finally, a family of surjections to a nonabelian simple group
with pairwise distinct kernels surjects jointly onto the full
product. Induct on the number of factors. The kernel of the
first projections maps onto the last factor or trivially. In
the latter case the last projection factors through the previous
product. Its direct factors have commuting normal images, so
exactly one maps onto the simple target, repeating a kernel.
This proves (2).

## The other local groups

A transitive coefficient action of $L$ fixes the names up to
at most $n$ choices for each isomorphism class. On a prescribed
quotient the same argument gives at most $q$ choices for each
conjugacy class of actions of $D$ on its selected fibre. Indeed
one equivariant fibre identification is fixed by the image of
one point under the transitive $D\cap L$ action. Transports to
the other blocks can all be taken from $L$.

When $q<7$ or the primitive fibre group misses $A_q$, the log
number of lifts over that quotient is $O(dq)$. Here $D$ has
free rank $2d+1$ by the index formula. We use two finite group
bounds. [Pyber and Shalev](https://www.sciencedirect.com/science/article/pii/S0021869396968180)
bound the number of conjugacy classes of primitive groups of
degree $q$ by $\exp(O(\log^2(2q)))$.
[Maróti, Theorem 1.1](https://www.renyi.hu/~maroti/primitive.pdf)
gives order at most $\exp(O(q))$ for a primitive group missing
$A_q$. For the product action alternative of that theorem, the
degree is $\binom{m}{j}^r$ and the order at most $(m!)^r r!$.
When $r=1$ and $j=1$ the large alternating factor is present,
and otherwise the logarithm is $O(q)$, taking $j\le m/2$.
Thus one can pick the model up to conjugacy and then the
$2d+1$ generator images in that model. The bounded degrees
can use all of $S_q$.

It remains to count the large alternating case when $K$ acts
trivially on the blocks' individual names. The local action
then factors through the finite group $P=D/K$ of order at most
$d!$. Its derived subgroup $P'$ maps onto $A_q$. Distinct
kernels on $P'$ give independent copies by the product argument.
There are therefore at most $\log |P|/\log |A_q|$ such kernels.
For a fixed kernel the homomorphism on $P'$ is unique up to
conjugation in $S_q$. This determines the homomorphism on $P$
since the centralizer of $A_q$ is trivial. The number of named
lifts is consequently at most $q\log(d!)/\log |A_q|$.

## Accounting over the block quotients

There are at most $\exp(O(\log^2(2n)))$ invariant partitions
of the fixed transitive coefficient action. Indeed a block at a
chosen name corresponds to an overgroup of its stabilizer in
the coefficient image. At most $\log_2 n$ extra generators
suffice, since each strict enlargement at least doubles the
order. They can be specified by their images of the chosen name,
using one fixed transporter to each image.

If there are two distinct minimal partitions above singletons,
their intersection as equivalence relations is discrete. Record
both partitions and recurse on their block actions. The two
actions determine every image of a name because its two image
blocks intersect in just that name's image. Each child size
is at most half the parent size. Otherwise use the unique
minimal partition, record it and recurse on that one block
action. The one-block quotient costs nothing further.
In this case the lift either has one of the preceding bounds
or is counted by $nJ(d,q)$ by (2) and the bound on naming.
There are no other cases.

The choices of partitions and operation types at a node of size
$u$ cost $O(\log^2(2u))$ bits. The sum of these costs is $O(n)$.
Indeed the sum of node sizes in each dyadic range is at most $n$,
since the child sizes sum to at most their parent's size and
decrease by a factor of at least two. The sum of sizes at
one-child nodes is at most $2n$ by charging twice the mass
lost on their outgoing edges. This pays the $O(u)$ local costs
and gives the factor $2n$ in (3). The first inequality and the
comparison with $S_N$ follow from the five-occurrence theorem.
Finally if $q$ is bounded, the crude $(q!)^{2d+1}$ count on
the fibre already bounds $\log\max(1,J(d,q))/(dq)$ uniformly.

[Independent checks of the four Schreier return matrices, the short
presentation and descent through block quotients](verify_four_return_descent.py)
check abelianizations over three fields. The subgroup and direct
product arguments above are independent of those calculations.

## The signed quotient is common

In (2) the **entire** joint image is determined. Choose one
transporter in $L$ from the selected block to each block,
using the same coordinates across the lifts. For each lift
the sign on the selected fibre gives a character of $D$.
By descent $D$ is normally generated in itself by $D\cap L$,
so the character is determined by its restriction to $D\cap L$.
An element of $F$ from one block to another can be transported
back to an element of $D$ using the two fixed transporters.
Hence every lift has the same signed block action
$C\le C_2^d\rtimes S_d$. The product in (2) supplies the whole
kernel of the signs with blocks fixed, independently in every
coordinate. The image therefore consists of **all** $m$-tuples
of permutations in $S_q\wr S_d$ with a common signed image
in $C$.
