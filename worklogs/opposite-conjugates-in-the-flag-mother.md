# Opposite conjugates and six-letter rows in the flag mother

Use the [short square without deletions](closing_shores.md) for
$\Gamma=A_4*_{C_3}S_3$. The following reduction works with
arbitrary cycle lengths. All products act rightmost first.

On $q$ indices take two permutations $p,r$ generating a transitive
group. The coefficients of the square and their opposite versions are
$$
 A=p^{-1}r p,\quad C=r^{-1}p r,\qquad
 a=p r p^{-1},\quad b=r p r^{-1}.
$$
The unknown in the square is $v=p^{-1}r$. Conversely
$v^2 C=A v$ gives $p=v C v^{-1}$ and $r=pv$.
The quotient of the point stabilizer by its first returns has
the presentation
$$
            G=\langle x_i\mid x_i=x_{p i}x_{r i}\rangle .         \tag{1}
$$
Indeed the letters on the $\ell$ sites in the short square
are $x_{r i}$. Test the cycle equality
$$
          c(A)+c(C)+c(CA)=q+2.                                 \tag{2}
$$

**Reduction.** Triviality of (1) forces both $\langle A,C\rangle$
and $\langle a,b\rangle$ transitive. The two tests (2) have identical
cycle lengths, including those of the products. Under these conditions
write $[i]$ for the $ab$ cycle at $i$ and set
$$
        d=q+1-c(p)-c(r)=c(ab)-1.
$$
Take the bipartite graph with vertices the cycles of $p$ and
$r$ and one edge $i$ joining the cycles containing it. Choose
**any** spanning tree $T$. Introduce one letter $g_f$ per $ab$
cycle, setting one of them to $1$. Define
$$
          X_i=g_{[i]}^{-1}g_{[a i]} .
$$
Then
$$
      \boxed{\quad G\simeq
      \langle g_f\ (f\ne f_0)\mid X_i=X_{p i}X_{r i}
                              \quad(i\notin T)\rangle .\quad}    \tag{3}
$$
This uses $d$ letters and $d$ rows of length at most six. In
particular all $q$ original letters are recoverable as two-letter
words. The conditions involve just permutation products, orbits
and free words.

## Two transitivity tests for the price of one rank test

On functions of the sites write $P z(i)=z_{p i}$ and $R z(i)=z_{r i}$.
If (1) has no nonzero binary character, $I-P-R$ and its transpose
$I-P^{-1}-R^{-1}$ are both nonsingular.

Suppose $z$ is constant on $\langle a,b\rangle$ orbits. Then
$u=Pz$ is $r$-invariant and $w=Rz$ is $p$-invariant. Thus
$$
           (I-P^{-1}-R^{-1})(u-w)=-z+z=0.
$$
It follows that $u=w$ is constant by transitivity of $p,r$,
and so is $z$. Inverting both $p,r$ proves the assertion for
$A,C$. The cycle types of $a,b$ are immediate. Also
$$
           ab=p r p^{-1} r p r^{-1},\qquad
           CA=r^{-1}p r p^{-1} r p .
$$
These are cyclic shifts, so $ab=r(CA)r^{-1}$.

## Integrating two lists of positive words

For a permutation $s$ let $W(s)$ impose product one in forward
order around each cycle, using the $x$ letters. Iterating (1) along
$r$ gives $W(a)$ because the successive left factors come from
$p i,p r i,\ldots$. Iterating along $p$ gives $W(b^{-1})$ because
the successive right factors occur in reverse order.

The group on $x$ with just $W(a),W(b^{-1})$ is free on the $d$
unpinned $g$ letters under $x_i=X_i$. Here is a direct proof.
On the cycles of $ab$ take arrows $[i]\to[a i]=[b^{-1}i]$,
indexed by $i$. This is connected since $ab,a$ act transitively.
Both word lists give closed walks on these arrows. Choose a
spanning tree and integrate $g_{[a i]}=g_{[i]}x_i$ on it from
$g_{f_0}=1$, using inverses when needed.

On the bipartite graph of cycles of $a,b$ the complementary
edges are connected. Otherwise take one component and the
words at its vertices. Edges occurring just once in these
words are nonempty by transitivity and lie in the first tree.
This is impossible because their degrees in the graph of $ab$
cycles are even by the closed walks. By (2) the complementary
edges number $c(a)+c(b)-1$, so they form a tree. A leaf word
forces its sole remaining edge to have the stipulated value $X_i$.
Deleting the edge and repeating proves the assertion. Conversely
the two lists telescope for arbitrary $g$ and the first tree
recovers them uniquely. This uses no commutation of the letters.

## Eliminating rows on a second tree

Once both word lists hold, in each $p$ cycle any one omitted row
of (1) follows from all the others. Indeed if $i$ is the omitted
index, expansion from $p i$ along $p$ ends in $x_i$ followed
by the sequence of right factors in reverse order, missing
$x_{r i}$. Their product is $x_{r i}^{-1}$ by $W(b^{-1})$.
Likewise expansion around an $r$ cycle recovers any one missing
row by $W(a)$. This includes cycles of length one.

Consequently leaf deletion on $T$ recovers all its rows from
those off $T$ after integration. This proves (3), including the
isomorphism for nontrivial groups whenever both pairs are
transitive and (2) holds.

## The opposite presentation gives the same group

There is a nonabelian symmetry. Under the transitivity and cycle
hypotheses of (3), including for nontrivial groups,
$$
              G(p,r)\simeq G(r^{-1},p^{-1})
                        \simeq G(p^{-1},r^{-1}).                  \tag{4}
$$
The second isomorphism inverts the letters and reverses the
right hand products. To see the first, label the cycles of $CA$
by $\lambda(i)$ and use $g_i$ as shorthand for the letter at
$\lambda(i)$, with one pinned as before. Since $ab=r(CA)r^{-1}$
we may use $[r i]=\lambda(i)$. In these coordinates
$$
         X_{r i}=g_i^{-1}g_{p^{-1}i}=g_i^{-1}g_{C v i}.
$$
Indeed $[a r i]=[b^{-1}r i]=[r p^{-1}i]$, and $C v=CA p^{-1}$.
Put
$$
                        h_i=g_{C i}g_i^{-1}.
$$
Now the original row at $r i$ reads $X_{r i}=X_{r C i}X_{r v C i}$.
Substituting and using $C v^2 C=CA v$ gives
$$
 g_i^{-1}g_{C v i}
     =g_{C i}^{-1} g_{C v C i}\,g_{v C i}^{-1} g_{v i},
 \qquad\text{or}\qquad
                   h_{v C i}=h_i h_{v i}.
$$
As $v C=r$ and $v=p^{-1}r$, the latter is precisely
$h_j=h_{r^{-1}j}h_{p^{-1}j}$ with $j=r i$.

Conversely, for this last system the opposite conjugates are
$C^{-1},A^{-1}$. Thus the automatic word lists are
$W(C^{-1}),W(A)$. Their solutions are exactly the $h$ above
with unique pinned $g$. In detail, $g_{Ci}=h_i g_i$ uses
left multiplication, so the two word lists are exactly the
closed-walk products on arrows $\lambda(i)\to\lambda(Ci)
=\lambda(A^{-1}i)$ in reverse traversal order. Inverting both
$g$ and $h$ also reduces this assertion directly to the
integration argument. This gives inverse substitutions in
arbitrary groups, proving (4).

In particular to reject by the full group test one may exhibit
a nonconstant assignment of $g$ on the **fixed** cycles of $CA$
satisfying the displayed $h$ equations. A common right factor
normalizes any one $g$ to $1$. Neither the cycles nor the words
$h_i$ in these coordinates depend on the unknown $v$.

## An integral basis carried by the coset graph

Orient the edges of the bipartite graph from $p$ to $r$. In
additive notation take the $q$-by-$d$ matrix with rows
$$
            M_i=X_i-X_{pi}-X_{ri},\qquad
            X_i=g_{[a i]}-g_{[i]} .
$$
Every column is a circulation. Summing over a $p$ cycle cancels
the first two terms and leaves a sum around $b$. The $r$ cycles
give the same conclusion with $a$. On an integral homology pass,
the columns form a basis for the **integral** circulation lattice.
In fact restriction off any spanning tree gives its free coordinates,
and the resulting determinant is a unit by (3). Conversely this
basis condition suffices for trivial abelianization.

Including even the pinned column, the sum of absolute coefficients
on each edge is at most six. There is a generating family of simple
binary cycles with the same bound on the number of uses of any
edge. Reduce the columns modulo two and decompose each into
edge-disjoint circuits, then extract a basis. For binary homology
alone the same conclusion uses just nonsingularity modulo two.

For an explicit homomorphism into the short square, the count
$M_q$ of [the comparison](closing_shores.md) can therefore be
obtained by the following procedure. For fixed $A,C$ take the
solutions $p,r$ of the two conjugation equations. They are
automatically transitive together since their generated group
contains $A,C$. Reject if the opposite conjugates are intransitive,
then apply (3). The correspondence with $v$ is bijective on
the fixed names. For the universal degree $q=216N+8f$ this
leaves $d=24N+2f+1$ letters. More generally $d=1+t/2$ if
there are $t$ triples in $p,r$ combined and every other cycle
is a transposition. This reduces the size of the test. Counting
all the different solutions producing a given short word list
requires a separate multiplicity bound.

[Checks of the two conjugations, trees, word substitutions and
binary circulations](verify_opposite_conjugates.py).
