# The joint Schreier action at one prescribed coefficient pair

Use the [eighteen-block action](eighteen-fixed-blocks-and-one-symmetric-fibre-in-the-modular-mother.md)
of
$$
 M=C_2*C_3=\langle b,z\rangle,\quad t=bz,\quad
 P=\langle tbt^{-1},z\rangle,\quad w=t^3z.
$$
Take any $h\ge1$ distinct passing choices at **the same** $Y,Z$,
in one of the prime degrees $d>256$, $d\equiv3\bmod4$ there.
Use the coordinates where the action of $P$ is prescribed. Let
$\rho_i:M\to G$ denote the resulting maps. Write $J$ for the
stabilizer of block 0 in $M$ and $H_i$ for the stabilizer of
$(0,1)$ under $\rho_i$.

The following give exact counts in this imprimitive action.

1. The joint image has order $66060288(d!/2)^{18h}$.
   Every tuple of elements of $G$ agreeing on the signed block
   action occurs as the images of **one word** of $M$.
2. The common refinement has degree $18d^h$. The overgroups between
   $\bigcap_i H_i$ and $J$ form a Boolean lattice of size $2^h$.
   Its elements are exactly $H_I=\bigcap_{i\in I}H_i$, with
   $H_\varnothing=J$. There are $\binom hs$ of relative index
   $d^s$, pairwise nonconjugate even in $M$.
3. Inside this entire interval the subgroups normally generated
   by first returns of $w$ are precisely $J$ and the $h$
   singletons. For $s=|I|\ge2$, even over the binary field,
   $$
        \dim H_1(H_I/R(H_I);\mathbb F_2)
                 \ \ge\ 1+\frac{d-21}{2} d^{s-2}.
   $$
   Here $R(H_I)$ is the normal closure in $H_I$ of the based
   first returns.

In particular the fixed coefficient condition is consistent with
the maximum possible simultaneous independence in the alternating
factors. At a maximizing pair the number of singleton overgroups
is exactly $E_d$ of the eighteen-block comparison. This statement
does not estimate $E_d$ by the order of one image.

## Joint image

Let $A=A_d^{18}\lhd G$ be the independent even permutations on
the blocks. The signed block homomorphisms $\rho_i\bmod A$ are
identical. Indeed in the construction the signs of $K,Z$ are
fixed, and the coordinate changes also have fixed signs. Write
$D$ for the kernel of this common map on $M$. The image of $D$
under each $\rho_i$ is $A$, and the image of $P\cap D$ is the
full diagonal copy of $A$ since $\rho_i(P)=G$ with identical
restrictions.

Project $D$ to the $18h$ simple factors. Two projections at
different blocks have different kernels by the diagonal copy.
If two at the same block had the same kernel, their induced
automorphism of $A_d$ would fix every element by that same
diagonal copy. The two projections would be equal. Conjugating
by $P$ carries equality to every block, giving
$\rho_i|_D=\rho_j|_D$. Since $M=DP$ and the maps already agree
on $P$, this contradicts their distinctness.

Thus the image of $D$ is the full product. For completeness,
project to all but the last factor and induct. The last image of
the kernel of that projection is normal and either full or
trivial. In the trivial case the last factor would be a simple
quotient of the previous product. Its mutually commuting normal
factor images force it to use exactly one factor, contradicting
the distinct kernels. This proves the image formula, including
the common signed quotient of order $66060288$.

## Intermediate subgroups

On block 0 the action of $J$ on tuples contains $A_d^h$, hence
is transitive. An intermediate subgroup corresponds to a block
containing the all-ones tuple. Its stabilizer contains the product
of the coordinate point stabilizers $A_{d-1}$. If any element
moves the base point at coordinate $i$, conjugate the $i$th
point stabilizer by it. This gives a distinct point stabilizer
supported only there. Together they generate $A_d$ in that
coordinate by primitivity. Thus the intermediate subgroup moves
all coordinates in some subset independently and fixes all
remaining base points. Since it contains the original tuple
stabilizer, it is the full subgroup $H_I$ fixing the remaining
coordinates. Distinct subsets give distinct cores in $M$. Indeed
the cosets of $H_I$ are all tuples with common block and those
coordinates, so the intersection of its core with $D$ is exactly
the kernel of the projections onto all blocks in the coordinates
of $I$. The full product distinguishes these conditions.

## A loss of rank in every simultaneous refinement

Singletons pass by construction and $J$ passes by
[descent to blocks](block-quotients-of-the-one-cycle-modular-subgroup-count.md).
For the other direction use that $w$ is conjugate to an element
of $P$. On $18$ blocks the five cycles of $w$ have fibre returns
of types $1,1,Y,Z,YZ^{-1}$ up to inversion and conjugacy, by the
eighteen-block calculation. Because the element in $P$ acts
identically on the coordinates, the same calculation on the
joint action replaces each permutation by its diagonal action
on $s$-tuples. Write $c_s(g)$ for the latter cycle count.
The total number of first returns is
$$
                  2d^s+c_s(Y)+c_s(Z)+c_s(YZ^{-1}).
$$
Each extra coordinate increases a cycle count by at most a factor
$d$, by first return over an old cycle. For cycle lengths $\ell_i$
of $g$ there is the exact deficit
$$
    d c(g)-c_2(g)
       =\sum_{i<j}(\ell_i+\ell_j-2\gcd(\ell_i,\ell_j)).
$$
Indeed a product of two cycles contributes their gcd. For $Y$ the
deficit is $(d-1)/2$. For $Z$ the pairs meeting its unique
five-cycle alone contribute at least $2(d-5)$ since every other
length $\ell\le3$ gives $5+\ell-2\ge2\ell$.
Use $c(Y)+c(Z)+c(YZ^{-1})=d+2$. For $s\ge2$ the displayed total
is at most
$$
                 3d^s-\frac{d-21}{2}d^{s-2}.
$$
On the other hand $H_I$ is free of rank $3d^s+1$, since
$J$ is free of rank four and $[J:H_I]=d^s$. Each return kills at
most one dimension in its abelianization, proving the bound.

[Checks of the signed image and return words](verify_eighteen_clock.py)
 · [Joint action and cycle calculations](verify_joint_schreier.py)
