# Two incomparable block systems over the same modular action

In the [one-cycle modular subgroup problem](one-full-cycle-and-only-triples-in-the-modular-mother.md)
take $M=\langle b,z\mid b^2=z^3=1\rangle$, $t=bz$, $y=tbt^{-1}$
and $w=t^3z$. We use $u=(yz)^{-1}$ for the third list of cycles.
Its cycles give those of $w$ after conjugating and reversing.
Throughout, the actions are projections of one passing action to
its block systems, including the original action itself.

Take two incomparable block systems. Their sizes as quotient sets
have the form $ma,md$ with $a,d>1$ coprime. They have a common
quotient of size $m$ and a joint refinement of size $mad$. Indeed
all the systems are congruences in the numbering by $t$. The join
and intersection give the gcd and lcm. Call the degree-$m$ action
the parent. For each parent cycle $C$ of $y,z,u$ take the first
returns $A_C,B_C$ on the respective fibres of size $a,d$.
We count even singletons as cycles.

**Restriction.** Suppose every $A_C$ has at least one fixed point.
Then a nonidentity $B_C$ requires exactly one fixed point of $A_C$,
and **every cycle length of $B_C$ divides every nontrivial cycle
length of $A_C$**. In particular the order of each $B_C$ divides
$a-1$. At most four $B_C$ can move. Given the parent, all
coefficient actions of $y,z$ on $md$ sites compatible with this
hypothesis have at most
$$
                      O\big((m+2)^4(d+1)^4\big)             \tag{1}
$$
isomorphism classes over the parent, even as the other system
and $a$ vary. If the $A_C$ types are prescribed, the first
factor can be omitted. The estimate counts the restriction to
$\langle y,z\rangle$ and leaves the extensions to $M$ to count.

## Exact equality in each cycle

There are $m+2$ parent cycles by the
[block quotient theorem](block-quotients-of-the-one-cycle-modular-subgroup-count.md).
By the Chinese remainder theorem the fibre of size $ad$ identifies
with the product of the two smaller fibres. Thus the first return
is $A_C\times B_C$. Write $c$ for the number of cycles. Since one
cycle of $A_C$ is a singleton,
$$
 c(A_C\times B_C)
   =\sum_{i,j}\gcd(l_i,k_j)
   \ \le\ c(B_C)+d\big(c(A_C)-1\big),                           \tag{2}
$$
using the cycle lengths $l_i$ of $A_C$ and $k_j$ of $B_C$.
The singleton contributes $c(B_C)$ and each other cycle contributes
at most $\sum_j k_j=d$. The two sides have the same sum,
$$
          mad+2 = md+2+d\big(ma+2-(m+2)\big),
$$
by cycle equality on all four actions. Hence each inequality
is tight. If $B_C$ moves, no second singleton is allowed, and
$\gcd(l_i,k_j)=k_j$ for every other $i$ and every $j$. This
gives the restriction and proves the divisibility by $a-1$ upon
summing the lengths of the other cycles. These arguments do not
need any primitivity assumption.

Define $r_C=1$ when $A_C$ has at least two fixed points,
and otherwise take $r_C$ to be the gcd of its nontrivial cycle
lengths. Thus $B_C^{r_C}=1$. We have
$$
  2-\frac2d
   =\sum_C\frac{d-c(B_C)}d
   \le\sum_C\left(1-\frac1{r_C}\right)
   \le\sum_C\frac{a-c(A_C)}{a-1}=2.                              \tag{3}
$$
For the first inequality use that every cycle of $B_C$ has length
at most $r_C$. For the second, after removing a fixed point of
$A_C$ every cycle has length at least $r_C$. The endpoints follow
from the cycle equalities. At most four $r_C$ exceed one.
A deficit $\delta>0$ from two in the middle sum gives $d\le2/\delta$.

If the sum equals two, every nonidentity $A_C$ has just one
fixed point and all its other cycles have length $r_C$.
The list of the $r_C>1$, up to order, must be
$$
             (2,2,2,2),\quad (3,3,3),\quad (2,4,4),
                         \quad (2,3,6).                         \tag{4}
$$
For a list of length three order it increasingly. The smallest
entry is at most three, and if it is three all three must equal
three. With smallest entry two, the second is three or four for
equality. Four entries must all be two. This also shows that a
strict deficit in a list of length at least three gives either
$(2,2,l)$ or $d\le60$, since the other possibilities are
$(2,3,l)$ with $3\le l\le5$.

When every $B_C$ also has a fixed point, (2) in both directions
forces the same moving slots, the same common length on both sides
in each such slot and one fixed point there on each side. In
particular the list must then be one of (4).

## Action of the parent coefficient stabilizer

We spell out why the first returns give the whole coefficient
action over the parent. Choose a spanning tree in the parent
Schreier graph on the two generators $y,z$ and identify the
fibres along it, so its arrows have identity transport.
The graph has $2m$ directed generator arrows, each counted as
a separate edge, and $m+1$ remain outside the tree. Form a second
graph with the $m+2$ parent cycles of $y,z,u$ as vertices and
each remaining arrow joining its two cycles. Indeed every arrow
occurs once forward in a generator cycle and once backward in a
$u$ cycle.

This second graph is a tree. Before omitting the spanning tree
arrows the second graph is connected. Each walk around a $u$ cycle
alternates generator steps, so the generator cycles through each
site are linked through such a walk. Transitivity connects the rest.
Any cut supported only on the omitted arrows would be a binary
circulation on the spanning tree, by adding the cycle boundaries
on one side of the cut. That is impossible. Thus the second graph
remains connected, and the counts give the assertion.

Root this tree and orient the remaining arrow variables so each
appears forward in the child cycle. Read that cycle starting
immediately after the parent edge. In traversal order its word
is the list of inverse child-edge variables followed by the
parent-edge variable. Solving from the leaves up expresses all
variables in terms of the cycle returns. At the root the final
relation is that the product of all the returns in some fixed
order equals one. Indeed each substitution replaces an inverse
child-edge variable by the inverse child return followed by the
list of inverse grandchild-edge variables in the appropriate
order. Equivalently one may use ordinary rightmost-first products
and reverse the product order throughout.

Thus up to simultaneous conjugacy one needs only a transitive
tuple of permutations, one per slot with $r_C>1$, with product
one and orders dividing the corresponding entries. Transitivity
holds since $y,z$ are transitive on all $md$ sites. Reordering
the entries is harmless for this upper bound. Adjacent ordered
factors $x,y'$ can be replaced by $y', (y')^{-1}xy'$, a reversible
operation preserving product and generated subgroup.

With at most two entries the group is cyclic. With entries
$(2,2,l)$ it is a quotient of a group generated by two
involutions, with a cyclic normal subgroup of index at most two.
In the remaining cases with strict deficit, $d\le60$ gives an
absolute bound on the tuple count. For (4) the group given by
the prescribed powers and the product relation has a normal
abelian subgroup on at most two generators, with cyclic quotient
of order at most six. Here is a direct verification.

* With four involutions write the first three as $s,us,vs$.
  Conjugation by $s$ inverts $u,v$. The last involution
  relation gives $(u^{-1}vs)^2=1$, forcing $u,v$ to commute.
* In the triples write $s$ for a generator having the last
  indicated order. Use $u_i=s^i u s^{-i}$. For $(3,3,3)$
  let a second generator be $us$. The two relations besides
  $s^3=1$ give $u_0u_1u_2=u_0u_2u_1=1$.
* For $(2,4,4)$ write the other order-four generator as $us$.
  Then $u_0u_2=1$ and $u_0u_1u_2u_3=1$. Conjugation also gives
  $u_1u_3=1$, so $u_0,u_1$ commute.
* For $(2,3,6)$ write the order-three generator as $us^2$.
  Then $u_0u_3=1$ and $u_0u_2u_4=1$. Conjugating the latter
  by $s^3$ inverts each factor, so the even-indexed factors
  commute. The others are their inverses.

In the triples the subgroup generated by all $u_i$ is therefore
abelian on at most two generators, normal with cyclic quotient.

For any such group let $N$ be this normal abelian subgroup. An
index-$d$ subgroup $V$ intersects $N$ in index $q\le d$. There
are at most $\sum_{e\mid q} e\le q^2$ possibilities for that
intersection. Indeed take preimages in $\mathbb Z^2$ and choose
a triangular basis with positive diagonal of product $q$ and
the other entry reduced modulo the corresponding diagonal.
One extra element generates $V$ over its intersection since
the quotient is cyclic. Its coset modulo $V\cap N$ has at most
$6q$ possibilities. Summing over $q\le d$ gives $O((d+1)^4)$
subgroups and hence at most that many transitive actions up to
conjugacy. There are only $O((m+2)^4)$ choices for the slots.
Even when their allowed orders are unknown, use the four fixed
groups from (4), the absolute bound for $d\le60$, and the single
group on two involutions for the entire $(2,2,l)$ list. This
proves (1).

## The affine case with a translation

Suppose $a=p$ is prime and the relative action is affine over
$\mathbb F_p$. A nontranslation of order $e$ has one fixed point
and all other cycles of length $e$. Thus when no return is a
nonidentity translation, its types satisfy (4).

If a return is a nonidentity translation, its contribution to
$\sum_C(p-c(A_C))/(p-1)=2$ is one. The remaining possibilities
are one more translation or two order-two nontranslations.
Formula (2) can only fail at a translation slot, where its
left side exceeds the right side by precisely
$$
                   (p-1)\#\{j:p\mid k_j\}.
$$
Indeed the sole $p$-cycle has product count $\sum_j\gcd(p,k_j)$.
Consequently, if no $B_C$ cycle at a translation slot has length
divisible by $p$, in particular when $d<p$, (2) is again tight
everywhere. The only moving slots on the $B$ side are the two
translation slots, or the one translation slot and the two
involution slots. At the latter two only orders dividing two
are possible. Thus the group on at most two involutions or the
cyclic group suffices again for (1).

## Rare exceptions at a translation

The same computation gives an exact formula without any condition
on the cycle lengths of the second action. Suppose at least one
$A_C$ is a nonidentity translation in the prime affine case. Write
$I,R,T$ for the slots of identities, order-two nontranslations
and nonidentity translations on that side. Put $|\sigma|=d-c(\sigma)$
for a permutation on the other side. Then
$$
 \sum_{C\in I}|B_C|+\tfrac12\sum_{C\in R}|B_C^2|
       =\sum_{C\in T}\#\{j:p\mid k_{C,j}\}
       \ \le\ \frac{2d}{p}.                                    \tag{5}
$$
Indeed subtract the left side of (2) from its right side and
divide by $p-1$. The contribution in $I$ is $|B_C|$ and in $T$
is minus the indicated count. In $R$ we have $(p-1)/2$ pairs
and one singleton, hence the contribution is
$\sum_j(k_{C,j}-\gcd(2,k_{C,j}))/2=|B_C^2|/2$.
The total is zero by the four cycle equalities.

Consequently the number of coefficient actions on the second
side up to isomorphism over the parent is
$$
                       (m+d)^{O(1+d/p)} .                        \tag{6}
$$
Specify the at most three slots in $R,T$, then omit one translation
slot since its value is determined by the product relation. Drop
all slots in $I$. At each slot in $R$ keep just the pairs of
$B_C$ and turn its longer cycles into singletons. These omissions
besides the product-determined value cost $O(d/p)$ transpositions.
In fact a cycle of length $k\ge3$ costs $k-1\le2(k-\gcd(2,k))$
and (5) applies.

What remains is either one permutation or a pair of involutions.
Their number of joint orbits is $O(1+d/p)$, since the original
tuple was transitive, omitting the product-determined entry does
not change its generated group, and adding one transposition can
join at most two orbits. Up to naming, each orbit takes $O(\log(2d))$
bits. In the first case record its cycle length. In the second the
two involutions give an alternating path or circuit, including an
isolated point or doubled edge. The size, type and starting colour
suffice. Take a representative of this list and supply the omitted
transpositions in its coordinates with their slots. The tuple
reconstruction then gives (6).

[Arithmetic, product actions and transport checks](verify_modular_diamond.py).
