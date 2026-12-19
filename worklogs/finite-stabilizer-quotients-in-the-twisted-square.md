# Finite stabilizer quotients in the twisted square

Use rightmost-first permutations, and multiply group words in traversal
order. Write $c$ for cycle count. Put
$e(h)=\max(1,\Omega(h))$ with prime factors counted with multiplicity.
For permutations $Y,Z$ consider
$$
 K^2=YKZ,\qquad G_K=\langle z_i\mid z_i z_{Ki}=z_{Zi}\rangle .        \tag{1}
$$
For [positive trivalent rows](disjoint-supports-and-a-positive-three-letter-return.md)
a direct construction is smaller. The following calculation applies
to arbitrary twisted squares.

Here $d\ge3$ can be arbitrary. Fix a transitive pair $Y,Z$ with
$c(Y)+c(Z)+c(Y^{-1}Z)=d+2$, and a solution $K$ of (1). Let $G_K$ have
finite order $h$. We prove that the number of such named $K$ for
this pair and order is at most
$$
                          48d^{e(h)} S_{6dh}.                    \tag{2}
$$

Choose a full cycle $L$ above both $Y,Z$ in transposition length by
[successive merges](three-positive-cycle-systems-from-complementary-packet-transports.md#exact-factorization-over-the-common-orbits).
Thus $c(LY^{-1})+c(Y)=c(LZ^{-1})+c(Z)=d+1$. Use three banks
$\mathsf b_i,\mathsf c_i,\mathsf e_i$ and put
$$
 \begin{aligned}
 T_0&=L_{\mathsf b}\prod_i(\mathsf c_i\,\mathsf e_i),&
 U_0&=L_{\mathsf e}\prod_i(\mathsf b_i\,\mathsf c_i),\\
 B_*&=KZ^{-1}=K^{-1}YK,& C_*&=Y^{-1}K=KZK^{-1}.
 \end{aligned}
$$
The latter identities follow from $K^2=YKZ$, and $C_*B_*=K$.
Use the [three-block table](a-twisted-square-in-the-three-block-mother-action.md#cyclic-generator-of-order-three)
with matchings $(1,T_0^{-1},U_0^{-1},p_0)$ where
$$
 p_0(\mathsf b_i)=\mathsf c_{B_*i},\qquad
 p_0(\mathsf c_i)=\mathsf e_{C_*i},\qquad
 p_0(\mathsf e_i)=\mathsf b_{K^{-1}i}.
$$
Its first three matchings are a connected plane system, as the
two long cycles and the exchanges connect the three banks, and
$c(T_0)+c(U_0)+c(U_0 T_0^{-1})=(d+1)+(d+1)+d=3d+2$.
Collapsing their filled relations leaves the three positive cycle
word systems of $p_0,T_0p_0,U_0p_0$ on letters
$\mathsf b_i,\mathsf c_i,\mathsf e_i$.

For clarity, their group is (1) under
$$
 \mathsf b_i=z_{Z^{-1}i},\qquad
 \mathsf c_i=z_i,\qquad
 \mathsf e_i=z_{K^{-1}i}^{-1}.                                  \tag{3}
$$
Indeed the $p_0$ words say $\mathsf b_i\mathsf c_{B_*i}
\mathsf e_{Ki}=1$. The $T_0p_0$ words are the $C_*$ cycles
on $\mathsf c$ and the $LZ^{-1}$ cycles on
$u_i=\mathsf b_i\mathsf e_{B_*i}$.
The $U_0p_0$ words are the $B_*$ cycles on $\mathsf b$ and the
$LY^{-1}$ cycles on $v_i=\mathsf e_i\mathsf c_{K^{-1}i}$.
After eliminating $\mathsf e$ with the first words,
$$
 u_i=\mathsf b_i\mathsf c_{B_* Z^{-1}i}^{-1}
               \mathsf b_{Z^{-1}i}^{-1},\qquad
 v_i=\mathsf c_{B_*K^{-1}i}^{-1}
               \mathsf b_{K^{-1}i}^{-1}\mathsf c_{K^{-1}i}.
$$
Products of $u$ around $Z^{-1}$ telescope to conjugates of inverse
$C_*$ cycle words, since $B_*Z^{-1}B_*^{-1}=C_*^{-1}$. Products of
$v$ around $Y^{-1}$ telescope to conjugates of inverse $B_*$ cycle
words, since $B_*K^{-1}Y^{-1}=K^{-1}$. The incidences of cycles of
$Z^{-1},LZ^{-1}$ form a tree, with $d$ edges on $d+1$ vertices
and connectivity from $L$. The same holds for $Y^{-1},LY^{-1}$.
Peeling leaves makes every $u_i,v_i$ trivial. This gives (3) and
the first words become (1). Conversely (1) implies all the original
words under (3), by the same telescoping.

Use the elements $h_i$ of $G_K$ represented by $z_i$. On $d h$ names
define
$$
 \widehat K(i,g)=(Ki,g h_i),\qquad
 \widehat J(i,g)=(Ji,g)\quad(J=Y,Z,L).
$$
Then $\widehat K^2=\widehat Y\widehat K\widehat Z$ since
$h_i h_{Ki}=h_{Zi}$. Use precisely the same formula for the three
banks with hats on the permutations. The first three matchings
are $h$ copies of the plane system. The fourth matching over any
one old arrow multiplies the sheet on the right by its label (3),
including the inverse label on the $\mathsf e$ bank. Thus every
old cycle word lifts to a closed word from each sheet, with the
same length. The resulting table is connected because the labels
on the $\mathsf c$ bank generate $G_K$.

Contract the filled first three matchings in each sheet separately.
This leaves vertices $g\in G_K$ and one arrow from $g$ to $g u$
for each old fourth-matching letter with value $u$ in (3).
The relators are exactly the old cycle words started at each $g$.
This is the Cayley presentation of the kernel of the map from
the old group onto $G_K$. Explicitly, a closed walk spells an old
word evaluating to one, so is a product of conjugates of the old
relators and their inverses. Every such conjugate lifts as a path,
a closed relator and the reverse path. Hence every closed walk
dies. Equivalently one may first pin a spanning tree on the
$h$ vertices. This is the same tree-pinning operation as in the
[several-coefficient-orbit calculation](counting-cubic-extensions-with-several-coefficient-orbits.md#the-group-test).

The [native group test](mother-group-permutation-coordinates.md#the-exact-sphere-subset)
therefore gives a sphere. There are $3dh$ sites on each shore, or
$6dh$ tetrahedra. The argument never requires the hatted coefficients
to be transitive.

## Counting the possible quotients after forgetting labels

Fix one colour and shore reading of a lifted output. There are at
most 48 such readings since one tetrahedron determines the colours
by propagation and there are two shore choices. Normalize the first
matching to the identity. Let $D$ be the simultaneous automorphism
group of the remaining three permutations on the $3dh$ sites. It
acts freely on the sites by connectivity. It preserves the $\mathsf e$
bank since that is the union of the cycles of length $d\ge3$ of
$\widehat U_0$. Consequently $|D|\le dh$.

There are $h$ connected components of the first three matchings.
The subgroup of left sheet translations in $D$ acts regularly on
these components. Every possible origin of this reading supplies
such a subgroup $J\le D$ of order $h$, and quotienting by it
recovers the old table. Put $u=|D|/h$. For $h>1$ the number of
candidate regular subgroups is at most $u^{\Omega(h)}$. Fix a
component and order the others. Starting with the trivial subgroup,
take the first component outside its current orbit and choose the
unique element of $J$ carrying the fixed component there. There
are $u$ possibilities among all elements of $D$, by transitivity.
Adjoin that element and repeat. The subgroup grows strictly by
indices whose product divides $h$. It is $J$ once its orbit is
full. Thus this choice tree has depth at most $\Omega(h)$, and
each leaf determines its subgroup.

On the old table, identifying the first three matchings with the
fixed named ones has at most $d$ choices. The long $U_0$ cycle
specifies the $\mathsf e$ bank and choosing a first site there
fixes all names in all three banks. Each naming recovers $K$ from
$p_0$. The normalizer $N_D(J)/J$ acts faithfully on this quotient.
Indeed an element inducing the identity sends one chosen site to
its $J$-orbit and therefore agrees there with some element of $J$.
Freeness on sites forces equality. Hence there are at most
$d h/|N_D(J)|$ different named $K$ for this quotient. Conjugate
subgroups give isomorphic quotients, so summing this bound over
conjugacy classes yields at most
$$
  \sum_{[J]}\frac{d h}{|N_D(J)|}
   =\frac{d}{u}\,\#\{J\}
   \le d\,u^{\Omega(h)-1}\le d^{\Omega(h)}
$$
for $h>1$. For $h=1$ the original $d$ choices suffice. This proves
(2).

[Checks of the lifted square, the positive words and the deck groups](verify_positive_three_letter_return.py)
