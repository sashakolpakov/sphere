# A bound by the joint orbits of a comparison and its square conjugate

Use the [arbitrary-order four-block test](arbitrary-orders-in-the-four-block-mother.md)
and its [joint orbit tree](four_block_joint_tree.md). Products act
rightmost first. Write
$$
 D=H^2,\qquad V=\sigma H^{-1},\qquad
 Y=D\sigma D^{-1},\qquad Z=DVD^{-1},\qquad
 \delta=c(V)-\#\operatorname{Orb}(V,Z).
$$
The defect $\delta$ counts how many mergers of $V$ cycles are needed
to obtain the joint orbits. With
$q=\#\{i:\sigma D i\ne D\sigma i\}$, we prove
$$
 \begin{aligned}
 q&\le4\delta,\\
 \#\{H\text{ passing at given }\delta,q\}
    &\le C^d d^{\delta+3q}
      \le C^d d^{13\delta}.                                   \tag{1}
 \end{aligned}
$$
The count is for fixed numerical coefficients. The bound remains
valid with just the binary group test and is exponential for
$\delta=O(d/\log(2d))$. There is no restriction on the lengths of
cycles of $D$ or the two fixed coefficients.

In particular when $V,Z$ have the same cycle supports, they are
equal, $H$ preserves every $\sigma$ cycle and there are at most
exponentially many possibilities for $H$. The proof uses the
involution induced by $H$ on the cycles of $D$ even when the
permutation $\sigma$ does not act on that set.

## Two restrictions from rank

Put $s=c(\sigma)$ and $b=\#\operatorname{Orb}(\sigma,H)$.
The binary equations first impose zero sums of $h$ on $\rho$ and
$\sigma$ cycles. The remaining comparisons set
$$
                     w_i=h_{Hi}+h_i
$$
constant on each $V$ cycle. Use a tree of comparisons per cycle.
Before the comparisons the dimension is
$d+1-c(\rho)-s=d-c(V)$ by transitivity of $\rho,\sigma$ and the
length test. There are exactly $d-c(V)$ comparisons. They are
independent on that space, hence also on the larger space with just
the $\sigma$ sums imposed.

Work in one orbit $E$ of $\sigma,H$. All $\sigma$ sums and
comparisons are local to these orbits. Thus with just those rows
the dimension of the kernel on $E$ is
$c(V|_E)-c(\sigma|_E)$. Any $f$ constant on the joint orbits of
$V,Z$ there gives a solution
$$
                     h_i=f_i+f_{Hi}.
$$
Indeed $f_{Hi}=f_{\sigma i}$ and
$w_i=f_i+f_{Di}$ is $V$-constant. This map from $f$ has just the
constants as kernel since $V,H$ act transitively on $E$. Comparing
dimensions gives
$$
 c(\sigma|_E)-1
 \le c(V|_E)-\#\operatorname{Orb}(V|_E,Z|_E).
$$
In particular
$$
 s-b\le\delta,\qquad
 D\sigma=\sigma D\text{ on }E\ \Longrightarrow\
                       c(\sigma|_E)=1.                         \tag{2}
$$

We will also use the binary matrix of intersection sizes of $H$
cycles with $V$ cycles. Its rank is $c(H)$, even when restricted
to any union of whole $\sigma,H$ orbits with the corresponding cycles
retained. Here and below the rank on a restriction uses the number
of $H$ cycles there. Indeed a combination of the indicators of $H$
cycles with zero sums on each $V$ cycle belongs to the span of the
comparison vectors in the $w$ coordinates. Such a combination
vanishes as a functional of $h$ by $H$ invariance, contradicting
comparison independence unless the combination is zero.

## The commutation defect

Put $A=\sigma\rho$, $B=Y\rho$, $U=\rho^{-1}H^{-1}$. Then $AU=V$
and $BU=Z$. Write $Q=BA^{-1}=ZV^{-1}=Y\sigma^{-1}$. The joint
orbit tree gives transitivity of $A,B,U$. Therefore the graph
joining the orbits of $A,B$ to those of $V,Z$ by the cycles of
$Q$ is connected. Each $Q$ cycle lies in one orbit on each side,
and together the two pairs generate $U=A^{-1}V$ as well.
Writing $e=\#\operatorname{Orb}(A,B)$ and
$t=\#\operatorname{Orb}(V,Z)$ gives $c(Q)\ge e+t-1$.

The permutation cycle inequality
$c(A)+c(B)+c(Q)\le d+2e$, in transposition lengths $|T|=d-c(T)$,
now gives
$$
 |Q|\le |A|+|B|-2(c(Q)-e)
        \le 2(c(V)-1)-2(t-1)=2\delta.
$$
The $q$ failures of commutation correspond exactly to the moved
sites of $Q$, since $Q\sigma D i=D\sigma i$. This proves the first
line of (1).

## Recording the square

We can specify $D$ in at most $C_1^d d^{q+\delta}$ ways. Mark the
$q$ bad steps $i\to\sigma i$ by a subset. On any $\sigma$ cycle
with marked steps give the $D$ image immediately after each of
them. This records at most $q$ site names and determines $D$ on
the entire cycle by commutation on the remaining steps.

On every other $\sigma$ cycle, $D$ maps the cycle to a whole
$\sigma$ cycle preserving cyclic order. This is a partial injection
between cycles. In its directed graph erase one arrow from each
closed component, including loops. Mark the sources of the erased
arrows and give the images of the remaining sources. The graph left
is a disjoint union of paths and isolated vertices on the $s$
cycles. All arrows stay inside the $b$ joint orbits, so at most
$s-b\le\delta$ cycle names are needed. Restore a missing arrow by
closing the path ending at its marked source. Finally the choice
of cyclic shift on each whole cycle costs at most the cycle length
and these lengths sum to at most $d$.

## The quotient with exceptional transitions

Fix this $D$. Write $n=c(D)$ and use its cycles as sites. The
unknown $H$ commutes with $D$ and induces an involution $\bar H$
on these $n$ sites, allowing fixed points. Once $\bar H$ is known,
the lifts cost at most the product of the $D$ cycle lengths by
choosing one image on each cycle.

Call a $D$ cycle bad if it contains at least one of the $q$
commutation failures. Let $j$ be the number of bad cycles.
On every good cycle, $\sigma$ maps the whole cycle onto another
$D$ cycle. Extend this partial injection to a permutation
$\bar\sigma$ of the $n$ sites by any deterministic completion,
depending only on $D,\sigma$. Put $\bar V=\bar\sigma\bar H$.
On a bad cycle with $l$ failures, the image under $\sigma$ consists
of at most $l$ intervals along $D$ cycles. Thus there are at most
$q$ distinct directed transitions between $D$ cycles from all bad
sources, counting different sources separately.

Split the joint orbits of $\bar\sigma,\bar H$ into two classes.
A joint orbit with no bad cycle lifts to a whole orbit of
$\sigma,H$. Both maps act on its $D$ cycles as prescribed, and
$H^2$ is already transitive inside each of them. By (2), $\sigma$
is full on this lifted orbit, so $\bar\sigma$ is full on the
quotient orbit. The projected $V$ action is exactly $\bar V$ there.
Each $H$ cycle corresponds to one $\bar H$ cycle, and every $V$
cycle projects to a repeated circuit of $\bar V$. The intersection
rank therefore gives
$$
             c(\bar H)\le c(\bar V)
$$
on this orbit. Since $\bar H$ is an involution on, say, $l$ sites,
the cycle inequality implies $2c(\bar H)\le l+1$. It has at most
one fixed point. Moreover the cycle deficit
$l+1-c(\bar H)-c(\bar V)$ is even and at most one, hence zero.
These orbits are plane.

Consider together all remaining quotient orbits, $o$ of them on
$N$ sites, so $o\le j\le q$. Their union lifts to an invariant set
for $\sigma,H$ by taking the complement of the preceding orbits.
Restrict all counts in the next two paragraphs to these sites and
their lifts. Make a directed graph on the $N$ sites by including
$C\to C'$ if $V$ sends at least one old site of the $D$ cycle $C$
into $C'$. It has at most $N-j+q$ edges. Indeed $V=\sigma H^{-1}$
first permutes the cycles by $\bar H$ and then has the transitions
just counted for $\sigma$. It also contains all but at most $j$
arrows of $\bar V$. Thus its number of weak components is at most
$c(\bar V)+j$.

Each actual $V$ cycle gives a closed walk in this graph. The
binary vectors recording edge traversals lie in its cycle space,
of dimension at most
$$
          (N-j+q)-N+c(\bar V)+j=c(\bar V)+q.
$$
Here each directed edge is one edge for the binary incidence
matrix, including loops and both members of an opposite pair.
Summing traversals by source $\bar H$ cycle gives exactly the
column of intersection sizes with $H$ cycles. Indeed the original
$H$ cycles are the unions over the $\bar H$ cycles. Consequently
$c(\bar H)\le c(\bar V)+q$ also on this exceptional union.

## Counting the quotient permutations

Let $2g=N+2o-c(\bar\sigma)-c(\bar H)-c(\bar V)$ on the exceptional
union. Since $2c(\bar H)\ge N$,
$$
  2g+c(\bar\sigma)-o
       \le N+o-2c(\bar H)+q
       \le o+q\le 2q .
$$
Every other orbit contributes zero to this expression because
$\bar\sigma$ is full and the pair is plane there. Therefore the
same estimate holds on **all** $n$ sites with the corresponding
total counts. No choice of which sites are exceptional is needed
to apply the [fixed first permutation code](arbitrary-orders-in-the-four-block-mother.md#a-bound-by-the-transposition-length-of-the-square).
For the known $\bar\sigma$ the number of possibilities for $\bar H$
is at most $C_2^n n^{2q}$. Combining this with the square description
and the cyclic shifts of the lifts proves (1).

[Checks of the dimensions, projected graph and square recovery](verify_four_block_defect.py).
