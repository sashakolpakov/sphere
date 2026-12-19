# One matching in two full Schreier orders

The [$4m$ marks at minimum crossing rank](minimum-crossing-rank-in-the-modular-mother.md)
can be replaced by just $2m$ sites. Each site occurs exactly once
in each of two full cycles $P,Q$. Pair the sites by a fixed-point-free
involution $X$. Colour each pair red or blue, and write $X=RB$ as
the two disjoint partial matchings. Require each colour separately
noncrossing in each order. Products act rightmost first.

There are two tests.

1. Require $c(P^{-1}QX)=m$, where $c$ counts cycles.
2. Put a group letter at one end of each pair and its inverse at
   the other. For a red pair equate its letter to the word of
   intervening **blue** letters in $Q$, walking forwards from its
   positive end to its negative end. For a blue pair equate its
   letter to the word of intervening **red** letters in $P$.
   Require this presentation to give the trivial group.

Reversing either choice of positive end just inverts the equation
and changes the name of the generator, since full words in one
colour freely reduce to 1. Test 2 alone forces $c(P^{-1}QX)\le m$.
The factor $X$ in the cycle test is essential. These two orders
are on the same pairs, with opposite colours supplying the two
sets of right hand sides.

Call the count modulo simultaneous relabelling $J_{m,a}$ for $a$
red pairs. Then
$$
     S_{N,V}\le C^N J_{6N+V-1,N+V},\qquad
     \sum_{a=0}^m J_{m,a}\le C^m S_{4m} .                \tag{1}
$$
Here $S_{N,V}$ counts the unmarked inputs with $N$ tetrahedra and
$V$ vertices. The second bound uses the flag mother
$\Gamma=A_4*_{C_3}S_3$. One also has a transfer through the modular
mother $C_2*C_3$ with $768m$ tetrahedra by the minimum-rank construction.
The first inequality and $V\le4N$ make unbounded
$\log(1+\sum_a J_{m,a})/m$ necessary and sufficient for the
superexponential lower bound.

## A bijection with two complementary spanning trees

Use the balanced input on $2m$ sites in the
[minimum-rank proof](minimum-crossing-rank-in-the-modular-mother.md#balancing-the-input).
Take the rotations $A,D$, the matching $X$ and a partition of its
edges into complementary spanning trees, red for the $A$ cycles
and blue for the $D$ cycles. Set
$$
                   P=AR,\qquad Q=DB .
$$
Applying the transpositions of a spanning tree joins the cycles
one by one, so $P,Q$ are full. Also
$$
 c(PR)=c(A)=a+1,\qquad
 c(PB)=c(AX)=m+2-c(A)=m-a+1 .
$$
The second equality uses compatibility of $A,X$. Both colours are
therefore separately noncrossing. The same holds for $Q$. Since
$c(A)+c(D)=m+2$ and $(A,D)$ is compatible,
$$
             c(P^{-1}QX)=c(RP^{-1}QB)=c(A^{-1}D)=m .
$$

Conversely given the two orders set $A=PR,D=QB$. The red matching
joins all $A$ cycles since $AR=P$ is full, and noncrossing gives
$a+1$ such cycles. Thus it is a tree. The blue tree follows in the
same way. Compatibility of $(A,X),(D,X)$ follows by reversing the
counts, with transitivity already supplied by the trees.

Give each site the values $u_i,v_i$ at its $A,D$ cycles respectively,
normalizing once on each tree. Arbitrary red letters integrate
uniquely to $u$ with $u_i^{-1}u_{Xi}$ the red letter at $i$.
Arbitrary blue letters similarly integrate to $v$ with
$v_i^{-1}v_{Xi}$ the blue letter there. Now $u_{Pi}=u_{Ri}$, so
increments along $P$ are red letters at red sites and trivial at
blue sites. Likewise increments along $Q$ are the blue letters.
Reading the words of test 2 gives exactly
$$
                      u_i^{-1}u_{Xi}=v_i^{-1}v_{Xi} .
$$
This is a reversible substitution in every group. If it forces
triviality, $A,D$ are jointly transitive, since equal values
constant on their joint orbits would otherwise supply a nonconstant
solution before normalization. The permutation cycle inequality
gives $c(A^{-1}D)\le m$ and equality is precisely compatibility.
This proves both directions.

The balancing construction provides the first bound of (1),
including the exponential cost to undo balancing. For the second,
forgetting the colours costs at most $2^m$. The
[free-involution transfer](one-free-involution-in-the-flag-mother.md)
takes each compatible passing triple to $4m$ tetrahedra, with
at most 48 readings up to simultaneous conjugation by its direct
three-row table. Alternatively use the bound for each named pair
$A,D$ there and sum over at most $4^{4m}$ common-order templates.

## Only one permutation between two templates

For a fixed split by colour, in either cyclic order record the
colour sequence and the two noncrossing matchings in the respective
subsequences. This costs at most $2^{2m}4^m$ choices per order.
Name the pairs by first appearance separately in each order,
starting at one marked origin on each. Only a permutation in
$S_a\times S_{m-a}$ and one orientation bit per pair remain.
Forgetting the origins loses at most $(2m)^2$. Thus an unbounded
rate is equivalent to an unbounded rate of successful permutations
for one choice of the two templates and all the orientation bits
at each size. The signed words use just one order per colour. For
example, one may replace all red letters in the blue equations by
their blue words, leaving a presentation on the blue pairs alone.

[Tree and signed substitution checks](verify_two_schreier_orders.py)
