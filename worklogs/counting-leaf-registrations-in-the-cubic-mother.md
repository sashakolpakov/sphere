# A geodesic inverse for deleting fixed cosets

Take any two permutations $U,V$ rotating the two colours of a bipartite
tree on $p$ edge names. For $T$ on these names use the
[positive systems of the mother group](a-universal-tree-presentation-for-the-sphere-count.md)
$$
                  \mathcal W(T),\quad \mathcal W(UT),\quad
                  \mathcal W(VT),\quad \mathcal W(UVT).
$$
Each cycle reads its letters in order. Put $r,s$ equal to the numbers of
**nontrivial** cycles of $U,V$. No condition on the second tree is needed.
The number of passing **named** $T$ is at most
$$
                         C^p \min(r!,s!)^2
$$
for an absolute $C$. The same upper bound holds for finite abelianization
of the filled stabilizer. In particular the entire sector
$\min(r,s)=O(p/\log p)$ has an exponential bound including the choices
of first tree up to relabelling. The unrestricted reduction permits both
$r,s$ linear in $p$.

In the [nine-block action of the cubic mother](perfect-matchings-and-the-cubic-commutator-mother.md)
these parameters count the old vertices on the two sides, before the
extra leaves. For a star there is an exact sum over noncrossing pairs.

## The two first returns

Take any subset $H$ containing the support of $U$. Put
$$
                       F=T_H,\qquad G=(VT)_H .
$$
Here a subscript means follow the indicated permutation up to the next
visit to the subset. We also write $F,G$ for their extensions by the
identity off $H$. The pairs $(U|_H,F)$ and $(U|_H,G)$ are planar,
using the convention that the face permutation is the product.

To verify the assertion by rank, put the positive permutations in the
cyclic order $P_i=T,UT,UVT,VT$. Let $W_i$ be the space of rational vectors
constant on the cycles of $P_i$. These are the row spans of the four
positive families. Set $o_i=\dim(W_i\cap W_{i+1})$, the number of joint
orbits. The difference map from $\bigoplus_i (W_i\cap W_{i+1})$ to
$\bigoplus_i W_i$ sends $(w_i)$ to $(w_i-w_{i-1})$. Its kernel has
dimension one because the four permutations generate a transitive group.
Its image lies in the kernel of summation. Hence
$$
 p\le\sum_i(c(P_i)-o_i)+1
$$
when the four families have full rank. For each adjacent pair the
rotation inequality gives
$c(P_i)+c(P_{i+1})+c(P_iP_{i+1}^{-1})\le p+2o_i$.
The four differences have cycle counts $c(U),c(V),c(U),c(V)$ in
order, summing to $2p+2$. Consequently all inequalities are equalities.
For the first and third pairs this gives exactly planarity of
$(U,T)$ and $(U,VT)$. Deleting $U$-fixed sites just shortens a cycle
or removes a singleton component, preserving the equalities on $H$.

## What the first returns forget

Set
$$
 R=F^{-1}T,\quad S=G^{-1}VT,\qquad D=G^{-1}VF=SR^{-1}.
$$
The cycles of $R$ are precisely the segments starting at a site in $H$
and ending just before the next visit to $H$, closed back to their own
start, together with the $T$ cycles missing $H$. Similarly $S$ uses
$VT$. Because $U$ fixes the complement, the $UT$ cycles concatenate
the very same $R$ segments, and the $UVT$ cycles concatenate the $S$
segments. Thus imposing the positive words on $R,S$ gives a quotient
of the original group.

Form the bipartite incidence graph of $R,S$ with one edge per letter.
In abelianization the new relation matrix is its incidence matrix
after reversing signs on one side. Hence finite abelianization forces
a forest. Conversely the segment words alone kill every letter on a
forest by eliminating leaf letters. The necessity uses no tree or
planarity assumption on $U,V$.

For transposition length $|P|=p-c(P)$, this forest condition is
equivalent to the sharp equality
$$
                     |S|+|R|=|D|.
$$
Indeed each $D$-cycle lies in one component. On a tree component the
transpositions expanding the two rotations form a tree of transpositions
on its edge names, so $D$ has exactly one cycle there. Conversely
$c(R)+c(S)=p+c(D)$ forces a forest by the component inequality.
Thus $S$ is a noncrossing permutation separately on each cycle of the
**known** $D$, and $R=D^{-1}S$. Recover $T=FR$. The number of possible
extensions for given $U,V,H,F,G$ is at most
$$
                \prod_{C\text{ cycle of }D} {\rm Cat}_{|C|}
                \ \le\ 4^{|D|}\ \le\ 4^{2(p-|H|)} .
$$
The last step uses that every cycle of $R$ or $S$ contains at most
one site of $H$. Thus the cost of this inverse depends only on the
number of deleted sites. Here $\operatorname{Cat}_j\le4^{j-1}$ for $j\ge1$ follows from the successive Catalan ratios.

Take $H$ to be the support of $U$. An unlabelled planar pair on $H$ has exponential inventory. One can
order its components, root a spanning tree in each, record the plane
tree with the complementary ends in its corners and give their
noncrossing pairing. To read its first rotation as the prescribed
$U|_H$ takes at most $r!\prod_{C}|C|$ choices over the $r$ stars $C$,
by assigning the stars and choosing their phases. The product is
exponential. This proves the stated bound for the pair $(F,G)$ with
$r!$ in place of the minimum.

Reversing the positive words, inverting their letters and renaming the
sites gives the equivalent triple $(V^{-1},U^{-1},T^{-1})$ from
$(U,V,T)$. This exchanges $r,s$ and proves the minimum bound.

### When the inverse is sufficient

Suppose $r=1$ and use just that nontrivial cycle for $H$. Choose
$F,G$ independently noncrossing in $(U|_H)^{-1}$. For each geodesic
factorization $D=SR^{-1}$ keep it precisely when every $R$ and $S$
cycle contains at most one site of $H$. Then $T=FR$ has the prescribed
first returns and passes. Indeed $VT=GS$. On the excursions meeting
$H$, the original $T,UT$ relations read the $F,UF$ cycles on the
ordered segment products. The incidence tree on these products kills
each by leaf elimination. The cycles missing $H$ are imposed directly.
The same applies to $G,UG$. Thus the original group already imposes
every segment word, and the forest kills all the individual letters.
This proves an exact test for all trees with $r=1$.

### A general component condition

For arbitrary $r$ setting the letters outside $H$ to one leaves the four positive systems for $F,UF,G,UG$ on $H$.
Set $D_0=GF^{-1}$ and denote the $\langle U|_H,D_0\rangle$-orbit of $h$
by $b(h)$. For independent free letters $w_B$ assign
$y_h=w_{b(h)}^{-1}w_{b(Fh)}$. Every step of all four permutations
lands in $b(Fh)$, so every relation telescopes. Even finite abelianization
forces $b(Fh)=b(h)$ everywhere. Thus the reduced presentation splits as
a free product over these individual orbits.

## A star gives an exact sum

Now impose both perfect tree conditions of the cubic mother. Use the
tree made from a star with $m$ edges by appending one leaf at each
vertex, taking $U$ at the centre. Here $p=2m+1$, $H$ has $m+1$ sites
and the $m$ sites outside it are $a_v$, one for each old site $v$.
The involution $V$ pairs $v$ with $a_v$ and fixes one site $z\in H$.
Since the second tree has a perfect matching, exactly one $q_v$ from
$T(\{a_1,\ldots,a_m\})$ lies in each pair. Put $T(a_v)=q_{\beta v}$.
Write $I=\{v:q_v=v\}$ and let $J$ be the remaining old sites.

Let $\mathcal N$ be the permutations of $H$ noncrossing in the order
$(U|_H)^{-1}$. The exact number of passing registrations on this tree is
$$
     \sum_{\substack{F,G\in\mathcal N\\ GF^{-1}z=z}}
                 2^{c(GF^{-1})-1}.
$$

If a $\beta$-cycle meets both $I$ and $J$, set all letters to zero
except those at its $a_v$. Give its labels potentials $b_v$ equal to
zero on $I$ and one on $J$. Assign $y_{a_v}=b_{\beta v}-b_v$. The
$T,UT$ excursions through the cycle begin at a label in $I$ and stop
just before the next such label. For $VT,UVT$ the endpoints are in
$J$. Thus every positive word telescopes and there is a quotient onto
$\mathbb Z$. In a passing action $\beta$ therefore preserves both sets.
Write $\theta$
for the bijection $H\to H$ obtained by projecting each $Th$ to its
$V$-star, represented by its unique point in $H$. Then
$F=\beta_I\theta$ and $G=\beta_J\theta$, extending each restriction by
the identity. Thus $GF^{-1}=\beta_J\beta_I^{-1}$. Assign its cycles
other than $\{z\}$ independently to $I$ or $J$. This recovers $\beta$
by inverting on $I$, then $\theta$, and finally $T$, since $q_v=v$
on $I$ and $q_v=a_v$ on $J$. Every such choice gives the required second
tree. Necessity of the two noncrossing conditions follows from planarity
with the full cycle.

Conversely take the product of the letters on each excursion from $h$
up to but excluding the next visit to $H$ in $T$. The two positive
families of $T,UT$ read precisely the systems of $F,UF$ on these
products, together with any separate cycles off $H$. The incidence
tree of $F,UF$ kills all the excursion products. The same holds in
$VT,UVT$ by $G,UG$. At each $h$ one of the two excursions has only
the letter $y_h$, and the other contains in addition one $y_{a_v}$ when
$\theta h=v\ne z$. Every letter therefore dies. This proves the sum
in the full group.

For example taking both permutations to fix $z$ gives the lower bound
$\operatorname{Cat}_m^2 2^{m/16}$. Indeed for each other label the
probability of a common singleton under two independent uniform
noncrossing choices is at least $1/16$, and one can use convexity
of $2^x$. The sum is at most $2^m\operatorname{Cat}_{m+1}^2$.
The [verifier](verify_cubic_leaf_registrations.py) checks the inverse
and compares the sum with the original positive words on small stars.
