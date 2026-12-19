# Binary cut expansion in the cubic mother

Consider the [cubic mother](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md)
$\Lambda=S_3*_{C_2}S_3$ and its index-six free subgroup. Fix a
transitive coefficient pair $Y,Z$ on $n$ names satisfying
$$
                    c(Y)+c(Z)+c(Y^{-1}Z)=n+2 .
$$
The extensions satisfy $K^2=YKZ$, in rightmost-first notation.
Write $|x|$ for Hamming weight and
$$
             (T_Kx)_i=x_i+x_{Ki}+x_{Zi}\qquad\text{over }\mathbb F_2.
$$
On passing extensions this matrix of the stabilizer relations is
invertible. The estimates here use only the stated bounds on its
values.

**Theorem.** Suppose there are constants $c,\delta,\epsilon>0$
such that for every extension being counted,
$$
        |T_K x|\ \ge\ c\sqrt{|x|}\,
                     (\log(2+|x|))^{1/2+\epsilon}
                 \qquad (0<|x|\le\delta n).                     \tag{1}
$$
Then the number of named extensions is at most $C^n$ uniformly in
the coefficient pair. It suffices to test a common list of $O(n)$
cuts of the coefficient action, in the sense below. This includes
every fixed power $|T_K x|\ge c |x|^{1/2+\epsilon}$ on that range.

More generally replace the logarithm factor in (1) by a positive
nondecreasing function $L(|x|)$. The log count in bits is at most
$$
    O_{c,\delta}\left(n+n\sum_{j=0}^{\lceil\log_2 n\rceil}
                                L(2^{j/2})^{-2}\right).            \tag{2}
$$
With $L(t)=\sqrt{\log(2+t)}$ the bound is $O(n\log\log(n+3))$.
Every $L$ with a convergent series gives an exponential count.

## The cut identity

For a set $U$ of names take $f=\mathbf1_U$ and write
$$
                  x_i=f_i+f_{Ki}.
$$
Thus $|x|$ counts precisely the directed $K$ arrows crossing $U$
in either direction. The square gives
$$
      (T_Kx)_i=f_i+f_{Zi}+f_{KZi}+f_{Y KZi}.                    \tag{3}
$$
If $b(U)$ counts the directed $Y,Z$ arrows crossing $U$, we get
$|T_Kx|\le b(U)$ since $KZ$ is a permutation. In particular
the unknown $K$ need not preserve any of the sets $U$.

## Simultaneous control of size and boundary

Use the graph on names with undirected edges from each $Y,Z$ arrow.
Count multiplicities, so its degree is four. It is planar. Indeed
use the bipartite rotation with one edge per name and rotations
$Y^{-1},Z$ on the two classes of cycles. The cycle equality gives
Euler characteristic two and the joint action is transitive. Joining
successive edges at each rotation gives exactly the required graph.

There is a nested binary partition down to singletons, depending
only on $Y,Z$, in which every node $U$ of size $m$ satisfies
$$
                          b(U)\le B\sqrt m                         \tag{4}
$$
for an absolute $B$. Each child has size between $m/3$ and $2m/3$.
Here are details to avoid assuming that a small separator inside a
part controls the edges inherited from earlier splits.

Inside a node attach $\lceil m/b(U)\rceil$ new leaves for each
external edge at its internal endpoint, omitting this step if
$b(U)=0$. The size is at most $6m$. Apply the
[Lipton–Tarjan separator theorem](https://epubs.siam.org/doi/10.1137/0136016)
to the underlying simple graph, repeating on parts larger than
$\alpha m$ for $\alpha=10^{-4}$. The required depth is absolute,
since each part shrinks by a factor at most $2/3$. At each level
there are at most $6/\alpha$ parts requiring splits. Hence
$O(\sqrt m)$ vertices are removed. Also remove the parent of
each removed leaf. The remaining groups of original vertices
have size at most $\alpha m$ and each inherits at most
$\alpha b(U)$ external edges. Indeed each surviving original
vertex still has all its new leaves in its own group.

Send each group independently to a random child. For either
measure (size or inherited count), the variance of the amount
in the first child is at most $\alpha/4$ times the square of
the original total. By Chebyshev's inequality there is a split
within $1/20$ of the original total from the respective means
for both measures simultaneously. This also controls the other
child. Restore the $O(\sqrt m)$ removed original vertices, for
instance all to one child. The children have the stated size
bounds for large enough $m$, and each has boundary at most
$$
                      0.55\, b(U)+O(\sqrt m).
$$
Indeed every edge newly cut has a removed endpoint. Since
$0.55<\sqrt{1/3}$, induction gives (4) on choosing $B$ large.
Below the absolute cutoff just split into equal halves up to
rounding, enlarging $B$ for these bounded sizes.

## Reading all the arrows

For dyadic $s=2^j$ below $n$, partition into the first nodes
of size at most $s$ along all descending paths. These nodes
have more than $s/3$ names. Write $\rho_s(K)$ for the fraction
of directed $K$ arrows with endpoints in different parts.
Include the one-part partition at the next power of two.

For each $i$ give in unary the first $j\ge0$ for which $i,Ki$
belong to the same part, then give $j$ bits for the ordinal
of $Ki$ in this part. Each arrow with first index $j$ is counted
in exactly $j$ of the fractions before division by $n$. Hence
the entire record takes
$$
                        n+2n\sum_{s<n}\rho_s(K)                   \tag{5}
$$
bits. The partitions are common to the family, so there is no
cost for naming them or for deciding which cuts are crossed.

For $s\le\delta n/2$ each part gives $t=|x|\le2s\le\delta n$.
For $t\ge\sqrt s$, (1) in its general form and (3)–(4) imply
$$
                    t\le B^2s/(c^2 L(\sqrt s)^2).
$$
Otherwise use $t\le\sqrt s$. The sum of $t$ over the parts is
$2n\rho_s$, and there are at most $3n/s$ parts. Thus
$$
        \rho_s\le \tfrac32\left(s^{-1/2}
                       + B^2/(c^2 L(\sqrt s)^2)\right).
$$
The larger scales contribute only $O_\delta(1)$ to the sum of
fractions. Summing the record lengths proves (2), and proves
the claim that only vectors from the nodes need testing.

## What unbounded growth would force on both matrices

Take transitive coefficients with the cycle equality and require
$T_K$ invertible. Count triples up to simultaneous conjugacy.
Apply [inversion of the two free generators](transposing-binary-deductions-in-the-cubic-mother.md)
to obtain
$$
      K'=K^{-1},\quad Z'=Z^{-1},\quad Y'=K^{-2} Z K,
                     \qquad T_{K'}=T_K^{\mathsf T}.
$$
The transitivity and cycle equality of the new coefficients follow
from the same calculation as there. In particular transitivity
uses only the binary rank condition. Neither the primed coefficient
pair nor the primed ordering of the names has to be known beforehand.
Use one numbering per coefficient pair up to conjugacy. The
[number of such pairs](counting-cubic-extensions-with-several-coefficient-orbits.md#the-cost-of-forgetting-labels)
is at most exponential. In each numbering use a fixed hierarchy
as in (4). For a triple with several readings choose one, for
instance the least numerical extension.

Consequently the number with $\sum_s\rho_s\le R$ in **either**
reading is at most $2^{2nR+O(n)}$. Count the two readings separately
by (5) and use that inversion is an involution. For a family of
$2^{nf}$ classes with $f$ tending to infinity, all but a fraction
$2^{-nf/2+O(n)}$ therefore satisfy
$$
          \sum_{s<n}\rho_s>f/4\qquad\text{in both readings}.       \tag{6}
$$
This applies to numerical families over a single transitive pair
as well, with a further factor at most $n$ from its centralizer.
It follows in particular that (2) bounds the whole family if
every triple satisfies the expansion test on at least one side.

At a scale $s$ with $\rho=\rho_s>0$, put $M=T_K$ or $T_K^{\mathsf T}$
according to the reading. There is a subspace of dimension at least
$\rho n/(16s)$ on which every nonzero $x$ satisfies
$$
            |x|\ge \rho s/12,\qquad
            |Mx|\le \frac{12B}{\rho\sqrt s}|x|.                 \tag{7}
$$
It has a basis with weights at most $2s$ and with total weight
at least $\rho n/8$.

Indeed discard parts whose cut vectors have weight below
$\rho s/3$. This loses at most $\rho n$ in total weight,
leaving at least $\rho n$. Independently mark every part with
probability $1/2$. Retain a heavy part if marked and at least
a quarter of its crossing arrows have unmarked opposite part.
Given that it is marked, the expected fraction going to unmarked
parts is $1/2$, hence the chance of reaching a quarter is at
least $1/3$. Some marking thus retains at least $\rho n/6$
total weight. Each retained vector has at least a quarter of
its weight on coordinates unique to it among the retained vectors.
Any nonempty sum keeps those private coordinates and the image
has weight at most $B\sqrt s$ per summand by (3)–(4). This proves
all the claims.

This is a necessary condition for a superexponential family in
the [universal problem](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md).
For example, one can discard all scales with
$\rho_s\le s^{-1/4}$ at bounded cost in (6). On the remaining
scales (7) gives many independent vectors with image-to-input
weight ratio at most $12B s^{-1/4}$. The sets of scales for
the two readings may be different.

The calculation does not infer a uniform expansion estimate
from $G_K=1$. It shows which failures would have to be retained
when constructing many passing extensions.

[Checks of the cut identity, two readings, arrow record and subspaces](verify_binary_cut_expansion.py)

## Robustness under changed entries

A further sufficient condition on either matrix is linear expansion
of small supports after changing $d$ binary entries. The log bound
is then $O(n+d\log(2n))$. The locations of the changes can depend
on the extension. No list of them is required.

Indeed write $M'=M+E$ with $|M'x|\ge c|x|$ for $|x|\le\delta n$.
At a scale $s\le\delta n/2$ sum over the vectors in (3). Each
coordinate is present in at most two such cuts. Thus
$$
             2cn\rho_s\le\sum_U (b(U)+|E x_U|)
                          \le 3Bn/\sqrt s+2d .
$$
Now sum (5). In particular $d=O(n/\log(2n))$ still gives an
exponential bound.

This covers an obstruction to the [terminal-policy method](terminal-policies-in-the-cubic-mother.md#why-binary-rank-alone-does-not-supply-these-certificates)
whenever the coefficient hypotheses of this note hold. Its initial
cubic configuration has at least $1.9t$ distinct row neighbours
for every small set of $t$ columns. At least $0.8t$ are met just
once, by counting the $3t$ raw slots. Thus its binary image has
weight at least $0.8t$, including in the presence of parallel
incidences. The repairs change only $O(\log n)$ entries. In that
note's column convention this is the transposed reading here.
The random construction on its own does not impose the coefficient
cycle equality.
