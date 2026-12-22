# Shared orbits of two regular cubic extensions

Use left permutations. Fix $K,V$ on $n=3m$ names and let the
candidates satisfy
$$
                   X\text{ of type }3^m,\qquad X K X^{-1}=V .
$$
This applies in particular to the [free cubic reduction](free-cubic-actions-and-two-transversal-trees.md).
Use one binary string of length $n$ recording whether $Xi<X^{-1}i$
at each name. Work within one such class and pay $2^n$ at the end.

## One colouring on the original names

For a comparison $X,X'$ write
$$
 T=X^{-1}X',\qquad \Gamma=\langle X,X'\rangle=\langle X,T\rangle.
$$
Use the orbits of $\Gamma$ on the original names. They have sizes
divisible by three. Give the orbits of size three the common colour
zero and all larger orbits distinct positive colours, numbered by
increasing least element. Write $x$ for this array and $\mathcal R$
for the collection occurring off the diagonal.

For a class $\mathcal A$ as above,
$$
              |\mathcal A|\le 1+\sum_{x\in\mathcal R}3^{|\{i:x_i>0\}|}.
                                                               \tag{1}
$$
The [colouring argument](shared-partition-records.md) here needs
just the array on the original names. Indeed $Xx=X'x=x$.
The orientation string ensures that the two candidates agree
on every orbit of size three, so the positive support is nonempty
on a distinct comparison.

For each target array $x$ let $U$ be its positive support. Form the
matrix on candidates with entries
$$
 [Xx=X'x=x]\prod_{O\subseteq U}(2+(-2)^{|O|/3})
$$
over actual $\Gamma$ orbits. Use zero if the indicators fail.
The rank is at most $3^{|U|}$ by refining the target on $U$ in
three colours with weights $1,1,-\sqrt[3]2$. For each such
colouring kept by both candidates multiply the two separate
indicators by the product of weights over $U$ and sum. A contributing
colouring is exactly a choice of one refining colour per orbit in
$U$. The factor of an orbit of size three vanishes, and that of any
larger orbit is nonzero.

A nonzero entry therefore requires the positive support of the
actual record to contain $U$. It also requires the target array
to be a relabelling of the actual array, allowing positive classes
to merge or be sent to zero. The entry is determined by the actual
array alone. Except at the target record itself it requires larger
positive support or, on equal support, more positive classes. Starting
with the all-ones matrix, kill off-diagonal entries in increasing
support size and then increasing positive class count, by subtracting
multiples of these matrices. Each subtraction preserves the diagonal
and the previous zeros. This proves (1).

## Recording only moving steps

The following parameters are for an individual comparison. Set
$$
     S=\operatorname{supp}T,\qquad Y=XS=X'S,\qquad U=S\cup Y .
$$
The set $S$ is $K$-invariant because $T$ commutes with $K$, and
$Y$ is $V$-invariant. In an $X$ triple at least two arrows must
change if any do, since two successive unchanged arrows determine
the third. Thus $U$ is precisely the positive support in (1).
Every positive colour occurs in $S$ and equally often in $Y$.

Put $s=|S|$ and let $k$ count the positive colours. Use the
following fixed graph after specifying $S,Y$. On $U$ join each
$i\in S$ to $Ki$, and each $j\in Y$ to $Vj$. Let $p$ be its
number of connected components. Define
$$
      d_{ab}=\#\{i\in S:x_i=a,\ x_{Ki}=b\}
             =\#\{j\in Y:x_j=a,\ x_{Vj}=b\}.
$$
The second count agrees by transport under $X$. Write $d$ for the
number of positive entries in this table. Both marginal probability
distributions of $d_{ab}/s$ are the same, say $q$. Put
$$
        \delta=H((d_{ab}/s)_{a,b})-H(q)
        \le\frac1s\sum_{i\in S}\log
           \frac{|\Gamma i\cap S|}{|\langle T\rangle i|}.           \tag{2}
$$
Indeed $x_i,x_{Ki}$ are constant along a $T$ cycle since $K$
commutes with $T$. Thus the joint distribution merges the moving
$T$ cycles, and $q$ uses individual $\Gamma$ orbits on $S$.
In particular $d$ is at most the number of moving $T$ cycles.

**Bound.** The number of candidates at fixed $K,V$ is at most
$$
      \exp(O(n))\max_{X\ne X'}
               k^{\,d-k+p}\exp(4s\delta),                          \tag{3}
$$
where only comparisons within one orientation class are needed,
and an empty maximum is replaced by one. Thus it suffices that
$(d-k+p)\log k+s\delta=O(n)$ across these comparisons. The
conditional cost here never uses steps at fixed points of $T$.

To prove (3), first record $S,Y$ and choose a deterministic root
in each of the $p$ components, ordering them by numerical name.
Record the weighted transition table up to renaming colours,
together with the colours at the ordered roots. The number of
choices is at most
$$
                      \exp(O(n)) k^{\,d-k+p}.                      \tag{4}
$$
Indeed make an auxiliary directed graph on the $k$ colours and one
distinguished vertex. Use one edge for each positive table entry
and an ordered list of $p$ edges from the distinguished vertex
to the root colours. The underlying graph is connected since it
contains the projections of all paths from the component roots.
Choose a spanning tree rooted at the distinguished vertex, and record
it as an ordered tree with arrow directions. At the distinguished
vertex interleave the other root edges in their original order.
At the colour vertices give arbitrary orders to the remaining outgoing
edges. The tree, these interleavings, and the list lengths cost
$O(n)$ bits by parentheses and unary counts. For each of the
$d+p-k$ extra edges record the other endpoint among the $k$
colours, using tree order for their temporary names. Record positive
table weights totalling $s$ by unary counts. This proves (4).

Now propagate the known root colours along a fixed spanning forest of
the graph on $U$. On traversing an edge use the forward or reverse
conditional law from the table, depending on its direction. Every
consistent colouring has probability at least $\exp(-4s\delta)$
in this procedure. Indeed the negative log probability is bounded
by charging *both* directions on *all* edges. Each direction on
each of the two lists costs $s\delta$. If a conditional law is
undefined, the trial can terminate. The colouring can be canonically
renamed after transmission. This proves the required record count.
Use (1) and pay for the orientation strings to obtain (3).

As in the [joint orbit estimate](common-orbits-of-relative-permutations.md)
there is an independent exponential test if the entropy of
$\Gamma$ orbit sizes, pooled by size, is bounded. Use the same
power sum functional, targeting the diagonal type $3^m$ and the
two separate indicators that the colouring is kept by $X$ and $X'$.
No distinct pair in the class has diagonal type. One can therefore
require (3) only on comparisons not covered by that entropy test.
Indeed select only their records in the triangular elimination, then
multiply entrywise by the independent diagonal-one test.


## Extra constraints from ternary rank

Suppose now $c(K)=m+1$ and the matrix of intersections of $X$
triples with $K$ cycles has rank $m$ over $\mathbf F_3$. For actions
on vectors use $g e_i=e_{gi}$. Write $A=\operatorname{Fix}K$,
$B=\operatorname{Fix}X$ and $N=I+X+X^2$. Then $NA=B$ and the
kernel in $A$ consists of constants. If $A_0$ is any complement
to constants in $A$, then
$$
                \mathbf F_3^{3m}=A_0\oplus X A_0\oplus X^2 A_0.
$$
Indeed the image of $A_0$ in the quotient by
$(X-I)\mathbf F_3^{3m}$ is onto, since the latter subspace is
$\ker N$ on the free triples. Apply $X-I$ successively and use
$(X-I)^3=0$ to obtain spanning. Dimensions give directness.
In particular $X^2$ induces a surjection
$$
             A\longrightarrow
               \mathbf F_3^{3m}/(\operatorname{Fix} K+\operatorname{Fix} V).
$$
The target has dimension $m-1$ by joint transitivity. Its kernel
in $A$ consists exactly of $f$ for which $Nf$ is constant, by
containment and dimensions.

Each $\Gamma$-constant function lies in $B$. Taking its sums
on the $K$ cycles is injective by transposed rank. The sums are
constant on orbits of $T$ on those cycles. They satisfy one
equation with coefficients the lengths of these orbits, since
the sum over all sites is zero. Consequently
$$
        o(X,T)\le o(K,T)-
        [\text{some orbit of }T\text{ on }K\text{ cycles has
                                  length prime to three}].          \tag{5}
$$

There is also a constraint on the components counted by $p$.
Write $F=U\setminus S$ and $b=|F|$. Each name of $F$ is the
unique unchanged arrow in its $X$ triple. Join $f$ to $Xf$ for
$f\in F$ in the graph used for $p$. The new components are exactly
the components on $U$ generated by the $X$ triples and $K$ steps
on $S$. Equivalently use the $X'$ triples for this assertion.

For the proof let $y$ be any function on the original $p$
components, with values in $\mathbf F_3$, and put
$$
               a=1_S y,\qquad c=X^{-1}(1_Y y),
$$
extending by zero. Both are $K$-constant. On an $X$ triple
the sum of $a-c$ is zero except possibly on triples meeting $F$.
On such a triple it is $y(Xf)-y(f)$, since $Xf$ is its one
name outside $Y$. If all the new equalities hold, the rank
test forces $a-c$ constant. It vanishes outside $S$, so is zero
if $S$ is proper. Hence $y(i)=y(Xi)$ on $S$ and, using the added
equalities, throughout $U$. Conversely a function on the
components generated by the triples and $K$ steps on $S$ is
unchanged on $V$ steps on $Y$ since $V=X K X^{-1}$. When $S$
is the entire set, the graph for $p$ is already connected by
transitivity. The same argument for $X'$ uses the very same new
edges. If $p_0$ counts the resulting components, then $p\le p_0+b$.

[Checks of the rank and orbit comparisons](verify_cubic_joint_arrows.py).
