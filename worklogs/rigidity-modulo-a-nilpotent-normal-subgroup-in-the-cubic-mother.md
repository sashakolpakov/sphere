# Rigidity modulo a nilpotent normal subgroup in the cubic mother

In the [index-six coordinates](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md)
of $\Lambda=S_3*_{C_2}S_3$ fix two permutations $Y,Z$ of a finite
set $\Omega$. Write products rightmost first. For a root $Q$ put
$$
 Q^2=YQZ,\qquad M_Q f(i)=f(i)+f(Qi)-f(Zi).
$$
Triviality of $\langle x_i\mid x_i x_{Qi}=x_{Zi}\rangle$ implies
that $M_Q$ is unimodular. The results apply to that entire
unimodular class. They concern **named** roots, so uniqueness
survives even when retaining the actual block labels and all
coefficient arrows.

## The normal subgroup of differences

**Theorem.** Take two roots $Q,K$ and a nilpotent normal
subgroup $N$ of $L=\langle Q,K,Z\rangle$ containing $Q^{-1}K$.
If $M_Q$ is invertible modulo each prime dividing $|N|$, then
$K=Q$. There is no rank hypothesis on $K$.

In particular a second root over a unimodular one must have
**nonnilpotent** normal closure of its difference in $L$. In
a fixed permutation group containing the coefficients, the
image modulo any nilpotent normal subgroup distinguishes all
the unimodular roots. This allows unrestricted conjugation
on the normal subgroup. The [common flag argument](vector-differences-and-nilpotent-quotients-of-the-universal-square.md)
uses a prime group on the fibre, which need not contain the
full block stabilizer here.

Write $\pi=Q^{-1}K$. Comparing the two squares gives
$$
                 (Q^{-1}\pi Q)\pi=Z^{-1}\pi Z .                \tag{1}
$$
First suppose $\pi$ belongs to an elementary abelian normal
subgroup $E$ of exponent $p$. Let $V=\mathbb F_p[\Omega]$ with
$g e_i=e_{gi}$, and let
$$
                        T=1+Q^{-1}-Z^{-1}.
$$
In the indicated basis $T$ is exactly $M_Q$. It is invertible
on every $L$-submodule and every subquotient of $V$. Indeed it
preserves any invariant subspace and is an injection on it,
hence a bijection by finite dimension.

For an $E$-orbit $B$, its induced group $E_B$ is regular and
elementary abelian. The direct sum $U=\bigoplus_B E_B$ has the
$L$ action induced by conjugating the translations and moving
their blocks. The simultaneous restrictions embed $E$ into $U$.
Importantly, $U$ is a quotient of the submodule of $V$ having
coefficient sum zero on **each** $B$. Send $e_y-e_x$ for
$x,y\in B$ to the unique translation taking $x$ to $y$.
This is linear since one can choose any origin in each $B$,
write $x,y$ as translations from that origin, and subtract.
It is equivariant since conjugation carries the specified
translation to the corresponding translation of the image
block. Its image contains every summand separately. Thus $T$
is invertible on $E$. Equation (1) in additive notation is
$T\pi=0$ there. This proves $\pi=1$.

The same conclusion holds for an abelian normal subgroup.
If $\pi$ has order divisible by $p$, raise (1) to the power
$|\pi|/p$. All three conjugates commute and the resulting
nonidentity element of order $p$ belongs to the characteristic
subgroup killed by $p$, contradicting the preceding argument.

For nontrivial nilpotent $N$, factor the permutation action
by the orbits of $Z(N)$, the centre of $N$. This is a strictly
smaller set since the action is faithful and the centre is
nontrivial. On those blocks the matrix is still invertible
at the necessary primes by restriction to block-constant
functions. By induction on the number of names, $\pi$ fixes
each such block setwise. So the normal closure of $\pi$ is
contained in $N$ and fixes each block setwise. On a block it
centralizes the regular abelian action of the centre, hence
acts by translations. Indeed a commuting permutation is fixed
by its value at one origin. This embeds the normal closure
in a product of abelian groups and the abelian case finishes
the proof.

It is essential to distinguish nilpotent from solvable in
this one-sided theorem. On four names take image lists
$
 Q=(1,0,3,2),\qquad K=(0,2,3,1),\qquad
 Y=(1,2,3,0),\qquad Z=(2,1,0,3).
$
Both squares hold, the coefficients are transitive and satisfy
$c(Y)+c(Z)+c(Y^{-1}Z)=6$. The reference group is trivial.
The fixed sites 1 and 3 of $Z$ first give $x_0=x_2=1$,
and the other two rows then give $x_1=x_3=1$.
The joint group is $S_4$ since the four-cycle and its
transposition $Z$ generate a dihedral group of order eight
and $K$ has order three. The difference is a three-cycle
with normal closure $A_4$, which is solvable. Here
$|\det M_K|=2$, so this example concerns a theorem assuming
rank only on the reference.

## A unique lift from a quotient action

Suppose $P=\langle Y,Z\rangle$ is transitive. Fix a block
system for $P$ and prescribe the permutation $q$ induced on
it by the unknown root. For a root $Q$ preserving the system,
let $J_Q$ be the group induced on one block $B$ by its setwise
stabilizer in $\langle P,Q\rangle$. Define $J_0$ likewise for
$P$. Thus $J_0\le J_Q$ and $J_0$ is transitive on $B$.

**Theorem.** There is at most one unimodular root with the
given block action among roots for which $J_Q$ contains a
regular normal nilpotent subgroup $R$ with nilpotent quotient
$J_Q/R$ of order coprime to $|B|$. The subgroup and the
coordinates of the regular action need not be given. If a
common regular normal nilpotent subgroup in the induced
actions is specified in advance, the coprimality hypothesis
can be dropped. In that version use the image of $J_0$ in
the normalizer modulo $R$ in place of $J_0/R$ throughout.

In fact $R$ lies in $J_0$. The order of $J_0$ is divisible by
$|B|=|R|$, while $J_0/(J_0\cap R)$ has order coprime to $|B|$.
Hence $J_0\cap R=R$. Within $J_0$ we can now recognize $R$
as exactly the elements whose order has prime divisors only
among those of $|B|$. This is independent of $Q$.

Use any coefficient paths from $B$ to all other blocks as
coordinates. Each coefficient arrow is then a permutation in
$J_0$, and the arrows of $Q$ are in $J_Q$. Write $z$ for the
action of $Z$ on blocks and $Y_i,Z_i,Q_i$ for the arrows
starting in block $i$. They satisfy
$$
                    Q_{qi} Q_i=Y_{qzi}Q_{zi} Z_i.              \tag{2}
$$
The block matrix $M_q=1+[q]-[z]$, with $[q]f(i)=f(qi)$, is
unimodular since $M_Q$ is invertible in every characteristic
on block-constant functions.

In a finite nilpotent group the left unknowns $(Q_i)$ of
(2) have a unique solution for arbitrary right-hand data
$(Y_i,Z_i)$ when $M_q$ is unimodular. For an abelian group
apply the integral inverse of $M_q$. For a general nilpotent
group first solve modulo the centre by induction, lift
arbitrarily and correct the errors in the centre by this
same abelian calculation. In particular all arrows modulo
$R$ must equal the unique solution in $J_0/R$, since that
group is a subgroup of the nilpotent $J_Q/R$ and its own
solution works in the larger group too.

For two candidates all arrows thus agree modulo the **same**
$R$. In these coordinates both normalize the product of
the copies of $R$ on the blocks. Their difference belongs
to that nilpotent product. Its intersection with the joint
permutation group satisfies the first theorem, proving
uniqueness.

For a concrete infinite family let there be $b\ge2$ blocks
of odd prime size $p$. Take $Q$ along the block cycle with
identity transports except for adding one on the closing
arrow. Take $Z$ to negate the first block and fix the rest.
Set $Y=Q^2 Z^{-1}Q^{-1}$. On the first block $Y^b$ is a
reflection distinct from $Z$ since $Y$ has one reflected
arrow and one translation in one turn, possibly combined.
Thus the coefficients are transitive. The group on the
block is dihedral of order $2p$. All rows outside the first
block kill their $Q$ successors, leaving only the second
block of letters. The rows at the first block kill those
too. This family has unimodular roots with block stabilizers
of mixed order. The coefficient cycle equality also holds.
Indeed $Y$ has $(p+1)/2$ cycles and $Z$ has
$bp-(p-1)/2$ cycles. Also $Y^{-1}Z$ moves once round the
blocks backwards with two negations and one translation
of size one per turn, hence has one cycle.

### Prime degree and chains

For $|B|=p$ prime this applies to **every solvable** $J_Q$.
Indeed a minimal nonidentity normal subgroup in such a group
is elementary abelian, by taking derived groups and then
prime torsion. Its orbits are blocks, so it is transitive
in prime degree. It acts regularly, hence is cyclic of order
$p$. Its centralizer on these $p$ points consists of its own
translations, so $J_Q/R$ embeds in the cyclic automorphism
group of order $p-1$. In particular a second solvable lift
cannot be obtained by a different choice of affine coordinates.

More generally take any prescribed chain from singleton
blocks to a quotient of degree $b$, requiring the regular
normal subgroup criterion at each step, on the action of
the current block stabilizer on its children. Given the
coefficient arrows at the original degree, each unimodular
root at degree $b$ lifts at most once through the whole chain.
Every induced matrix is unimodular by the same restriction
argument. For the full group test, every induced return
group is trivial as well, since assigning every letter to
its block letter is an epimorphism of the presentations.

At degree $n$ the chain need not be specified to retain an
exponential bound. A transitive coefficient action has at most
$n^{O(\log n)}$ block systems. Indeed a block containing one
fixed point is the orbit of the block stabilizer, an overgroup
of the point stabilizer of relative index at most $n$.
Successively adjoining at most $\log_2 n$ elements suffices
to generate this overgroup over the point stabilizer, since
each strict step at least doubles the index. Each adjoined
element is specified by the image of the fixed point, up
to right multiplication by its stabilizer. One block fixes
the whole system. A strict chain has length at most
$\log_2 n$, so even all the chains together cost only
$\exp(O(\log^3(2n)))$.

Consequently, for fixed transitive coefficients the number
of unimodular roots with some such chain ending at degree at
most $b$ is bounded by
$$
                      \exp(O(\log^3(2n)))\, b! .
$$
In particular a chain to one point has subexponential
inventory. A quotient of degree $O(n/\log(2+n))$ gives
exponential inventory even with no restriction on that
quotient. The restriction is on the induced groups **below**
it. This proof permits primitive nonsolvable action on the
quotient and gives no saving when the only chain allowed
leaves the full degree there.

[Checks of the permutation module, translation equations and quotient lifts](verify_relative_nilpotent_roots.py)
