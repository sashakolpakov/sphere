# Free cubic steps and two disjoint transversal trees

Use the mother $\Gamma=\langle a,b\mid b^3=1\rangle$ and the subgroup
$\Delta=\langle a,bab^{-1}\rangle$. Use left permutations. At a fixed
numerical action $K,V$ of the two displayed generators of $\Delta$
we seek extensions
$$
                        X^3=1,\qquad X K X^{-1}=V.                 \tag{1}
$$
Here $b$ acts by $X$. First we give a two-way growth comparison in
which $b$ has **only triples**, and the entire positive presentation
is infinite cyclic. We then give a smaller necessary test with two
disjoint spanning trees. The second test also applies to the
[seven-letter comparison](arbitrary-permutations-in-the-seven-letter-cube.md)
with arbitrarily many fixed sites of $X$ when $X^3=1$.

## No fixed site and no pinned generator

On $3n$ names fix transitive $K,V$ with
$$
                   c(K)+c(V)+c(KV^{-1})=3n+2 .
$$
Use only $X$ of type $3^n$. Write $[i]$ for the $K$ cycle of $i$.
Take one letter per $K$ cycle and form
$$
        P=\langle x_D\mid x_{[i]}x_{[Xi]}x_{[X^2i]}=1
                             \text{ on each triple}\rangle .
$$
Require $P$ infinite cyclic and some site $j$ such that

* $x_{[j]}$ generates $P$, and every letter equals that generator
  or its inverse square,
* $j,Xj$ are on the same cycle of $KV^{-1}$.

Write $U_n$ for the maximum number of such $X$ at a fixed pair.
Then, for an absolute constant $C$ and $h=3n+1$,
$$
             U_n\le (3n)^2\,192h\, S_{8h},\qquad
             S_N\le C^N U_{12N}.                                \tag{2}
$$
In the first inequality it suffices that the normal closure of
$x_{[j]}$ is $P$, with the same cycle condition. The other restrictions
allow a stronger necessary test below.

**Insert a fixed site.** Extend the permutations by one fixed name
$o$ and put
$$
             v=(o\,j)K,\qquad w=(o\,Xj)V .
$$
Then $XvX^{-1}=w$. The product $vw^{-1}$ has one more cycle than
$KV^{-1}$ on the original set. Indeed the transposition on the right
first joins the new singleton to the cycle through $Xj$, then the
one on the left splits it since $j$ is there too. Conversely the
increase requires this same-cycle condition. The two rotations are
transitive together by first return and have the cycle equality.
As in the [one-pin comparison](a-universal-order-three-conjugator-with-one-fixed-site.md)
they therefore have a common full cycle above them in transposition
length. The pin kills $x_{[j]}$ and hence $P$. For each fixed
$(j,Xj)$ the new coefficients are fixed and one common relabelling
suffices. The one-pin inequality gives the first half of (2).

**Delete the pin in the universal construction.** Use the connected
pairs $A,B,C$ of the same comparison, with $X$ cycling the copies
$a_i,b_i,c_i$. On these copies $K$ acts by $A,B,C$ with just the
two cycles through $a_s,b_s$ concatenated, starting at those two
sites. This is precisely the old $v$ after deleting $o$. Set
$V=XKX^{-1}$. Before concatenation the pair on the three copies
has the three connected components $AC,BA,CB$. The first
concatenation in $K$ joins the first two, and its translate in
$V$ joins the third to them. At each join the count of cycles
of $KV^{-1}$ drops by one, so the cycle equality holds. The old
fixed site had been inserted just before $j=a_s$ and $Xj=b_s$,
so the necessary same-cycle condition above holds as well.

The positive words are exactly $a_i b_i c_i=1$ on the cycle
letters, with $a_s=b_s=g$. Use the substitutions
$$
            a'_i=g^{-1}a_i,\qquad b'_i=b_i g^{-1},\qquad
            c'_i=g c_i g .
$$
The new products are conjugate to the old ones and
$a'_s=b'_s=1$. These are the two tree letters in the one-pin
comparison, so all primed letters are trivial. Thus the letters
have values $g,g,g^{-2}$ on the respective copies, and these
assignments work for an arbitrary $g$. This proves the asserted
infinite cyclic group and the generator condition. The old output
is recovered from the unpinned output by recording $j$ and
reinserting $o$. All inverse multiplicities and coefficient
inventories of the one-pin proof remain at most exponential,
proving the second half of (2).

## Retaining exactly one fewer triple than there are cycles

We now allow arbitrary $K,V$ on $m$ sites and any number of fixed
sites of $X$ in (1). Put $d=c(K)=c(V)$. Assume the matrix of
occurrence counts on the $K$ cycles in the $X$ **triples** has
rank $d-1$ over $\mathbf F_3$. This holds for (2) by mapping $P$
to the additive group of the field. It also holds in the following
two situations.

* For the one-pin test, an additive solution of the triple rows
  can have its value at the pin subtracted from every coordinate.
  The result satisfies the pinned system, hence is zero.
* In the seven-letter test with $X^3=1$, set $K=AHA^{-1}$. Then
  $T=H$ and (1) holds. For any solution $y$ of the
  additive triple equations on $K$ cycles put $x_i=y_{[Xi]}$.
  Then $x_{X^{-1}i}+x_i+x_{Xi}=0$ even at fixed sites, so
  $r_i=-y_{[i]}$. In particular $r_{AH^{-1}i}=r_{Ai}$. Thus
  $x$ solves all the seven-letter equations and must be constant
  since the group is $C_3$. The same follows for $y$.

Suppose $d>1$. Select $d-1$ independent rows and record their
union $I$ as one subset of the sites. Denote first returns to
$I$ by $K_0,V_0$ and the restriction by $X_0$. Every $K$ cycle
meets $I$, since the only kernel vectors of the selected rows
are constants. The same holds for $V$ by (1). We have
$$
             X_0 K_0 X_0^{-1}=V_0,\qquad |I|=3(d-1).
$$
Moreover $K_0,V_0$ are **transitive together**. For a function
$f$ on $I$ invariant under both, $f$ and $f\circ X_0$ are both
constant on $K_0$ cycles and have the same triple sums. Take $f$
with values zero and one. The difference is constant modulo
three. The possible integer differences $0,1,-1$ are distinct
modulo three, so it is constant over the integers, hence zero.
Invariance under $X_0$ and $K_0$ now forces constancy. Indeed
each component indicator is a triple-kernel vector modulo three.
If the starting pair has the cycle equality, the restricted
pair does too. At each single deletion the two individual cycle
counts stay fixed, the product cycle count drops by at most one,
and the cycle inequality forces equality since the final retained
incidence graph is connected and contains every vertex.

The map $X\mapsto(I,X_0)$ is injective for fixed $K,V$.
One retained image recovers every arrow on its $K$ cycle via
(1), even on all discarded triples and fixed sites. If $d=1$
there are at most $m$ possibilities from one image directly.

For $r\ge1$ let $D_r$ be the maximum number of $X_0$ of type
$3^r$ at fixed transitive $K_0,V_0$ on $3r$ names, with
$c(K_0)=c(V_0)=r+1$, the cycle equality and the indicated
rank $r$ modulo three. Set $D_0=1$. Then
$$
                  S_N\le C_1^N\max_{r\le12N}D_r .               \tag{3}
$$
Indeed the subset inventory is at most $2^{3n}$ in (2).
For the seven-letter application use the same estimate at
$r=d-1$ with the cycle equality omitted from the definition of
$D_r$, unless it is separately known for $K,V$.

## Two trees with a free exclusion in every triple

Identify the $V_0$ cycles with the $K_0$ cycles by $X_0^{-1}$.
The fixed bipartite incidence graph now gives a graph on $d$
vertices after these identifications. Its edge at $i$ joins
$[i]$ to $[X_0^{-1}i]$. Each triple traces a triangle with
repetitions allowed. Call a set of edges a transversal if it
takes one edge per triple.

**Forbid any transversal. There is a disjoint transversal that
is a spanning tree.** In particular there are two edge-disjoint
transversal spanning trees, and any first such tree can be used.

To prove it, delete one root coordinate from the occurrence
matrix. The resulting square matrix is nonsingular modulo three.
In each row, with visits $a,b,c$ and the edge $bc$ forbidden,
write $e_v$ for the unit vector at $v$ with root coordinate
deleted. Then
$$
        e_a+e_b+e_c=(e_b-e_a)+(e_c-e_a)\quad\bmod 3 .
$$
Expand the determinant in the rows. Some choice from each sum
has nonzero determinant, so the chosen edges form a spanning
tree. The argument allows repeated vertices and arbitrary
forbidden loops. Applying it once, then forbidding the tree
obtained, proves the last assertion.

## Keeping the entire positive presentation on the smaller set

In fact the smaller size in (3) can be imposed **in both directions**.
Let $U_r^*$ be $U_r$ with the additional requirement $c(K)=r+1$.
Then
$$
  U_r^*\le (3r)^2\,192(3r+1) S_{8(3r+1)},\qquad
  S_N\le C_2^N\max_{1\le r\le12N} U_r^*.                        \tag{4}
$$
In particular one may mark two disjoint transversal spanning trees
and leave exactly one edge per triangle unmarked.
No assumption on the number of vertices
of the initial input is necessary.

Here we choose the deleted triples **before** choosing the join
at $s$ in the universal construction. On the original $n$ indices
of the three connected pairs put
$$
       e=c(A)+c(B)+c(C),\qquad
       q(i)=\text{orbit of }i\text{ under }
                         \langle A^{-1}B,A^{-1}C\rangle .
$$
Let $\nu$ count these orbits. Form a graph on them with one edge
per index $i$, between $q(i)$ and $q(A^{-1}i)$. The latter is also
$q(B^{-1}i)=q(C^{-1}i)$. This graph is connected by transitivity.
The same graph occurs in the [binary cut formula](cut-ranks-for-arbitrary-restrictions-of-a-sphere-action.md).
We need its consequence for words in an arbitrary group.

The three pair equalities give
$$
 c(A^{-1}B)+c(B^{-1}C)+c(C^{-1}A)=3n+6-2e\le n+2\nu .
$$
The inequality is the cycle inequality on each $q$ orbit.
On the other hand, the matrix of triangle sums on the $e$
letters has rank $e-2$ over $\mathbf F_3$. Indeed two constant
shifts of the three families with total shift zero can set
$a_s,b_s$ to zero, after which the original pinned triangle
group forces every value zero. For any function $f$ on the
$q$ orbits the row coefficients
$$
                    f(q(i))-f(q(A^{-1}i))
$$
give a dependence by telescoping around each of the three
types of cycles. Their space has dimension $\nu-1$ by connectivity.
Thus $\nu-1\le n-e+2$, giving equality on every orbit and
$\nu=n-e+3$.

**One missing word on an orbit.** For an orbit $O$ take one
positive copy of $a_i b_i c_i$ at every $i\in O$ and one inverse
copy at every $j\in AO=BO=CO$. Pair the occurrences of type
$a$ along $i\mapsto Ai$, and likewise for $b,c$. Paired letters
are inverse in the displayed words, by the cycle convention.
If all these words except one hold, then the last holds too.

Here are details of the cancellation. The incidence graph on the
$2|O|$ copies is connected by definition of $O$. Let $\rho$ rotate
the three occurrences on each word and $\tau$ pair them. Following
a paired step and a rotation twice on the positive copies gives
the three pair comparisons or their inverses, one on each type.
Thus $c(\rho\tau)=|O|+2$ by the orbit equality. Root a spanning
tree at the possible exception. Splice the words at the two ends
of a tree edge, deleting the inverse pair. In cyclic form this
replaces $uL,u^{-1}R$ by $LR$. Given the second word, the first
is equivalent to the splice, so proceed from the leaves. The
number of cycles of $\rho\tau$ is unchanged, by first return
off the deleted pair. No product cycle disappears since these
are distinct word cycles and the graph has other edges.

There remains one cyclic word with $|O|+1$ pairs and $|O|+2$
product cycles. For a single word with $k>0$ pairs and $k+1$
product cycles, some cycle has length one, as there are only
$2k$ occurrences. Its two paired occurrences are adjacent. Erase
them, losing one product cycle when $k>1$, and repeat. The
last word therefore cancels freely. This argument works with
repeated letters and requires no commutations.

**Erasing the rows.** Delete exactly the $X$ triples indexed by
a spanning tree of the graph on $q$ orbits. Root the tree and
work from its leaves. At every nonroot orbit all word copies
except the one for its parent edge now hold. A loop was never
deleted, and a tree edge occurs just once at each of its two
ends. The cancellation above restores the missing relation.
Hence all the deleted words follow, even before imposing the
extra identification $a_s=b_s$.

There remain $r=n-\nu+1=e-2\ge1$ triples. Take $s$ among them
and concatenate as above. Now $d=e-1=r+1$, the unchanged positive
group is infinite cyclic, and the retained rows have rank $r$
modulo three. The first-return argument applies. The same-cycle
condition at $a_s$ also persists. Indeed first insert $o$ as
above and restrict both coefficients to the retained sites
together with $o$. This pair is still connected with the cycle
equality, since all old cycles meet the retained set and the
pair without $o$ is connected. Reinsertion at $a_s,b_s$ gives
this very pair, so the converse cycle calculation applies.
At fixed original $K,V$ and retained subset, the extension
recovers all the old arrows. The original choices of coefficients
up to naming and the subset cost at most exponentially many
possibilities, proving (4).

[Checks of the substitutions, erased words, recovery and tree choices](verify_free_cubic_trees.py).
