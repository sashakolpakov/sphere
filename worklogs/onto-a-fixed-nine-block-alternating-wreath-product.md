# Onto one fixed nine-block permutation group at each size

Use the cubic mother $\Lambda=C_3*C_3=\langle P,Q\mid P^3=Q^3=1\rangle$
and the one word $w=PQP^{-1}Q^{-1}$. For each $m\ge1$ put
$$
       b=3\text{ for odd }m,\quad b=4\text{ for even }m,
       \qquad k=3m+b,\qquad p=2k+1.
$$
There are exactly $(m!)^2$ choices in the family below. **Every one**
gives an epimorphism
$$
           \Lambda\twoheadrightarrow A_p^{\,9}\rtimes (C_3\times C_3)
$$
in degree $9p$, with the top group translating the nine blocks.
Their point stabilizers in the mother are pairwise nonconjugate before
the first-return test. The generators have no fixed cosets, and only
one matching in the table varies.

Let $h_m$ count the choices for which the based first returns of $w$
normally generate the point stabilizer. Then
$$
       h_m/(48m)\le S_{2m},\qquad
       S_N\le\sum_{12N\le m\le19N-1} h_m .
$$
So the unrestricted question already occurs among these epimorphisms
with this **exact** image, even at composite $p$. For their passing
fraction $f_m$, unbounded $m^2 f_m^{1/m}$ is equivalent to unbounded
$\log(S_N)/N$ by Stirling. The factorial count is of distinct candidate
subgroup classes. It does not count the classes surviving the word test.

## The two permutations

Take a full numerical cycle $t$ on $3m$ letters, starting at zero.
Let $y$ map the three residues modulo three cyclically, by any bijection
from zero to one and any bijection from one to two. The third is forced
by $y^3=1$. This gives the two independent permutations of $m$ letters.

Form a permutation $\pi$ on $k$ letters by placing the transposition
$(1\ 2)$ on the prefix $0,\ldots,b-1$, fixing its other sites, and
putting $y$ on the remaining interval. Use exactly the
[opened polygon table](opening-the-polygon-in-the-cubic-mother.md).
Thus $U$ swaps $u_i,v_i$ and fixes $e$, $V$ swaps $u_i,v_{i+1}$ for
$i\ne0$ and swaps $e,u_0$, fixing $v_1$, and $T$ swaps $u_i,v_{\pi i}$
and fixes $e$. With $K=UV$ the table is
$$
                       \begin{pmatrix}
                       1&1&1\\1&K^2&V\\1&U&T
                       \end{pmatrix}.
$$

## Exact image on one block

All three permutations are even since $k$ is even. They generate $A_p$.
Indeed $K$ is a full cycle. Number it from $v_1=0$ so that $u_1,u_2$
are $1,2$ and $v_2$ is $-1$. The permutation $UT$ acts on the $u$
indices by $\pi$, on the $v$ indices by $\pi^{-1}$, and fixes $e$.
Consequently
$$
               g=(UT)^3=(-1\ 0)(1\ 2).
$$
Its conjugate by $K^3$ is $(2\ 3)(4\ 5)$. Their commutator is a 3-cycle
on $1,2,3$. Conjugating by $K$ gives all consecutive triples. They
generate $A_p$. For instance the first two generate $A_4$ on four
letters, and at every further step conjugating the next triple by the
alternating group already obtained gives all triples through the new
letter.

## All nine factors are independent

Let $J$ be the image of the kernel of the block translation action.
It lies in $A_p^9$, since all table entries are even. Its projection
to the reference block contains each of the four nonreference entries:
traverse the rectangle through that entry and three reference ones.
Thus the projection is $A_p$, and the same holds on all blocks by
translation.

The nine restrictions of $w$ are the nine rectangle permutations up
to conjugacy and inversion. One is $K^2$, of order $p$. The other
three single entries are involutions. The two differences of $K^2$
with $U,V$ are reflections. The difference of $U,T$ has order six.
The last rectangle is $UVT$ up to inversion and cyclic conjugacy by
$V(K^2)^{-1}U=UV$. It contains the transposition $(v_0\ e)$ as a
cycle, so has even order. Only $VT$ could also have order $p$.
In particular the set of blocks on which $w$ has order $p$ has
cardinality one or two.

Two coordinate projections of $J$ with equal kernels would be related
by an automorphism of $A_p$. Translating that pair by any block shift
would give another such pair since $J$ is normal in the image. The set
of order-$p$ restrictions of $w$ would then be invariant under a
nonzero translation and have size divisible by three. Thus the kernels
are pairwise distinct.

For clarity, a subdirect product of copies of a nonabelian simple
group with pairwise distinct projection kernels is the full product.
Induct on the number of coordinates. The kernel of the projection
onto the first factors has normal image in the last one. If trivial,
the last projection factors through the product of the first factors.
Their images are commuting normal subgroups, so exactly one surjects,
giving a repeated kernel. The alternative gives the entire last factor.
This applies since $p\ge13$. Hence $J=A_p^9$. The full block group
is attained and the image is contained in the indicated semidirect
product, proving equality.

### No finer block system is available

The entire lattice of invariant equivalence relations is fixed.
Within one natural block the alternating factor acts primitively.
If two points in different blocks are equivalent, moving the first
by its own alternating factor while fixing the second puts its entire
block in the same equivalence class. Translation now gives all natural
blocks. Thus apart from equality every invariant equivalence relation
is the pullback of a congruence on the regular $C_3^2$-set. There is
the nine-block system, four three-block systems and the indiscrete
one.

Moreover, among proper nontrivial block quotients the nine-block
action is the only one that passes the same word test. Its point
stabilizer is the commutator subgroup of $\Lambda$, normally generated
there by the first returns of $w$ on the nine cosets. Indeed these
are all conjugates of $w$ up to conjugacy in that subgroup, and
imposing $w=1$ in $\Lambda$ gives $C_3^2$. For any three-block
quotient the point stabilizer still maps onto a line in $C_3^2$ while
all the return words map to zero. In particular passing and
failing fine actions cannot be distinguished by the list of block
quotients and their return tests.

## Distinguishing the actions and testing the word

Only the $K^2$ rectangle is a full $p$-cycle. In particular $VT$
fixes $u_1$, by the transposition on the prefix. An equivariant
isomorphism of two of the actions induces a translation on the nine
block labels, because the two equivariant projections differ by a
translation on one site and hence everywhere by transitivity. The
unique full rectangle forces that translation to be zero. The five
reference entries identify all the fibres up to one common change of
names. This must commute with $U,V$, so it fixes $e$ and its entire
$K$-orbit. Thus $\pi$ and both original bijections are recovered.
Transitive actions of a named group are isomorphic precisely when
their point stabilizers are conjugate.

By the opening calculation the group test is the fixed polygon test
for $\pi$. On the $y$ interval alone, the two letters are $y,y^{-1}t$.
The first advances the residue, the second preserves it, so the
commutator preserves it. In the
[interval table](interval-substitution-in-the-three-involution-mother.md#an-exact-rule-for-exchanging-two-arrows)
the two cuts after any site $i$ belong to distinct faces, since $i$
and $yi$ have different residues. They are also in different opposite
components since both generators of the opposite orbit partition
preserve residue. Thus the interval has type R when it passes and
type D otherwise. The prefix passes by the noncrossing tree criterion.
The join therefore passes precisely when $y$ passes. This proves the
two displayed bounds by the
[pure triple inequalities](recoverable-mergers-and-the-pure-triple-sphere-fraction.md#the-exact-fraction-in-two-independent-permutations),
since $y^{-1}t$ is conjugate to $ty^{-1}$ by the same change of names
that fixes $y$.

## Fixing the conjugacy classes of all three permutations

At each size $P$ is fixed. Every $Q$ is conjugate to pure block
translation inside the same wreath product. Indeed the three even
transports around each translation cycle multiply to one, so choosing
successive fibre coordinates removes them. The image of $w$ lies in
the base $A_p^9$. There are at most
$(2\,\operatorname{part}(p))^9=\exp(O(\sqrt p))$ possible conjugacy
classes for it, where $\operatorname{part}$ counts integer partitions.
An $S_p$ class splits into at most two classes under $A_p$. For the
partition bound take $q=\exp(-1/\sqrt p)$ and use
$
 \log\!\left(\operatorname{part}(p)q^p\right)
 \le\sum_{j\ge1}\frac{1}{j(e^{j/\sqrt p}-1)}
 \le\sqrt p\sum_{j\ge1} j^{-2}.
$
Consequently if $h_m^*$ is the largest passing count in one prescribed
conjugacy class of $w$ at size $m$ (maximized over classes), then
$
                   h_m^*\le h_m\le e^{O(\sqrt m)}h_m^* .
$
One may thus fix the conjugacy classes of $P,Q,w$ in addition to
the entire image without changing the limiting upper exponential
rate of the successful count. The maximizing class can depend on $m$.

The [verifier](verify_onto_nine_alternating_factors.py) checks the
local 3-cycle, the restrictions of the actual commutator to all
nine blocks, recovery and the return test.
