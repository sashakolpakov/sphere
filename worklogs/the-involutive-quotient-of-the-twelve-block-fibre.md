# The involutive quotient of the twelve-block fibre

In the [free fibre](a-free-fibre-on-the-twelve-modular-blocks.md)
use cyclic indices modulo three and compose permutations rightmost
first. Write
$$
 t_i=x_i x_{i-1},\quad r_i=t_i x_{i+1}t_i^{-1},\quad
 s_{i-1}=t_i^{-1}x_{i+1}t_i,\qquad L=r_0r_1r_2 .
$$
The group $W$ to kill is a point stabilizer in the free group
modulo the first returns of $x_0,x_1,x_2,L$ with access paths.
Consider transitive finite actions where the $X_i$ are involutions
(fixed sites allowed) and $L$ acts trivially. They are the actions of
$$
 \Gamma=\langle x_0,x_1,x_2\mid x_i^2=1,\ L=1\rangle .
$$

**Result.** The second derived subgroup of $\Gamma$ has index
108 and infinite pro-2 completion. Among proper finite-index
subnormal subgroups of $\Gamma$ exactly three pass $W=1$.
They are the kernels of the three maps to $S_3$ killing one
generator and sending the other two to distinct transpositions.
The final section also classifies the regular passing actions
without any length restriction on $L$.

## The stabilizer and two four-groups

For a point stabilizer $K\le\Gamma$ one has
$$
 W=K/\langle K\cap\{g x_i g^{-1}:g\in\Gamma,\ 0\le i<3\}\rangle .
                                                        \tag{1}
$$
Indeed all conjugates of the four defining relators are killed by
first returns, since squares at fixed sites are consequences of
the single steps. Factoring them out first leaves exactly the
fixed-site steps. Changing access paths includes all their
$K$-conjugates, so the indicated subgroup is already normal in $K$.

The abelianization is the four-group, with $x_0,x_1,x_2$
the three distinct nonidentity elements. This follows by taking
the exponent vectors of the four relators. Both $r_0r_1r_2$ and
$s_0s_1s_2$ are trivial, by the [two rotation identities](two-rotations-on-the-free-fibre-of-the-modular-mother.md#the-long-returns-already-connect-the-two-orbit-partitions).
Three involutions with product one commute. Consequently each
triple generates a four-group mapping isomorphically to the
abelianization. In particular both rotation equalities are
automatic, even when $W$ is infinite. On each orbit of either
triple the sizes are $1,2,4$ and the corresponding sums of the
three cycle counts are $3,4,6$. The long product fixes all sites.

## Two derived subgroups

Put $a=x_0,b=x_1,c=x_2$, $H=\Gamma'$ and $J=H'$.
Write the four cosets of $H$ as $0,1,2,3$ with $a,b,c$
acting by exclusive-or with $1,2,3$ respectively. The squares
identify reverse arrows with inverses. Pin the three edges at
zero. Let $x,y,z$ name the directed edges
$1\to2,2\to3,3\to1$, with access through zero. We multiply
path letters in traversal order, so the corresponding element
of $H$ in the rightmost convention is the inverse of the
based loop read in that convention.

Trace the word
$$
        L=a c b c a b a c a b c b a b c
$$
from right to left at sites $0,1,2$. This gives
$$
 \begin{array}{l}
 z x^{-1} z^{-1} y^{-1} x^{-1} y x^{-1},\\
 x z^{-1} y z^{-1} y^{-1} x^{-1} z^{-1},\\
 x^{-1} z^{-1} y^{-1} z y^{-1} x y^{-1}.
 \end{array}
$$
The fourth row follows over any group. In the three $r_i$
arrows the four sites form the complete graph with three
matching colours. Reverse arrows carry inverse labels since
$r_i^2=1$ already follows from the squares. The four rows read
the four triangles. Normalize the star at the vertex opposite
the omitted triangle to one. Each imposed row kills one of
the other three labels. This implication survives substitution
of the words $r_i$.

With $(h_0,h_1,h_2)=(x,y,z)$, inverting and cyclically rotating
the displayed rows thus gives
$$
 H=\langle h_0,h_1,h_2\mid
 h_i h_{i+1}^{-1} h_i h_{i+1} h_{i-1} h_i h_{i-1}^{-1}=1,\
 i\bmod3\rangle .                                        \tag{2}
$$
It follows that $H/J=C_3^3$ and $[\Gamma:J]=108$.
More explicitly the quotient by $J$ is the subgroup of
$S_3^3$ with product of the three signs positive. In coordinate
$i$ kill $x_i$ and send the others to two distinct transpositions.
The long word becomes the cube of their product up to inversion
and cyclic shift. Each commutator of two generators gives a
three-cycle supported in the remaining coordinate. The signs
span the even-parity space, proving surjectivity onto the stated
subgroup. It is metabelian of order 108, proving the description.

## Infinite pro-2 completion of $J$

First $J$ has a balanced presentation. Use the regular action of
$\Gamma/J$. The pure involutions give $3\cdot108/2$ undirected
edges. A spanning tree leaves 55 free generators. The two
four-groups act freely, so each has 27 orbits. The bipartite
graph of the [long returns](two-rotations-on-the-free-fibre-of-the-modular-mother.md#the-long-returns-already-connect-the-two-orbit-partitions)
is connected by the identities there. Delete the 53 long rows
of a spanning tree on its 54 vertices. Each deleted row follows
by removing leaves, since on a four-site orbit three triangles
imply the fourth as above. This leaves $108-53=55$ relations.
No pure generator has fixed sites, so by (1) this presents
$J$ itself. Here the deletion uses the four-group actions
directly and requires no hypothesis on the rank of $J$.

Next $d=\dim_{\mathbb F_2}\operatorname{Hom}(J,\mathbb F_2)$
is at least eight. Use the deck group $H/J$ of (2) and extend
scalars to $\mathbb F_4$. For a character $\chi$ with
$\chi(h_i)=\alpha_i$ give the $h_i$ edge at $q$ label
$\chi(q)u_i$. Inverse edges have the negative label at their
other endpoint. On the three relators of (2), after dividing
out $\chi(q)$, the equations are
$$
 (1+\alpha_i\alpha_{i+1}^{-1}+\alpha_i^2\alpha_{i-1})u_i
 +\alpha_i\alpha_{i+1}^{-1}(\alpha_i-1)u_{i+1}
 +\alpha_i^2(1-\alpha_i)u_{i-1}=0.
$$
For either primitive cube root $t$ use $(1,t,t)$, its two
cyclic shifts, and $(t,t,t)$. The first gives rows
$0,(t,t^2,t^2),(1,t,t)$ and the last gives cyclic shifts
of $(1,t^2,t)$. All eight matrices have rank one.
The two-dimensional solution space loses one dimension to
vertex potentials $u_i=(\alpha_i-1)u$. The characters on
$C_3^3$ form a basis over $\mathbb F_4$ and gradients preserve
their summands, so these eight contributions add. Counting
edge labels modulo potentials computes the character space of
$J$ by tree normalization. The dimension is unchanged by
scalar extension.

In a free pro-2 group on 55 generators the $55-d$ relators
independent modulo the Frattini subgroup extend to a free
basis. Indeed one completes their images to a basis there,
and the resulting endomorphism is surjective by the pro-2
basis criterion and hence invertible by finite generation.
Eliminating these generators leaves at most $d$ relators on
$d$ minimal generators for the pro-2 completion. A finite
nontrivial pro-2 group would require strictly more than
$d^2/4$ relators by the Golod–Shafarevich inequality. This
proves infinitude.

## Subnormal stabilizers

Every finite-index $K\le\Gamma$ is now infinite. In particular
if all three involutions act freely then $W=K$ is infinite.
Let $N_i$ be the normal closure of $x_i$ in $\Gamma$. We have
$\Gamma/N_i=S_3$ by the two-involution presentation above.

Every $\Gamma$-conjugate of $x_i$ is an $N_i$-conjugate.
By cyclic symmetry take $i=0$. Since $r_2=t_2 a t_2^{-1}$
commutes with $r_0$, and $s_1=t_2^{-1} a t_2$ commutes with
$s_2$, the two words
$$
                 t_2^{-1}r_0t_2,\qquad t_2s_2t_2^{-1}
$$
centralize $a$. Modulo $N_0$ their images are $b,c$,
respectively, using $t_2=cb$ and $(bc)^3=1$. Thus the
centralizer surjects onto the quotient, proving the assertion.

Suppose $K$ passes and is proper subnormal. It lies in a
proper normal subgroup of $\Gamma$. By (1) it contains a
conjugate of at least one $x_i$. Two different colours would
normally generate $\Gamma$, since killing two leaves the
third killed by $L$. Hence $K\le N_i$ by (1). Intersecting
the subnormal chain with $N_i$ makes $K$ subnormal there.
The conjugate in $K$ normally generates $N_i$ by the preceding
centralizer calculation, so $K=N_i$. Conversely (1) shows each
$N_i$ passes. This rules out all further steps along towers of
normal subgroup inclusions in this quotient. A passing
stabilizer with only one fixed colour, even without subnormality,
must have index divisible by six.

## Regular actions with arbitrary long cycles

Allow $L$ any permutation again and keep $X_i^2=1$. For a
regular image action all cycles of $L$ have the same length
$k$. A pure generator with a fixed site is the identity.
Thus the regular action passes exactly when its image has
the presentation
$$
 \langle x_0,x_1,x_2\mid x_i^2=1,\quad
          x_i=1\ \text{for the identity colours},\quad L^k=1\rangle
$$
with the given markings. Indeed the stabilizer in the free
group is the kernel and first returns generate precisely
the normal closure there obtained by allowing every access
path. With no identity colour the displayed group surjects
onto $\Gamma$, so it is infinite. With one identity colour
it is dihedral of order $6k$, the product of the two surviving
involutions having order $3k$. The long word then has order
exactly $k$. With two identity colours it is $C_2$ and
$k=2$. With three it is trivial and $k=1$. All listed finite
cases pass. This gives at most three regular passing actions
up to simultaneous renaming at each degree. The argument does
not control arbitrary non-subnormal stabilizers.

[Checks of the Schreier words, metabelian image, two trees, binary rank and centralizer](verify_involutive_twelve_block_quotient.py)
