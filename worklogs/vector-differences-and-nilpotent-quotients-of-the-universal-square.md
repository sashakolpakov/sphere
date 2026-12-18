# Vector differences and nilpotent images of the universal twisted square

Let $Y,Z$ be permutations of a finite set $\Omega$. Consider roots $D^2=YDZ$ in the [universal square of the flag mother](universality-of-the-pure-twisted-square-in-the-flag-mother.md). The native abelian matrix over a field is
$$
                      (M_D x)_i=x_i+x_{Di}-x_{Zi}.
$$
Every passing root has $M_D$ invertible over every field. If $\langle Y,Z\rangle$ is a finite $p$-group, there is **exactly one root in the full symmetric group having $M_D$ invertible over $\mathbb F_p$**. It is computable inside $\langle Y,Z\rangle$. More generally every passing root descends through every nilpotent quotient of the coefficient action, whether or not preservation of the quotient was assumed. The argument yields a linear mixed determinant as well.

## A separated vector determinant

Fix a field $k$ and a reference root $Q$. Suppose there are distinct vectors $f_i\in k^r$ and two affine maps with linear parts $A_Q,B_Q$ sending $f_i$ to $f_{Qi},f_{Yi}$, respectively, for every $i$. For any other root $D$, put $w_i=f_{Di}-f_{Qi}$. The two copies of $f_{QDi}$ cancel, giving
$$
                     A_Qw_i+w_{Di}=B_Q w_{Zi}.                 \tag{1}
$$
Indeed the left side is $f_{D^2i}-f_{Q^2i}=f_{YDZi}-f_{YQZi}$. A constant term in either affine map disappears in taking differences.

Unlike the [scalar divided differences](group-increments-separating-two-roots-of-the-universal-square.md), this uses the additively separated matrix
$$
 L_{D,Q}=P_D\otimes I_r+I\otimes A_Q-P_Z\otimes B_Q,
                    \qquad (P_Dx)_i=x_{Di}.                     \tag{2}
$$
Suppose each root in a family admits such an assignment in a common field and dimension, for which $L_{Q,Q}$ is nonsingular. Then the family has at most $\binom{2rn}{rn}$ members for $n=|\Omega|$. Off the diagonal (1) gives a nonzero kernel vector. On the diagonal use the assumed nonsingularity. On writing (2) as $U_D+V_Q=[U_D\ I]\,[I\ V_Q^t]^t$, Cauchy–Binet expresses the scalar determinant matrix as a sum of at most $\binom{2rn}{rn}$ rank-one matrices. The assignments and linear parts may vary with the reference root. A bounded list of dimensions can be handled separately. Taking $f_i=e_i$ always gives (1), but it uses $r=n$ and does not establish nonsingularity of (2) on the diagonal.

## The modular argument and a canonical root

If the coefficients on the two sides of (1) are matrices in a common finite $p$-group acting on a space over $\mathbb F_p$, they have a common flag with trivial one-dimensional quotients. Indeed the number of fixed vectors in each nonzero quotient is divisible by $p$ by orbit counting, and zero is fixed. Induct on dimension after choosing a fixed line. Project (1) to the top trivial quotient. Its scalar matrix is exactly $M_D$, so if $M_D$ is invertible, all $w_i$ lie in the previous flag subspace. Repetition gives $w_i=0$. The argument still works if the two coefficients vary from equation to equation inside the same $p$-group.

For any reference root $Q$ such that $\langle Q,Y\rangle$ is a $p$-group, take $f_i=e_i$ and the natural permutation matrices. The modular argument proves that every root with invertible $M_D$ over $\mathbb F_p$ equals $Q$. Also $Z=Q^{-1}Y^{-1}Q^2$ lies in this group. Its permutation matrix and that of $Q$ preserve a common flag with trivial quotients, so $M_Q$ itself is triangular with diagonal one. The pullback convention for $P_Q,P_Z$ merely takes inverses of the natural permutation matrices, staying in the same group.

When $F=\langle Y,Z\rangle$ is nilpotent, the map $T(g)=YgZg^{-1}$ on $F$ has a unique fixed point $q$. Let $\gamma_1F=F$, $\gamma_{j+1}F=[F,\gamma_jF]$. Equality of $g,h$ modulo $\gamma_jF$ implies equality of $T(g),T(h)$ modulo $\gamma_{j+1}F$, since the image of $\gamma_jF$ in the latter quotient is central. Iterating from the identity stabilizes after at most the nilpotency class, and two fixed points agree at each successive quotient. The fixed equation says $q^2=YqZ$. For a $p$-group this gives the claimed unique $\mathbb F_p$-nonsingular root on all of $\Omega$.

For instance, on three sites take $Y=Z=(1\ 2)$. The canonical root is the identity. Both 3-cycles are also permutation roots, since conjugation by $(1\ 2)$ inverts them. Their native matrices are singular modulo two. The modular test selects exactly the canonical root even though the equation has solutions outside the coefficient group.

## Descent without assuming that the root preserves the fibres

Let $\pi:\Omega\to\Lambda$ intertwine $Y,Z$ with $Y',Z'$ on $\Lambda$, and suppose $\langle Y',Z'\rangle$ is a $p$-group. Let $q$ be its canonical root. For a root $D$ upstairs put
$$
                  w_i=e_{\pi(Di)}-e_{q\pi(i)}\in\mathbb F_p^\Lambda .
$$
Now $q w_i+w_{Di}=Y'w_{Zi}$, by the same cancellation. Invertibility of $M_D$ over $\mathbb F_p$ implies $w_i=0$, so $\pi D=q\pi$. This proves preservation of all fibres and identifies the induced root.

The descent also holds for a finite nilpotent coefficient image on $\Lambda$ if $M_D$ is invertible at every prime dividing its order. To see this on one transitive orbit, write the finite nilpotent group as a direct product of its Sylow subgroups. A point stabilizer is the product of its intersections with those subgroups: the primary components of any element are powers of that element. Its coset set therefore identifies with the product of the corresponding Sylow coset sets. Each coordinate is a $p$-group quotient action, and the coordinates jointly distinguish the sites. The canonical root projects to the canonical root of each coordinate by the fixed-point construction. For several orbits first apply the argument to the set of orbit names, on which the coefficient action is trivial; nonsingularity then prevents $D$ from moving between their preimages. Equivalently, extend each primary coordinate by a fixed symbol on the other orbits. For a trivial coefficient image the equation itself has the unique root equal to the identity on that image. With a map from a nontrivial upstairs action to such an image one uses invertibility of $M_D$ over any field to force descent to its orbit names. In particular when the original coefficient action is finite nilpotent the canonical root is the **only possible fully passing root**. For mixed primes this gives no automatic integral group test for that candidate.

## Uniqueness inside prescribed blocks

Let $Q$ be a reference root, $H=\langle Q,Y\rangle$, and suppose $H$ preserves a block system. Let $D$ be another root and suppose $Di$ and $Qi$ are already known to be in the same block for each $i$. On an $H$-orbit of blocks choose a representative block $C_0$ and elements $s_C\in H$ taking it onto every block $C$ of that orbit. Suppose that the setwise stabilizer of $C_0$ acts on $C_0$ through a $p$-group. Then invertibility of $M_D$ over $\mathbb F_p$ forces $Di=Qi$ throughout that orbit of blocks.

Indeed $w_i=e_{Di}-e_{Qi}$ is supported in $C=[Qi]$. Transport it back to $C_0$ by $s_C^{-1}$, and transport equation (1) back from the common target block $QC=[QDi]=[D^2i]=Y[QZi]$. Its two coefficients become the permutations induced by
$$
                  s_{QC}^{-1}Q s_C,qquad s_{QC}^{-1}Y s_{[QZi]} .
$$
Both belong to the indicated block stabilizer. The union of the blocks in the orbit is preserved by $D,Z$ since they induce $Q,Z$ on the blocks. Thus its principal component of $M_D$ is invertible. Apply the common flag there to the transported vectors. This proves uniqueness on the entire block orbit even when $H$ has an unrestricted action on the set of blocks. The same proof with coordinate vectors indexed by a stabilizer-invariant partition of $C_0$ identifies the induced action whenever the stabilizer has a $p$-group image on those parts; transport that partition to every block using $s_C$. These conclusions can be iterated along a block chain using different primes at different levels if all the required modular matrices are nonsingular.

[Checks of the vector identity, modular uniqueness, descent and block transports](verify_vector_twisted_roots.py)
