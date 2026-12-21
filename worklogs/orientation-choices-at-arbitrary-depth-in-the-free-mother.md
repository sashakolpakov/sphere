# Independent orientation choices at arbitrary depth in the free mother

Use right actions. Take the [tree with $d$ arms of height $h$](palindromic-returns-at-arbitrary-depth-in-the-free-mother.md),
where $d,h\ge1$. Permit an arbitrary permutation of the arms at
each level, with **independent reversals of the two roles** at each
internal vertex. In fact the root bound also holds for permutations
mixing internal vertices from different levels of the same parity.

Let $S$ be the full cycle at the root and $\rho$ the chosen root
permutation. Write $c(g)$ for cycle count and $|g|$ for transposition
length, including fixed sites in the degree. If $t$ is the dimension of
the additive characters of the return quotient over any field, then
$$
       e=\rho S^{-1}\rho^{-1}S,\qquad |e|\le 2t.                 \tag{1}
$$
In particular finite abelianization forces $\rho$ to be a power of $S$.

When $e=1$ numerically there is a product of conjugated permutations
equal to the identity. Its length on $m$ sites is $2q$, with
$o$ joint orbits of the factors, and
$$
                      m-o\le q\le m-o+t.                       \tag{2}
$$
There is a construction on $m=hd$ sites allowing the parity-preserving
mixing, and one on just $m=d$ sites when each level is preserved.
At the minimum $q=m-o$ each gives a square presentation of the **full**
return quotient. The square exponent matrix measures the size of the
abelianization when finite. It always has even determinant, since the quotient
still maps onto $C_2$. For the lower comparison one can use a
bounded finite quotient and the bounded-index lift in the linked
construction.

## Return convention

For a permutation with labels in a group, the product $PQ$ at $i$
reads the label of $P$ at $i$ followed by that of $Q$ at $iP$.
A permutation is pure if its ordered label products around all cycles
are one. Conjugation preserves purity. We use $\{x,y\}=xyx^{-1}y^{-1}$.

Recall the exact return reduction. In the free mother on $a,b,c$
put $u=ac$ and $P=bu$. The five families are the cycles of $a,b,c$
and of $P a^{-1}P^{-1}a$, $P u^{-1}P^{-1}u$. This is the
six-sheet step of the linked palindromic construction. For the count
it has index $12hd$ on this tree. Take one site on each end of each
edge, so there are $2hd$ sites. The permutation $c$ exchanges the ends.
The permutation $a$ acts at the root by $S$, swaps inward and outward
ends at internal vertices, and fixes each leaf end. The cycles of
$a,c$ have tree incidence, and $u$ is full, as is seen by following
each arm out and back. Imposing purity of $a,c$ gauges all their labels
to one. Indeed the tree permits integration of the cycles from a
chosen base site, each new cycle having a single previously assigned
site. This is the usual spanning tree presentation of the point
stabilizer after imposing the first returns with all access paths.
The remaining independent labels are those of $P$, equivalently
of $b$. Impose purity of
$$
              P c a^{-1},\qquad P a^{-1}P^{-1}a,
                     \qquad P u^{-1}P^{-1}u.                    \tag{3}
$$
The resulting presentation defines the return quotient considered here.

Let $P$ permute the root sites by $\rho$, carry leaves to leaves and
carry each internal pair to an internal pair of the same level parity,
in either order. Only the section on the smaller product requires
preservation of individual levels.

## The two parity classes

Write $N=hd$. At each edge identify its even-level end and odd-level
end by $c$, giving two copies of $N$ sites. On these copies write
$a=(A,B)$ and $P=(X,Y)$, with separate labels on all $2N$ arrows
of $P$. Thus $B^2=1$. Define
$$
\begin{aligned}
 e_X&=X A^{-1}X^{-1} A, & e_Y&=Y B^{-1}Y^{-1} B,\\
 F&=X B^{-1} Y A^{-1}, & D&=X Y^{-1},\\
 D_1&=D e_Y=X B^{-1}Y^{-1}B, &
 D_2&=D^{-1} e_X=Y A^{-1}X^{-1}A.
\end{aligned}
$$
The lists (3) are exactly purity of $F,e_X,e_Y,D_1,D_2$.
The first uses two steps to return to the even class.
For the last use $(P c P^{-1})(P a^{-1}P^{-1}a)c$.
Numerically $e_Y=1$, and $e_X$ acts by $e$ at the root and fixes the
rest. On the two sites of an internal vertex the corresponding $e$
labels are inverse to each other, since each reads one $P$ label and
the inverse of its partner. At a leaf the label is automatically one.

Set $Z=B X^{-1}$. Substitution of $A=F^{-1}X B^{-1}Y$ gives the
labelled identity
$$
              Z^{-1}D_2 Z= F(X^{-1} F^{-1}X)D_1^{-1}.           \tag{4}
$$
We first work over a field. After purity of $F,D_1$ at least
$|F|+|D_1|$ dimensions remain. The extra rank from $D_2$ is at most
$$
                  |F|+\tfrac12(c(D_2)-c(D_1)).
$$
Indeed a pure factor has a shortest factorization into pure
transpositions, with labels linear in the old labels. Integrate its
potentials on each cycle, use bare transpositions in those coordinates,
then undo the change. Start with $D_1^{-1}$ and use $2|F|$
transpositions in (4). A merge replaces two sums by their sum, and a
split adds at most one independent equation. The displayed number is
the number of splits.

There are $N-|e|$ remaining candidate equations, one per internal
vertex and one per root cycle of $e$. They have at least $f$
dependencies, where $f$ is the number of joint orbits of $D_1,D_2$.
In fact each such orbit is invariant under $D$ and $e_X$
numerically. Summing the $D_1,D_2$ equations over it leaves exactly
the sum of the $e_X,e_Y$ labels there. Regard these dependencies as
vectors on the candidate equations, assigning one of the two signs
at each internal vertex. A linear combination with coefficient function
constant on joint orbits can vanish only if the function is equal at
both sites of every internal vertex and vanishes at every root site.
Along each arm the internal pairs connect consecutive edge names
starting at its root edge. Thus the function vanishes identically,
over every field.

Subtracting the ranks gives
$$
 t\ge |e|-\tfrac12(c(D_1)+c(D_2))+f\ge |e|/2.
$$
Here $D_1D_2=e_X$ numerically and the usual cycle inequality is
$c(D_1)+c(D_2)+c(e_X)\le N+2f$. This proves (1).

## A minimum product on $N$ sites

Assume $e=1$ numerically. The four factors
$$
           F (X^{-1}F^{-1}X) D_1^{-1} (Z^{-1} D_1 Z)             \tag{5}
$$
give $Z^{-1}D_2 D_1 Z$ and hence the identity numerically.
Here $q=|F|+|D_1|$, and $o$ counts orbits of these four factors.

Over any group, after requiring purity of $F,D_1$, the **pointwise**
labelled identity (5) is equivalent to the remaining tests.
Indeed $D_2 D_1=1$ gives $e_X=D e_Y^{-1}D^{-1}$. Thus triviality of
an $e_X$ label at $i$ is equivalent to triviality of the $e_Y$ label
at $iD$. On the $e_Y$ names this propagates across internal $B$ pairs
and across the images by $D$ of internal $A$ pairs. These are precisely
the original paths of edge names along the arms, relabelled by $Y^{-1}$.
In fact $X$ permutes the set of internal $A$ pairs, $Y$ permutes
the internal $B$ pairs and each preserves its leaf sites if present.
The leaf at the end of each path supplies a trivial label. Hence both
$e$ lists are pointwise trivial and $D_2=D_1^{-1}$ is pure.
The converse follows immediately.

For any identity product of permutations, expanding its factors in
shortest transposition words requires at least $m-o$ merges on $m$
sites. Each join of previously disjoint pieces merges two current
cycles, and the number of splits equals the number of merges.
This gives $q\ge N-o$. In the labelled identity (5), after purity
of the factors, the $N$ additive equations have at least $o$
dependencies, by summing on each orbit. The $F,D_1$ equations left
at least $q$ dimensions, proving (2) for $m=N$.

## A smaller product for level-preserving actions

Now suppose $P$ acts by $p_j$ on the arms at level $j$ for
$1\le j\le h$, reversing roles at the sources $I_j$ for $j<h$.
Write $J_j=I_j^c$. Reuse $F,B,D,Z$ below for permutations on just
$d$ names. Impose the internal equations of the first commutator in
(3) by using one common label on the two $P$ arrows at each internal
vertex. Keep all $(h+1)d$ labels on $\rho,p_1,\ldots,p_h$ independent
at this stage. The remaining root equations are purity of $e$.

Extend a first return by identity with trivial labels outside its set.
Starting at $F_h=W_h=p_h$, proceed upwards by
$$
\begin{aligned}
 \kappa_j &=\operatorname{first}_{J_j}(p_j F_{j+1}),&
 \nu_j &=\operatorname{first}_{I_j}(p_j W_{j+1}^{-1}),\\
 F_j &=\kappa_j p_j,& W_j&=\nu_j p_j,\\
 G_j &=\kappa_j^{-1}p_j F_{j+1},&
 L_j&=\nu_j^{-1}p_j W_{j+1}^{-1}.
\end{aligned}
$$
Besides $e$, the exact tests are purity of $G_j,L_j$ for $j<h$ and
$$
       B=F_1 S^{-1}\rho,\qquad D=W_1\rho^{-1},\qquad D'=D e.
$$
Only the untouched cycles in $G_j,L_j$ need checking. Multiplying
by the inverse first return cuts each touched cycle at its visits
into paths with trivial total labels and one marked site each.

For $P c a^{-1}$ the down-and-back passage starting at a vertex at
level $j$ has transport $F_j$, ending just before applying the parent
$a^{-1}$. Start on the outward role, as one arrives from above after
$a^{-1}$. A reversed source goes up immediately. A regular source
first takes $p_j F_{j+1}$, arriving back at the inward role. It
repeats that passage while at reversed sources and exits by $p_j$
on reaching a regular source. This gives $\kappa_j p_j$. The
passages missing every regular source give the untouched cycles of
$G_j$. The last passage at the root reads $F_1 S^{-1}\rho$, up to
cyclic shift. At a leaf the sole step is $p_h$.

For the second commutator write $P c P^{-1} e c$, extending $e$
by identity off the root. Use two copies of the sites, the first
at the sources of $P$ and the second at the targets. Use a $c$ edge
within each copy and the $P$ edge between copies. The passage from
an inward role in the first copy through the subtree and out its
inward role in the second copy gives $W_j$. An ordinary step $p_j$
exits directly. A reversed step continues down in the second copy,
comes back by $W_{j+1}^{-1}$ to the first copy and returns to the
outward role. At an ordinary source it repeats, and on reaching a
reversed source it exits by $p_j$. This gives $\nu_j p_j$.
The untouched circuits yield the cycles of $L_j$, with the other
direction giving reciprocal cycles. A root start reads $\rho W_1^{-1}$.
A start just inside the first level in the other direction reads
$W_1\rho^{-1} e$. This accounts for both directions of all alternating
circuits, including the changed root turns. At a leaf the passage
is again $p_h$.

### Cancellation at each level

Write $Z_j=\{F_j,W_j\}$, so $Z_h=1$. At one level abbreviate
$p=p_j$, $\kappa=\kappa_j$, $\nu=\nu_j$, $G=G_j$, $L=L_j$ and put
$$
 M=\kappa\nu^{-1},\quad
 A_j=p^{-1}\kappa G L^{-1}\kappa^{-1}p,\quad
 E_j=M G^{-1} M^{-1}L.
$$
The first returns $\kappa,\nu$ commute even with labels by their
disjoint domains. Since $F_j=M W_j$ and $W_j=\nu p$, we get
$W_j^{-1} Z_j W_j=p^{-1}M p M^{-1}$. Substituting
$F_{j+1}=p^{-1}\kappa G$ and $W_{j+1}=L^{-1}\nu^{-1}p$ gives
$$
              Z_{j+1}=A_j (W_j^{-1} Z_j W_j) E_j.             \tag{6}
$$
Consequently $Z_1$ is a product of conjugates of the $G_j,L_j$,
each once in each sign. At the root substitute $S=\rho B^{-1} F_1$
to obtain
$$
               F_1 D' F_1^{-1}=Z_1 (W_1 B W_1^{-1})D B^{-1}.
$$

When $e=1$ numerically, expand the following numerical identity via (6)
$$
          Z_1 (W_1 B W_1^{-1}) D B^{-1} (F_1 D^{-1} F_1^{-1})=1.    \tag{7}
$$
Take every conjugate of a $G_j,L_j,B,D$ factor separately for
the orbit count $o$. Put
$$
                q=|B|+|D|+\sum_{j<h}(|G_j|+|L_j|).
$$
The labelled left side of (7) is $F_1 D e D^{-1} F_1^{-1}$, so its
pointwise identity imposes precisely the remaining root condition,
after which $D'$ is automatically pure. Each $G_j,L_j$ pair costs
only $d-|G_j|-|L_j|$ equations since there are $|J_j|+|I_j|=d$
marked pieces with automatic labels. Including $B,D$ leaves at least
$q$ dimensions. The $d$ additive equations of (7) have at least
$o$ dependencies as before, proving (2) on $m=d$ sites.

## Square presentations and the integral test

Here is the omission rule over arbitrary groups. Take a numerical
identity product of pure labelled factors with total transposition
length $2(m-o)$. The pointwise label equations are implied by all
but **one arbitrarily chosen equation on each joint orbit**.

Indeed expand in pure transpositions as before. The minimum length
forces every merge to join two different components generated by the
preceding transpositions. In each component maintain the assertion
that the number of current cycles with nontrivial label product is
zero or at least two. It starts at zero. In a split the two new
products, based at suitable sites and conjugated if necessary,
multiply to the old one. This follows by cutting the old cycle
at the two ends and inserting inverse labels at the cuts. A split
therefore cannot decrease the number of such cycles, and from zero
creates either zero or two. In a merge the reverse calculation
applies. Merging components with counts zero and at least two cannot
reduce that second count. If both counts are at least two, losing at
most two still leaves at least two. This proves the assertion. At
the end every cycle is a singleton, and at most one could fail in
each orbit, so none fails.

For (5) use the $2N$ independent $X,Y$ labels. Include the cycle words
of $F,D_1$ and all pointwise words of (5) except one per joint orbit.
For (7) use the $(h+1)d$ labels of $\rho,p_1,\ldots,p_h$. Include
the untouched $G_j,L_j$ words, the cycles of $B,D$, and all pointwise
words of (7) except one per joint orbit. In each case the total
number of rows is the number of variables minus $q$ plus $m-o$.
At equality this is a square presentation with the original group.
The integer matrix of signed exponent sums presents its abelianization.
When its determinant is nonzero, the absolute value gives the order
of the abelianization. Unimodularity in the original coordinates is
impossible. Giving every $P$ label the nonzero value in $C_2$ works
in (3), since $P c a^{-1}$ changes parity while each commutator step
has two $P$ letters. To test for exactly this abelian quotient use the
index-two lattice of vectors with even coordinate sum. Its basis is
$2e_1$ and $e_i-e_1$ for $i>1$. Expressing the rows in this basis
replaces the first entry of each row by half its sum, leaving all
other entries unchanged. The resulting matrix is unimodular precisely
for abelianization $C_2$. This test alone gives no assertion that the
full group is abelian.

[Checks](verify_orientation_choices.py) compare the free words to
(3), expand both products, test (1) and (2) over three fields and
compare the smaller square presentations with the raw presentations
by Smith invariants and counts of homomorphisms into the symmetric
group on three letters.
