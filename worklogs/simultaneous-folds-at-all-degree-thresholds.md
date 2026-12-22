# Simultaneous folds at all degree thresholds

Use the notation and complete fold hypotheses of
[erasing generator names](erasing-generator-names-in-a-complete-fold.md).
The permutations $C,I$ on visits are recorded before their
generator names. At every edge of the anonymous graph $G$ write
$i=\lceil\log_2 d_x\rceil$ for the bucket of its generator. Opposite
poles have the same bucket.

**Theorem.** Given these bucket numbers, the remaining log
count is $O(n)$ uniformly in the degrees and the number of buckets.
Consequently with no degree bounds the log count is
$$
               O(n)+\frac n2 H((p_i)_i)
                    =O(n\log\log(4+n)),                              \tag{1}
$$
where $p_i$ is the fraction of edges in bucket $i$, $H$ is entropy
in bits and one maximizes over the profiles admitted. In particular
bounded entropy of the degree buckets suffices for an exponential
bound with arbitrarily many high degrees. This strengthens the
single-threshold bound. For (1) encode the histogram by a
composition, then use the multinomial bound for the assignment
to the edges. The graph and bucket recording have only $O(n)$ and
$O(n\log\log(4+n))$ bits respectively.

## Why the different readings can be combined

Let $J=\lceil\log_2 n\rceil$ and for $0\le j\le J$ put
$D_j=2^j$, $A_j=\{x:d_x\le D_j\}$, $B_j=A_j^c$, $h_j=|B_j|$.
Use a separate copy of the auxiliary graph at each level $j$.
Its edges are the $\alpha,\rho$ steps on all darts, the
$\psi$ steps over $B_j$, and the spokes from darts to their
respective pole centres over $A_j$. Give every vertex of this graph
six bits at this level. Give the differences (bitwise exclusive or)
as follows.

* Record the $\rho,\alpha$ differences and the available $\psi$
  and centre differences at their darts. Denote a centre difference
  by $b_j(u)$.
* Use (3) of the erasure proof to mark at most $h_j$ additional
  $\theta$ links and give their differences. The two ends of each
  are already known. Together with the $\alpha,\psi_{B_j},\theta_{A_j}$
  links this connects all the $C$ cycles internally, since at
  $\theta_{A_j}$ the two centre differences give the link difference.
* For every dart give an index distinguishing it within its class
  of identical bit strings over all levels. Supply the index of
  its $\rho$ successor too. For every pole in bucket $i$ give an
  index distinguishing it within its class of poles with this
  bucket and identical centre bits at all $j\ge i$. Repeat this
  index at its darts.

Run one common fold process on $G$, initially with just the
vertices of $G$ as classes. Maintain that darts in one class are
connected by available links at **every** level. The visible
components may be larger and may depend on the level.

For a comparison inside a class, reject unequal buckets. At equal
bucket $i$, test both pole indices and all centre bits from
$j=i$ upwards. Each bit comparison uses the two $b_j$ values and
the relative displacement along visible links at this level.
This detects exactly whether the poles are equal. In that case
merge the classes of the $\psi$ images.
For $j\ge i$ the new difference is given by the $b_j$ at the
opposite pole. For $j<i$ both $\psi$ links were themselves visible,
so the connection already exists. This proves the invariant.

Surjectivity to $F_k$ makes the final folded graph have one vertex,
as in the erasure proof with no names erased. All relative dart
bits are now known. Each $\rho$ difference and successor index
therefore recovers the corresponding $\rho$ step.

## Paying for only the differences that change

Give a non-spoke edge at level $j$ price $1+\lceil\log_2(2+j)\rceil$,
and a spoke of a bucket $i$ centre price $1+\lceil\log_2(2+j-i)\rceil$.
A nonzero difference costs at most a constant times its price,
by recording $j$ or $j-i$ in a self-delimiting code and six bits.
One list terminator per dart and type suffices. Similarly give
all repair levels at each marked $\theta$ link and the corresponding
differences, now including zero. Their total cost is linear since
$$
                    \sum_j 2^j h_j=O(n)
$$
by geometric summation over individual generators.

Partition each auxiliary graph into parts, giving each dart weight
one and each centre of type $x$ weight $d_x^2$. We require part
weight at most $4D_j^2$ and total price across all cuts and levels
$O(n)$. To prove existence, make parallel copies of each edge
according to price, and use the
[grid replacement and graph planarization estimate](erasing-generator-names-in-a-complete-fold.md#pricing-the-differences)
at each vertex with the resulting degree. The graphs still have
Euler genus at most $2h_j$. With $n_i$ original darts in bucket $i$,
the number of vertices after grid replacement satisfies
$$
 M_j=O\left(n\log^2(2+j)+
           \sum_{i\le j} n_i2^i\log^2(2+j-i)\right).
$$
This follows by summing squares of the degrees at darts and centres
separately. Delete $O(\sqrt{h_j M_j})$ vertices to make the graph
planar. Then delete $O(M_j/D_j)$ further vertices to reduce every
component to size at most $D_j^2$, by the
[planar separator bound](https://epubs.siam.org/doi/10.1137/0136016).
Indeed on subproblems of size $s>D_j^2$ charge $O(1/\sqrt{s})$
per vertex and sum geometrically on each descending chain.

If fewer than $q/2$ vertices of a $q$ by $q$ grid are deleted,
its intact rows and columns give one connected subgraph with at
least $q^2/4$ vertices. Assign that original vertex to the part
indexed by this component. At most one terminal per deletion is
outside the intact columns. For every other grid use a singleton
part and discard all terminals at cost at most twice the number
of deletions there. Thus the weight bound holds, and for an
edge between parts every parallel copy lost at least one terminal.
Its total price is covered by the deletion estimate. Summing gives
$$
 \sum_j M_j/2^j=O(n),\qquad
 \sum_j\sqrt{h_jM_j}\le
 \sqrt{\left(\sum_j 2^jh_j\right)\left(\sum_j M_j/2^j\right)}=O(n).
$$
For the first sum use convergence of
$\sum_{r\ge0}2^{-r}\log^2(2+r)$.

## Making the indices short

Independently give each part six uniform bits, using independent
choices at each level. Only cut edges can have nonzero differences.
For darts take starting level $i=0$, and for poles use their own
bucket $i$. At level $j\ge i$, a given object can share its part
with $O(4^{j-i})$ other objects of the same kind and starting
level, by the weight bound. For each potential collision whose
first shared part occurs at $j$, equality of all recorded bits
has probability at most $64^{-(j-i)}$ by independence at earlier
levels. For pairs never sharing a part use $j=J+1$, with the same
cardinality bound by the total number of objects. It follows that
each dart and each pole has expected collision class size $O(1)$.
Distinct indices within each class in unary therefore have expected
total cost $O(n)$, even repeated as specified above. Some choice
attains the bound. No partitions or random bits need be sent as
separate data.

[Checks of simultaneous comparisons, collisions and recovery](verify_simultaneous_fold_levels.py)
