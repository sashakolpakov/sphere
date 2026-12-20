# A fixed commutator and a fixed epimorphism on nine blocks

Use right actions of the mother
$$
      \mathcal L=C_6*C_6=\langle a,b\mid a^6=b^6=1\rangle,\qquad
      f=a^{-1}bab^{-1}.
$$
Keep the entire action of $\langle a,f\rangle$ fixed. Its image already
equals the target of the extension to $\mathcal L$. The nine blocks are
the only nontrivial block system of either action.

On $d\ge10$ sheets choose an even involution $Y$ and odd permutation
$Z$ generating $\mathfrak S_d$, with
$$
                        c(Y)+c(Z)+c(ZY^{-1})=d+2.
$$
Use blocks $0,\ldots,8$ with permutations
$$
   P_0=(0\,5)(1\,2\,6)(3\,8)(4\,7),\qquad
   T_0=(0\,1\,3)(2\,4)(5\,7)(6\,8),
$$
$$
   F_0=P_0^{-1}T_0P_0T_0^{-1}=(0\,2\,6\,5\,4\,3)(7\,8).
$$
Lift $P_0,F_0$ to $P,F$ by the following outgoing sheet permutations.
All unlisted transports are the identity.
$$
\begin{array}{c|rrrr}
 P&3:Z&8:Z^{-1}\\
 F&1:Y&2:Y^{-1}&3:Z&8:Z^{-1}
\end{array}
$$
Count lifts $T$ of $T_0$ satisfying
$$
    P^{-1}TPT^{-1}=F, \qquad
    T^{|C|}\ \text{fixes every sheet over each cycle }C\text{ of }T_0 .
                                                                    \tag{1}
$$
Require the based first returns of $a,b,f$ to normally generate the
point stabilizer of $a\mapsto P,b\mapsto T$. Equivalently use the
positive presentation on $P$ cycles with one word per $T$ cycle.
This follows by [turn graph integration](individual-cycle-thinning-in-the-commutator-mother.md#the-return-words)
since $\langle P,F\rangle$ is transitive and the commutator count
below is exact. Passing to $\mathcal L$ leaves the free mother's
test unchanged since conjugates of the sixth powers are already
powers of based returns.

Let $U_d$ be the maximum passing count over these fixed choices.
Then
$$
     U_d\le48 S_{270d},\qquad
     S_N\le C^N\max_{360N+4\le d\le420N+5} U_d .                  \tag{2}
$$
All numerical solutions at a fixed choice give different kernels in
$\mathcal L$ even before normal generation. There is no loss from
naming sheets or conjugating subgroups.

## The image before choosing the second generator

In the displayed coordinates
$$
   \langle P,F\rangle =
     \{(s_0,\ldots,s_8)\in\mathfrak S_d^9:
          \textstyle\prod_i\operatorname{sgn}s_i=1\}
                              \rtimes\mathfrak S_9 .                \tag{3}
$$
The upper inclusion for both $\langle P,F\rangle$ and the full action
follows since all three generators $P,F,T$ have even total transport
sign. For $T$ multiply the signs on each cycle using (1).

The top group is transitive using just the arrows with identity
transport. The $P$ links join $0,5$ and $1,2,6$ and $4,7$.
The $F$ links $02,65,54,43,78$ complete the connections.
The triple $P_0^2$ contains $1$ and two sites of the six-cycle of
$F_0$. Its translates by $F_0$ connect seven blocks. Components
of all conjugate triples have equal sizes, hence form one part.
Connected triples generate the alternating group. Indeed add
a triple meeting the set already generated. With two old sites
conjugation gives triples with the new point and every pair of old
sites, allowing inverses. With one old site conjugate the triple
to change that site and take the product with the inverse of the
original to get a triple with two old sites. This adds both new
sites in succession. Finally $P_0$ is odd.

Let $K$ be the kernel on blocks. The stabilizer of any block induces
$\mathfrak S_d$ there, since paths of identity transport can access
and return from the $Y,Z$ arrows. The image of $K$ there is normal
with quotient of order at most $8!$, hence contains $A_d$.
Therefore $K'$ is subdirect in $A_d^9$.

A subdirect subgroup of copies of a nonabelian simple group is a
product of diagonals, allowing automorphisms on the coordinates.
Indeed on forgetting the last coordinate the kernel there is normal,
so is the whole factor or trivial. In the latter case the last
projection is a surjective map from the earlier product of diagonals
by induction. Just one factor maps onto it since their normal images
commute. Thus paired diagonal coordinates give an intrinsic partition,
here preserved by $\mathfrak S_9$.

The single diagonal is impossible. Both $P^2$ and $P^3$ fix a block
pointwise, so their conjugations on this diagonal are trivial by
injectivity of that projection. Thus $P$ centralizes the diagonal.
The image of $\langle P,F\rangle$ acting by conjugation would be
cyclic, though it contains all inner automorphisms of the diagonal.
Hence $K'=A_d^9$. Finally $F^6\in K$ has odd transports at eight
blocks, all except $1$. The six-cycle gives one odd return at each
site and the doublet gives the cube of an odd return. The translates
of this sign vector span the entire even subspace by taking pairwise
sums. This proves (3).

The alternating factors act independently and primitively on their
blocks. An invariant class meeting distinct blocks therefore contains
both blocks, and the top action forces the indiscrete relation.
The only proper nonsingleton partition is the nine blocks.
Each alternating factor has its own support and trivial centralizer
there. Hence an isomorphism commuting with $P,F$ is the identity.
Equality of kernels would induce an automorphism of (3) fixing
$P,F$ and hence every element, proving the assertion on kernels.

## All free choices are on a single fibre

Use path order $iD Z=(iD)Z$. The complete solution list to (1)
consists of lifts for permutations $D$ satisfying
$$
                    D^2=Z D Y .                                    \tag{4}
$$
Give $T$ transport $D^{r_j}$ at block $j$ with
$$
                  r=(1,-2,-1,1,1,-1,-1,1,1).
$$

Indeed first change coordinates independently in the nine blocks
to make $T$ bare, and $P$ bare except for its doublets $38,47$.
This is possible since all cycles split. To see simultaneity take
a tree in each $T_0$ cycle, the $P_0$ link $05$ and two edges of
its triple. These eight edges form a spanning tree. Normalize on
the tree and use splitting on the omitted arrows. Denote the
transports on $38,47$ out of blocks $3,4$ respectively by $B,D$.
The commutator now reads
$$
           (D^{-1},B^{-1},B,B,D,1,D,D^{-1},B^{-1}).
$$
At block $j$ identify sheet $x$ in a new table with $xD^{e_j}$
in this normalized one, where
$$
                e=(0,-1,-1,1,0,0,-1,1,0).
$$
An arrow $i\to j$ with transport $M$ now has transport
$D^{e_i} M D^{-e_j}$. This gives the asserted $T$ since
$r_i=e_i-e_{iT_0}$. It gives exactly the prescribed pattern for
$P,F$ with coefficients $\widetilde Z=D B$ and
$\widetilde Y=D^{-1}B^{-1}D$ satisfying (4).

The isomorphism to the original $P,F$ chart uses the same change
of sheet coordinates on all blocks since the common bare links
connect them. Thus simultaneous sheet conjugation puts
$\widetilde Y,\widetilde Z$ back to $Y,Z$ and gives the claimed form
in the original names. Conversely take $B=D^{-1}Z$ for each root
of (4). Block $0$ of $T$ reads $D$ directly.

In the bare $T$ coordinates the $P$ letters at $0,1$ are $u_i,w_i$
on sheet $i$. The $T$ doublets at $57,68$ force the letters at
$7,8$ to be $u_i^{-1},w_i^{-1}$. The other rows say
$$
            u_i w_i=w_{iB},\qquad w_i=u_{iD}.
$$
Eliminating $u$ gives precisely $w_i w_{iD}=w_{iZ}$. Also
$c(P)=c(T)=4d$ and $c(F)=c(Y)+c(Z)+c(ZY^{-1})=d+2$.
The [positive commutator theorem](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md)
gives the first part of (2). The [universal symmetric extension](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md)
uses exactly (4) and these last words, with function products
written in the opposite convention. It gives the converse,
even with its extra cycle restrictions on $Z,D$.

## Block systems before imposing symmetric generation

More generally start with **any** connected passing pair $P,T$
on $9n$ sites in the universal positive recoding, possibly with
nonalternating Nielsen permutation $\rho$. Every invariant partition
with more than one part has these properties.

1. Every block lies in one of the nine roles. Every cycle of $P,T$
   projects with its length unchanged.
2. The quotient is the same recoding on a quotient of the indices.
   Specifically, equivalence of two indices must be respected by
   $\rho$ on both rows, with output row included. These index
   partitions are in bijection with the stated block systems.
3. The quotient passes. If each block has $d$ sites and $R_C$ is
   the transport on first return to one block on a quotient
   commutator cycle $C$, then
   $$
                         \sum_C(d-c(R_C))=2d-2 .                  \tag{5}
   $$

Here is a rank argument valid for arbitrary positive permutation
pairs with unimodular cycle incidence. Write $P_*,T_*$ for the
permutations on blocks. Over any prime field, restrict the incidence
map from $P$ to $T$ cycle values to inputs pulled up from $P_*$.
The result is the coarse incidence map followed by repeating each
$T_*$ value on the cycles over it, multiplying each copy by the
ratio of fine to coarse cycle lengths. This map is injective.
Thus the number of coarse $T_*$ cycles with some ratio nonzero
modulo the prime is at least $c(P_*)$. Interchanging the roles
using the transpose shows that the two cycle counts agree and
**above each coarse cycle the ratios have gcd one**.

In the nine roles all fine cycles have length two or three. If a
block is fixed by $P$, it contains a whole triple and a whole
doublet by the gcd assertion. The triple itself contains sites on
both a $T$ triple and a $T$ doublet. Thus the block's $T_*$ period
divides both two and three. It is fixed by both permutations,
contrary to transitivity on more than one block. The same argument
applies starting from $T$. This proves length preservation.

Start at the common site of the two triples, role $1$. Lengths
recognize this role on the quotient. Following the two permutations
recovers $0,3$ and $2,6$, then $5,4,8,7$, with the same index
in the coordinates before normalization. Thus every one of these
roles is a union of whole blocks, with the same index partition.
The two $P$ doublets joining $3,4$ to $7,8$ according to $\rho$
are exactly the remaining compatibility condition. Conversely these
conditions make every arrow well defined on the blocks and hence
give an invariant partition. In the alternating case these are
precisely the common index partitions of $D,B$.

Write $n=hd$. The quotient words are obtained by identifying letters,
and every fine word maps to a single coarse word by length preservation.
Hence the coarse presentation is trivial. The comparison of $P$ and
$TPT^{-1}$ is transitive by invertibility, so the same holds on the
quotient. There are $4h$ coarse cycles of each generator. The cycle
inequality gives $c(F_*)\le h+2$, and $c(F)=hd+2\le d c(F_*)$.
Since $F_*$ is even, $c(F_*)$ has the same parity as $9h$.
Thus $c(F_*)=h+2$. Subtracting the fine count from $d$ times the
coarse one proves (5).

[Checks of the lift, kernel on blocks, index partitions and returns](verify_fixed_nine_block_image.py)
