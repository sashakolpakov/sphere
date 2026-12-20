# Reading the two-block presentations along the paths

In the [two block orders construction](two-block-orders-and-a-noncrossing-matching.md)
a registration of $E$ blocks to $I$ blocks gives paths $L_j\to R_j$
alternating the given noncrossing matching and the registered
pairs. Require all paths to have these endpoints, at least one
registered pair each, and no closed circuits.

There is an equivalent test with one generator $y_i$ per **block**
and one word per **path**. On the path from $L_j$ to $R_j$,
read a letter $y_i$ for each step from $E_{i,t}$ to $I_{i,t}$ and
$y_i^{-1}$ for the reverse. Impose the product in traversal order:
$$
                  \prod_{k=1}^{e_j} y_{i(j,k)}^{\epsilon(j,k)}
                          =1 .                                  \tag{1}
$$
The input passes exactly when (1) presents the trivial group.
When the common exponent matrix has full rational rank the
two groups are isomorphic, including torsion and nonabelian
relations. In particular the order of a finite group is preserved.

## Rotating the four roles

For the general paired circle with $c(PH)=r+1$, replace the roles
in each quadruple by
$$
                     (p',w',u',q')=(q,p,w,u).
$$
This preserves $P$ and interchanges the two matchings $M,N$.
The relator on cycles of $D=P H$ becomes
$h_p^{-1}h_qh_u^{-1}h_w$, a cyclic shift of the inverse
of $h_w^{-1}h_ph_q^{-1}h_u$. Take the same pin. Thus this group
is unchanged. The red and new red exponent matrices are
transposes by the crossing formula. Under full rank both rotation
graphs are connected by the additive argument in the
[paired chord proof](arbitrary-paired-noncrossing-chords-in-the-mother.md).
The exact inverse there applies to both, proving isomorphism.
Without full rank neither red presentation passes.

Now use the orders in the two-block construction. Name the
new red letters $v_j$ on the old blue chords $w_j,q_j$, with
positive jump at $q_j$. Use $t_{jk}$ on the new blue chords
$B_{jk},J_{jk}$, with positive jump at $J_{jk}$. For a positive
traversal of a registered pair in block $i$, the forward interval
from $I$ to $E$ encloses just $q_{b_i}$ among these marks.
For a negative traversal the complementary interval has inverse
product since the full walk closes. Hence
$$
                         t_{jk}=v_{b_{i(j,k)}}^{\epsilon(j,k)} .
$$
The old intervals from $p$ to $u$ give
$$
             v_{a_j}=v_{b_j}^{-1},\qquad
             v_{b_j}=t_{j,e_j}\cdots t_{j,1}\,v_{a_j}^{-1}.
$$
Indeed only the interval starting at $p_{a_j}$ contains the
reversed $J$ list at its start. The other new marks in either
interval come in complete nested pairs. Eliminating leaves one
reversed path product per $j$. Substituting $v_{b_i}=y_i^{-1}$
turns it into the inverse of (1). If padding is used the additional
path kills just its own generator.


## Imprimitive registrations

Replace each block by $d$ copies indexed by $s$. Use a
permutation $\pi_i$ of the copies of block $i$:
$$
                  E_{i,t,s}\longleftrightarrow I_{i,t,\pi_i s}.
$$
On each given matching link $\ell$ choose a permutation
$\delta_\ell$ of the copies, with the inverse on reversing that
link. Require the resulting given matching to be noncrossing in
the chosen two orders of blocks of copies. For instance with
all $\delta_\ell=1$ one can repeat the whole first list in
increasing copy order and the second in decreasing copy order.
The internal pairs stay in their own copy and links between the
lists preserve the required reverse ordering.

Read $W_j$ along the base path as in (1), including every
$\delta_\ell$ on fixed links and using $\pi_i^{\pm1}$ on
registered pairs. Act on sheets in traversal order. The lifted
paths have the required endpoints exactly when every $W_j$
acts as the identity. No closed circuit appears, since every
path of the base lifts and uses every copy of each of its steps.

Here is the full extra condition for a pass. Let $Q$ range over
arbitrary groups. Decorate each arrow of $\pi_i$ from $s$ to
$\pi_i s$ with a value $a_{i,s}\in Q$. Transport in the reverse
direction has inverse label, and all $\delta_\ell$ have identity
labels. Require that the only decoration making all $W_j$
identity on both sheets and labels is the trivial decoration.
This is exactly (1) upstairs, since all positions of a registered
block share the same letter. Equivalently each permutation
solution must have a unique lift with the given links held fixed
in every wreath product $Q\wr S_d$. The equations of this test
do not involve any unrecorded sheet identifications.

In particular if (1) holds below and all given links keep their
sheet, all $\pi_i$ are identity by applying (1) in $S_d$. The
same conclusion applies in any coordinates obtained by renaming
the sheets at entire blocks on each side, provided the same
renaming is used at $L_j,R_j$. Conversely for a base satisfying
the endpoint condition, any upstairs pass forces the base
group trivial by projecting the lifted relators to the underlying
path words.

[Word order, inverse and lifted path checks](verify_two_block_path_products.py)
