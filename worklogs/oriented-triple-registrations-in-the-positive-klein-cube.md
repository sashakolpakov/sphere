# Oriented triple registrations in the positive Klein cube

Use the [positive cube](a-positive-cube-equation-in-the-klein-mother.md)
at $W^3=1$. Thus $D=W^{-1} C W$, and $C,D$ form a transitive
plane pair. Assume that
$$
     G=\langle z_i\mid z_{C^{-1}i}z_{W i}z_{W^2 i}=1\rangle
$$
has order three. Write $d=c(C)$. A triple of $W$ gives a cyclic
list of three $C$ cycles, allowing repetition. A fixed name gives
a list of length one.

**Theorem.** There are exactly $d-1$ distinct triple lists up to
cyclic shift, and exactly one distinct singleton list. No two
different triple lists have the same unordered multiset. Each
list occurs once or twice. In particular
$$
                     d\le c(W)\le 2d.
$$
The matrix counting occurrences of each $C$ cycle in one copy of
each distinct list is square and unimodular. Reversing a triple
on three different $C$ cycles while retaining its other copy is
therefore forbidden even when the unordered matrix is unchanged.

## The ordinary matrix

Let $P$ act on columns by $(P v)_i=v_{C^{-1}i}$, let $E$ consist
of the indicators of the $W$ cycles, and set
$L=\operatorname{diag}(3/\text{cycle length})$. Then
$$
             M=P-I+E L E^\top,\qquad
             O=2I-E^\top M^{-1} E L .
$$
The first matrix is the integer exponent matrix. Its determinant
has absolute value three. Its image on integer vectors is exactly
the lattice of vectors with sum divisible by three, by the index.
Hence $O$ is integral.

Here is the isometry calculation, also used below over the complex
numbers. If $U^* U=3I$ and
$(P-I+U U^*)X=U$, put $V=U^* X$. Then
$P X=U+(I-U U^*)X$. Comparing Gram matrices gives
$3I-2(V+V^*)+V^*V=0$. Thus $2I-V$ is unitary.
With $U=E\sqrt L$ this proves $O^\top L O=L$ by similarity.
An integral isometry of these weights is a signed permutation.
The columns of weight one must use all coordinates of weight one,
leaving only weight three in the orthogonal complement.
Since $\mathbf1^\top M=3\mathbf1^\top$,
$\mathbf1^\top O=\mathbf1^\top$. Hence all signs are positive.

Write $F$ for the indicator columns of the $C$ cycles and put
$N=F^\top E$. Then
$$
                 \ker(I-O)=\operatorname{im}N^\top .
$$
Indeed for $M y=E L x$, the equality $O x=x$ is equivalent to
$E^\top y=x$, hence to $(P-I)y=0$. Conversely every $y$ fixed
by $P$ gives such a fixed vector. This map is injective on the
$P$-fixed space by invertibility of $M$. Thus there are exactly
$d$ permutation cycles of $O$, and two columns of $N$ are equal
exactly when they belong to the same cycle. For the reverse
implication use the indicator of one cycle in the fixed space.

As in the [two-layer determinant calculation](an-orthogonal-matrix-on-two-cubic-permutations.md#orthogonality-and-the-determinant),
compare absolute values of the coefficient of $t^d$ in
$\det(P-I+t E L E^\top)$. Starting from $M$ gives
$3\det'(I-O)$ since the update factor is
$\det(t I+(1-t)(O-I))$. Starting from $P-I$ gives
$\det(N L N^\top)$, since the absolute determinant on the
complement of the fixed space is the product of the $C$ cycle
lengths, cancelling the Gram determinant of $F$. If $N_0$ uses
one column per permutation cycle this says
$$
       3\prod_j m_j=(\det N_0)^2\prod_j m_j L_j ,
$$
where $m_j$ are the lengths of the cycles of $O$ and $L_j$
their weights. This proves unimodularity and the single class
of fixed names. So far only the abelianization has been used.

## The order within a triple

Put $\omega=e^{2\pi i/3}$ and $R=\mathbb Z[\omega]$. Take one
column of $U$ for each triple, supported on that triple with
entries $1,\omega^2,\omega$ in $W$ order. Consider
$$
                    M_\omega=P-I+U U^* .
$$
Its kernel consists of constants even after reduction modulo
any maximal ideal of $R$. Indeed its equations are
$$
        v_{C^{-1}i}+\omega v_{W i}+\omega^2 v_{W^2 i}=0.
$$
A solution gives a homomorphism from $G$ by sending $z_i$ to the
affine map $x\mapsto\omega x+v_i$ in the field in question.
All $z_i$ are the same element of $G$, since the map onto the
cyclic group of order three sending them all to one generator is
an isomorphism. Thus all translations agree. This reasoning also
works in characteristic three.

The column sums are zero, and the image over $R$ is the entire
zero-sum module. Indeed, in the basis $e_j-e_n$ of that module
the maximal minors generate the unit ideal by the rank statement
in every residue field. Applying adjugates proves surjectivity.
In particular solve $M_\omega X=U$ over $R$. The matrix
$$
                     O_\omega=2I-U^*X
$$
is independent of the solution since $U^*$ kills constants. It
is unitary by the Gram calculation above. Each nonzero entry
over $R$ has squared modulus a positive integer, so this matrix
is a permutation with phases in $\{\pm1,\pm\omega,\pm\omega^2\}$.

Reduce modulo $(1-\omega)$. The matrix $M_\omega$ reduces to
$M$, including at the fixed names, and $U$ reduces to the triple
columns of $E$. For each such column the corresponding column of
$M^{-1} E L$ is integral and solves the same reduced equation
as the column of $X$. Their reductions differ by a constant and
the triple indicators kill constants modulo three. Consequently
$O_\omega$ reduces to the triple block of $O$. Its permutation is
the same and its phases are powers of $\omega$, with no minus sign.

For every $P$-fixed $y$, $U^*y$ is fixed by $O_\omega$. This
follows by applying $M_\omega$ to $y-XU^*y$, which gives zero.
Thus for triples in one permutation cycle their weighted lists
of $C$ cycles agree up to a factor $\omega^j$, by taking $y$
to be the individual $C$ indicators. When the three $C$ cycles
are different, the three weights distinguish their cyclic order.
When a name of a cycle repeats, the ordinary multiplicities already
determine that order.

## No third copy

Use the bipartite rotation graph of $C,D$, with the second
family of cycles identified with $C$ cycles by $W$. Site $i$
joins the first copy of the $C$ cycle of $i$ to the second copy
of the $C$ cycle of $W i$. On three parallel edges, the orders
at their ends must be opposite. Indeed deleting other edges of a
plane pair preserves plane equality in each remaining component,
and two equal three-cycles on the same sites would have cycle
sum three instead of five.

Suppose three copies of the same oriented triple occurred. Align
them by cyclic shifts. For each of the three positions read the
order of the copies in their common $C$ cycle. By the parallel
edge condition, the order at each position is opposite to the
order at the next. This is impossible after three changes. The
argument works even with repeated $C$ cycles, by restricting the
rotation to the three sites at the specified position. For three
copies of a fixed name the order would have to be opposite to
itself. This finishes the proof.

## A four-block family with an explicit reduction to one letter per fibre index

Use blocks $a,b,c,d$ indexed by $i$ in a set of size $m$. In
this section the block $d$ is unrelated to the earlier cycle count.
Take $A,B,S$ permutations of the indices with $S^3=1$. Put
$$
 \begin{split}
 W&:\ (a_i,b_i,c_i),\qquad d_i\longmapsto d_{S i},\\
 C&:\ a_i\longmapsto a_{Ai},\quad b_i\longmapsto c_{Bi},
       \quad c_i\longmapsto d_i,\quad d_i\longmapsto b_{S i}.
 \end{split}
$$
The tests for this family are as follows, writing $H=B S$.

* Require transitivity of $\langle H,A,S A S^{-1}, B^2 S^{-1}\rangle$.
* Require $2c(A)+2c(H)+m+c(A S^{-1} A B^2)=4m+2$.
* Use a letter $p_i$ per index. Define
  $b'_i=p_{A^{-1}i}^{-1}p_i p_{S i}$. The entire group is
  $$
                   b'_{B^{-1}i} p_i b'_i=1\quad(1\le i\le m).
  $$

In fact $D$ acts by
$a_i\mapsto b_{B i}, b_i\mapsto d_{S^{-1}i},
c_i\mapsto c_{A i}, d_i\mapsto a_{S^{-1}i}$.
Thus $CD$ fixes the $b$ sites and returns to $a$ by
$A S^{-1} A B^2$. The orbit partition on $c$ is unchanged by
$A,H$, and $a_i$ is in the component of $c_{S i}$, giving
$S A S^{-1}$ as the third generator. Also $a_i$ is connected to
$c_{B^2 i}$ by $CD$, giving $B^2 S^{-1}$. Conversely colour $c_i,d_i$
by their joint orbit on indices, $a_i$ by that at $S i$, and
$b_i$ by that at $S^{-1}i$. These colours respect both $C,D$.
This proves the orbit test.

For the group let $p_i=z_{d_{S i}}$. The $d$ rows give
$z_{c_i}=p_{S i}^{-1}p_i^{-1}$. The $b$ rows then give
$z_{a_i}=p_i$ since $z_{d_{S^{-1}i}}=p_{S i}$. The $a$ rows
give $z_{b_i}=b'_i$. The remaining $c$ rows are exactly the
displayed words. This calculation works with no assumption on
commutativity.

A particular choice is $S=A B^2 A$. This makes the last return
the identity, removes $B^2 S^{-1}=A^{-1}S A^{-1}S^{-1}$ from
the transitivity test, and reduces the cycle count to
$c(A)+c(H)=m+1$. Here $X=B A$ gives $H=X^2 A^{-1} X$ and
$c(H)=c(A^{-1}X^3)$. Thus at full $X^3$ the entire family is
specified by one prefix $A$ up to numbering. Allowing many
$X^3$ cycles changes the count.

There is a restriction even when the last return is arbitrary.
If the group has order three then $S$ has one or two fixed
points, all in one $H$ cycle. Among the $m$ triples
$(a_i,b_i,c_i)$ equal lists occur in pairs with the same
$A$ cycle through $i$, the same $H$ cycle through $S^{-1}i$
and the same $H$ cycle through $i$, respectively. This follows
by reading the ordered lists starting at the unique $a$ position.
There are no coincidences with triples entirely on $d$.
At $S=A B^2 A$, precisely the number of distinct lists from
triples on $d$ must be repeated pairs among the $m$ triples,
since the number of distinct triple lists is $m$.

For $m=4$ on $0,1,2,3$, take $A=(2,3),B=(0,3,1),S=A B^2 A$.
The group has order three. The triples at indices $2,3$ have
the same list, and the other two lists and the triple on $d$
are distinct. The
[exact verifier](verify_oriented_klein_triples.py) checks ordinary
and cube-root matrices over the integers, including a change of
the starting slot of a repeated triple. It uses GAP to check the
full group.
