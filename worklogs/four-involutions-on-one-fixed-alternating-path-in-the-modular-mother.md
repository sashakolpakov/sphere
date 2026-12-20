# Four involutions on one fixed alternating path in the modular mother

Use the [two active roles](two-active-roles-and-two-positive-word-lists-in-the-modular-mother.md)
in the index-twelve free subgroup of $M=C_2*C_3$. The input
to the normal-generation test has one prescribed path, one
noncrossing partial matching and one matching between components
of twelve sites.

Fix $n=24g$ and use rightmost composition. On $0,\ldots,n-1$ put
$$
     p=(0\,1)(2\,3)\cdots,\qquad q=(1\,2)(3\,4)\cdots(n-3\,\,n-2).
$$
Thus $q$ fixes both endpoints. The order $Y=qp$ is full.
Put $Q=pqp$. Choose an involution $R$ with two fixed sites,
noncrossing in $Y$, such that the following holds.

* The two-coloured graph of $q,R$ has two alternating paths
  on twelve sites, one with both ends fixed by $q$ and the
  other with both ends fixed by $R$.
* Its other $2g-2$ components are alternating circuits on twelve
  sites.

Choose a fixed-point-free involution $T$ satisfying $TqT=R$.
The number of numerical choices at **every** such $R$ is
$$
                     2\cdot12^{g-1}(2g-3)!! .                       \tag{1}
$$
Indeed $T$ interchanges the two colours. It must exchange the
paths, giving two choices. On a circuit indexed by
$\mathbb Z/12$, an automorphism exchanging colours is either
a rotation by an odd step or a reflection $i\mapsto k-i$ with
$k$ even. The former cannot square to one and the latter has
fixed sites. Thus circuits are paired, with twelve choices of
colour-reversing isomorphism per pair. The reverse is forced.

Give each pair of components one letter and put opposite
signs on its two components. At site $i$ write $z_i$ for the
resulting signed letter. Take the group
$$
           G_T=\left\langle z\ \left|\
            \prod_{i\in C}z_i=1\quad(C\text{ a cycle of }pT)
                    \right.\right\rangle .                          \tag{2}
$$
There are $g$ generators. Let $B_g$ be the maximum number of
$T$ at any one such $R$ with $G_T=1$. We have
$$
  S_N^{(1)}\le 4^{24g} B_g\quad(g=N+1),\qquad
  B_g\le 72\cdot 2880\cdot 24g\, S_{207360g}.                        \tag{3}
$$
Thus the unrestricted question is exactly whether $\log B_g/g$
is unbounded, using the
[one-vertex comparison](../sphere-reduction.md). It suffices for
the successful fraction of (1) to exceed
$\exp(-g\log g+g f(g))$ on a subsequence with $f(g)\to\infty$.
Formula (1) alone estimates only the denominator.

## Why the group test is exact

The product $W=YQ^{-1}$ is $p$, and $c(Q)+c(W)=n+1$, so
$Q$ too is noncrossing. Set $P=pT$. Then $PR=QP$, $WP=T$.
In the two positive lists the $T$ relations impose
$z_{Ti}=z_i^{-1}$ on the letters constant along $R$ cycles.
This forces constancy along $q$ as well. Conversely the
signed letters above give all these equalities. Hence the
remaining $P$ words give exactly (2). Different $T$ give
different $P$ at the same $Y,Q,R$. This proves the second
bound in (3).

## Putting every native list on this path

Take a [native signed list](../sphere-whitehead-presentations.md)
on $g$ letters. Use its $2g$ poles with their cyclic orders.
Double it by the
[parallel-copy rule](two-perfect-involutions-and-three-active-roles-in-the-free-fibre.md#signed-slots-and-even-multiplicities).
On the resulting $m=12g$ slots let $\lambda$ rotate the six
slots at each pole, $\mu$ match the two slots of each
occurrence at opposite poles and $a$ pair each exit to the
next entry. In particular
$$
  \mu\lambda\mu=\lambda^{-1},\quad
  \langle a,\lambda\rangle\text{ transitive},\quad
  c(\lambda a)=m/2+2-2g.
$$
The words along $a\mu$ consist of the original words in both
directions with two copies each.

Choose a perfect matching $b$ within the individual pole cycles,
noncrossing in each rotation, such that $a,b$ form one alternating
circuit. This is the local matching construction in the linked
note before breaking the circuit. Whenever two consecutive
slots of a pole are in different circuits, pair them together
and pair their former partners. This preserves noncrossing and
merges the circuits. Connectedness guarantees such a move until
only one circuit is left. We have $c(\lambda^{-1} b)=m/2+2g$.

Now take two copies of the slots and set
$$
    p=a\oplus b,\quad \bar q(i,e)=(i,1-e),\quad
    T=\mu\oplus(\mu\lambda),\quad \bar R=T\bar q T.
$$
Both parts of $T$ are perfect matchings. We have
$$
       \bar R\bar q=\lambda\oplus\lambda^{-1},\qquad
       c(\bar R\bar q p)=m+2 .
$$
Thus each pole gives one alternating twelve-cycle of
$\bar q,\bar R$. The $\bar q,p$ circuit is connected since
contraction of the $\bar q$ edges gives the $a,b$ circuit.

Erase any one transposition $e$ from $\bar q$, making its two
sites fixed by $q$. Set $R=TqT$, erasing $TeT$ from $\bar R$ at
the opposite pole. We now have the required two paths and can
rename the $p,q$ path in the prescribed order. Also
$$
                 c(R q p)=m,\qquad c(R)=m+1 .
$$
Indeed $R q p=(TeT)(\bar R e\bar R)(\bar R\bar q p)$.
Each of the two left transpositions has a site in each copy.
The second-copy sites are on distinct poles, hence in distinct
cycles of $\lambda^{-1}b$. The first merge therefore leaves
the other second-copy cycle untouched, and the next
transposition also merges. This proves the noncrossing
equality for $R$ in $Y$.

The two components affected by the deletion keep the same
site sets. Thus (2) uses precisely the intended poles and
inverse rule. On the first copy it recovers the doubled
signed words. On the second copy every step changes poles
to the opposite one by $T$ and then stays there by $b$.
Each word alternates a letter and its inverse. This proves
that the presented group is preserved.

Restore both missing pairs by connecting the two fixed sites
of each colour. In $\langle\bar R\bar q,p\rangle$ the first
copy is now the unique orbit of size $m$, and the other orbits
have size six. Recover $a,\lambda,\mu$ on that orbit by
restriction of $p,\bar R\bar q,T$. Reading the signed words
and undoing the repetition recovers the original list, hence
the unmarked input. This gives the first inequality of (3)
since the number of choices of $R$ is at most $4^n$.

## A forced choice of copy

For any $R$ constructed above, exactly
$$
                     6^{g-1}(2g-3)!!
$$
of the matchings in (1) preserve the two copies. Every pass is
among them. To see this, $T$ also interchanges the restored
matchings $\bar q,\bar R$. Therefore it sends each six-cycle of
their product to a six-cycle at the partner pole, reversing the
order. On paired circuits six choices preserve the copies and
six exchange them. For paired paths one choice of the two
preserves them, since each path has one endpoint of each type.

Suppose the copies are exchanged at a pair of poles. At every
first-copy site of either pole, $pT$ goes to a second-copy site
of the opposite pole. These steps biject the two sets because
$b$ acts within each pole. The letter in question therefore
occurs in (2) exclusively in adjacent inverse pairs, cyclically.
It gives a free factor $\mathbb Z$. Each exchanged pair gives
another independent free factor.

For a copy-preserving choice the restriction $J$ of $T$ to the
first copy determines its second restriction $J\lambda$ by the
restored matching equations. It pairs the six-cycles of $\lambda$
in opposite cyclic orders. The two-list group is now exactly
the one read along $aJ$ on the first copy, since all second-copy
words cancel. The shifts of $J$ need not respect the original
pairs of duplicated incidences.


## A second forced bit for the doubled list

In fact every pass **also** preserves the original duplicate
pairs on the first copy. Label the first and second sites
of each doubled incidence by bits 0 and 1 in cyclic order.
The bits alternate around each six-cycle. Every $a$ edge
reverses the bit by the parallel-copy rule for turns. For
each matched pair of poles, $J$ either reverses the bit
everywhere or preserves it everywhere because it reverses
cyclic order. Send that generator to $0$ or $1$ in $C_2$,
respectively. This records bit change under $aJ$ at each
step. Every word in (2) therefore has zero image. A pass
forces $J$ to reverse the bit at every pair of poles.
In the order $0,1,0,1,0,1$ a reversing bijection with that
property maps every consecutive $0,1$ pair to another such
pair in reversed order.

The two path components prescribe one rotation at their
pair, the original one. On each other pair precisely three
of the six rotations have the required parity. Consequently
for these $R$ all passes lie among
$$
                         3^{g-1}(2g-3)!!                            \tag{4}
$$
choices. Their first-copy words are just two copies of the
words on the collapsed cubic slots. Indeed $aJ$ preserves the
bit and induces the same permutation on either bit. Hence
the surviving family is precisely the cubic registration
problem with the one path pair and its phase fixed.

[Checks of the four involutions, inverse and the two forced bits](verify_four_involutions_modular_path.py)
