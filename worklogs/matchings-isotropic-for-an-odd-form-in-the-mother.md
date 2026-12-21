# Counting at fixed mixed interlacement matrix

Use the matching test and the [signed interlacement form](the-signed-interlacement-form-in-the-two-order-mother.md).
Fix the compatible pair $U,W$ on $n=2m$ sites, one common upper
order $L$, and only the **residue modulo two** of the off-diagonal matrix $X$ in that note.
Then **at most $C^n$ matched permutations $R$** have that matrix,
for an absolute constant $C$. There is no restriction on the rank,
entries or sparsity of $X$.

Choose an origin of $L$. Put $O_{ij}=1$ if $i$ comes before $j$,
$O_{ji}=-O_{ij}$ and $O_{ii}=0$. In the notation there form
$$
 K=O-2(C_U X C_W^\top-C_W X^\top C_U^\top).
$$
This is a skew-symmetric integer matrix with odd off-diagonal entries.
On the oriented pair columns of $E$, the form $O$ gives twice the
signed interlacement matrix. Indeed for disjoint pairs the alternating
sum of four comparisons is twice the signed difference of the two
interval indicators. Hence $E^\top K E=0$ modulo four for any integer lift of the prescribed residue.

## Odd matrix lemma

For **any** skew-symmetric integer matrix $K$ on $n$ sites with all
off-diagonal entries odd, the number of perfect matchings for which
$$
          (e_i-e_j)^\top K(e_s-e_t)=0
$$
modulo four on every two pairs is at most $C^n/(n+1)^3$.

Fix $i$. Pairing $i$ with $j$ forces each remaining pair into a
single level modulo four of
$$
     \Delta_j(s)=K_{is}-K_{js},\qquad s\notin\{i,j\}.
$$
Let $k_j$ count the remaining sites outside a largest level, and
write $c_j$ for the value on that level, an even integer.
For any $k\ge0$, at most $4k+2$ candidates have $k_j\le k$.
Indeed take that set of candidates and join $j,\ell$ when
$\Delta_j(\ell)=c_j$ and $\Delta_\ell(j)=c_\ell$.
On every edge
$$
                  (K_{ij}-c_j)+(K_{i\ell}-c_\ell)=0 .
$$
The equality is modulo four. Both summands are odd. Their residues 1 and 3 therefore give a bipartition. With
$d$ candidates the graph misses at most $dk$ pairs and has at most
$d^2/4$ edges, proving the bound.

For the induction use the empty matching at $n=0$ and take $C$
sufficiently large at $n=2$. When $n\ge4$ and the level sizes for
candidate $j$ are $n_1,\ldots,n_t$, their sum is $N=n-2$ and
$$
       \frac{n+1}{\prod_\ell(n_\ell+1)}
               \le \frac{40}{1+k_j}.
$$
Indeed if a largest level has size at least $N/2$, keep that
factor and bound the product of the rest below by $1+k_j$.
Otherwise group the levels into two parts each of size at least
$N/4$ by accumulating until first reaching $N/4$. The product
is at least $(1+N/4)^2$.

Ignoring all interactions between different levels, the induction
bounds the count for this candidate by
$C^{n-2}/\prod_\ell(n_\ell+1)^3$. The total is at most
$$
    \frac{C^{n-2}}{(n+1)^3}
             40^3\sum_{k\ge0}\frac{4k+2}{(1+k)^3}.
$$
The sum is finite, so one absolute $C$ proves the assertion.

Consequently the number of distinct binary matrices $X$ occurring
for fixed $U,W,L$ and the number of passing matchings there differ
by at most an exponential factor.


## Rank errors and a covering condition

For an arbitrary fixed skew integer matrix $K$ with odd off-diagonal
entries, the number of perfect matchings with
$$
          \operatorname{rank}_{\mathbb F_2}(E^\top K E/2)\le h
$$
is at most $C_1^n h!$. The entries being halved are even for any
matching, and the resulting binary matrix is alternating. For exact
rank $r$, record a subset of $r$ pairs on whose indices the principal
matrix $Q$ is nonsingular. Such a subset exists by successive
two-index pivots of the alternating form. This record costs at most
$2^n(2r-1)!!\le 2^{n+r}r!$ choices.

For every unrecorded site $i$ give $v_i$ the binary entries
$(K_{is}-K_{it})/2$ over the recorded pairs $(s,t)$.
The remaining principal matrix equals the product of the mixed
block, $Q^{-1}$ and the transposed mixed block by the vanishing
Schur complement. At any remaining pair $(i,j)$ the mixed row
is precisely $v_i-v_j$. Thus the remaining matching is isotropic
modulo four for the known odd matrix on those sites
$$
        K'_{ij}=K_{ij}-2v_i^\top Q^{-1}v_j\pmod 4 .
$$
This specifies a skew matrix modulo four since $Q^{-1}$ is alternating.
Apply the odd matrix lemma to any skew lift and sum over $r\le h$.

In particular a fixed binary matrix $X_0$ accounts for at most
$C_2^n(2d)!$ passing matchings with
$\operatorname{rank}_{\mathbb F_2}(X-X_0)\le d$.
Indeed form $K$ using $X_0$. Then $E^\top K E/2$ modulo two is
congruent under the invertible stacked incidence matrix to the
alternating form with off-diagonal block $X-X_0$, so its rank equals
twice that difference rank. Consequently an exponential bound would
follow from a covering of all possible binary mixed matrices by
exponentially many balls of radius $O(n/\log(2n))$ in rank distance.

[Checks](verify_odd_isotropic.py) verify the odd recurrence constraints
for all orientations of the complete graphs on two, four and six sites
and the mod-four lift on the twelve-site matching example.

## Unknown corrections of full rank

Work over the binary field. Keep one arbitrary prescribed skew
matrix $K_0$ with odd off-diagonal entries. Index the columns of
$E$ by the $m$ pairs, as before. Suppose the alternating error
$Z=E^\top K_0 E/2\bmod 2$ has a representation
$$
 Z_{ef}=\sum_j (x_{ej} y_{fj}+y_{ej}x_{fj}).
$$
Let $l_e$ count coordinates $j$ with $(x_{ej},y_{ej})\ne(0,0)$.
The number of matchings admitting **any** such representation with
$\sum_e l_e\le M$ is at most
$$
                       \exp(O(n+M)).                             \tag{1}
$$
The coordinates, the support sets, and the two coefficient arrays
are all allowed to depend on the matching.

To prove this, split the pairs into groups by $l_e=t$. For each
$t$ we can take a subset of at least $3^{-t}$ of its remaining
pairs on which $Z$ vanishes identically. Independently at each
coordinate choose one of the three nonzero binary vectors of
length two uniformly. Retain a pair if every nonzero vector it
uses is the chosen vector at that coordinate. The expected
fraction retained is $3^{-t}$. Two retained vectors at any
coordinate are either equal or one vanishes, so their alternating
product is zero.

For each $t$ keep removing such subsets, numbered $1,2,\ldots$
in order of removal. For a uniformly chosen pair of that weight,
the subset number $j$ has mean at most $3^t$ by the geometric
tail. Mark the two sites of each pair with its weight and subset
number. A unary weight and a self-delimiting binary integer for
$j$ cost $O(1+t+\log j)$ bits per site. By concavity of the
logarithm their total cost is $O(n+M)$. Inside each marked class
the odd matrix lemma gives at most exponentially many matchings
in its own size. Multiplication proves (1).

For a prescribed binary centre $X_0$ take $K_0$ from the first
display using that centre. Suppose there is a binary factorization
$X-X_0=F H^\top$. Let $a_e,b_e$ be the columns of $A,B$ in the
signed form note, reduced modulo two. Take
$$
                x_e=F^\top a_e,\qquad y_e=H^\top b_e .
$$
Thus (1) charges only the number of coordinates changing along
the matched pairs. In particular it suffices to have
$$
 \sum_{u\text{ cycle of }U}|u|_{\rm sites}\,\|F_u\|_0+
 \sum_{w\text{ cycle of }W}|w|_{\rm sites}\,\|H_w\|_0=O(n),
$$
where the omitted root rows are zero and $\|\cdot\|_0$ counts
nonzero entries. Each site is used exactly once. For example,
$X-X_0$ can be any partial permutation matrix, even a full
permutation matrix unknown to the decoder. More generally
one can use a separate coordinate for each nonzero entry if
row and column weights are bounded. These examples allow
linear rank.

There is room for a further unknown summand of rank $O(n^{1-\delta})$
in $X-X_0$ for fixed $0<\delta<1$ when $M=O(n)$. For clarity,
write $X-X_0=F H^\top+T$ and use the weights from $F,H$ alone.
Give the pairs of weight greater than $(\delta/3)\log_3 n$
explicitly. There are $O_\delta(n/\log n)$ of them. For each
lower weight the same geometric removal takes at most
$O(n^{\delta/3}\log(2n))$ classes to finish. The marking cost
is unchanged. Inside each class the remaining alternating error
has rank at most $2\operatorname{rank}T$. The rank bound of the
previous section costs $O(n^{1-\delta}\log(2n))$ extra bits
per class, hence $O_\delta(n)$ in total. This also proves an
exponential bound if there are exponentially many possible
centres given the two permutations and order.

All of (1) also works on just a generating set in the
[component closure bound](changing-the-order-on-a-generating-subset-of-the-matching.md). First
give its sites as a subset, use the induced odd form and then
apply the exponential completion estimate.
