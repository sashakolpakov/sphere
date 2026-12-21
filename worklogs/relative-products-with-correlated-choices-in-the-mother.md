# Relative products with correlated choices

Let $P,Q$ be arbitrary jointly distributed permutations on $n$
names. Write $I=I(P;Q)$ for mutual information in bits and
$T=(P^{-1}Q,PQ^{-1})$. Then
$$
          H(P,Q\mid T)\le I+O\bigl(n\log(2+I/n)\bigr).            \tag{1}
$$
Equivalently, up to this additive error,
$$
                H(T)\ge H(P\mid Q)+H(Q\mid P).
$$
The coefficient one of $I$ cannot be decreased, as seen by taking
$P=Q$ uniform in $S_n$. For independent choices this recovers the
[linear estimate](entropy-of-two-relative-permutations-in-the-universal-mother.md).
All logs are to base two except $\ln$.

## Pairs producing prescribed changes

Take the [universal chart of the mother](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
at any fixed $Y,Z$ and let $\mathcal B,\mathcal C$ be arbitrary sets
of its matching solutions. One can require the full subgroup test,
or use any sets of involutions. Write $b=|\mathcal B|$,
$c=|\mathcal C|$ and $r(g)=\#\{(P,Q)\in\mathcal B\times\mathcal C:PQ=g\}$.
For any nonempty set $U$ of products let $R=\sum_{g\in U}r(g)$.
If $R>0$, then
$$
  2\log R\ \le\ \log(bc|U|)
                   +O\left(n\log\left(2+\frac{\log(bc/R)}n\right)\right).
                                                                    \tag{2}
$$
Indeed choose the pair uniformly among the $R$ witnesses. Its
mutual information is at most $\log(bc/R)$ and both entries of
$T$ equal the product. In particular the number of ordered
quadruples giving two equal products satisfies
$$
           \sum_g r(g)^2 \le bc\, 2^{O(n\log(2+\log(bc)/n))}.       \tag{3}
$$
To see this group positive multiplicities in dyadic intervals
$[s,2s)$. Within one interval the sum of squares is at most
$4R^2/|U|$. There are at most $1+\log(n!)$ intervals, which
the displayed error absorbs. The same estimates work for
unrestricted permutations when the product statistic is the pair
$T$. No bound on any centralizer is required.

These are estimates on collisions. Bounding the number of products
realized by passing actions is a separate problem.

## Revealing matching edges

Use the [alternating cycle code](entropy-of-two-relative-permutations-in-the-universal-mother.md#reading-one-alternating-cycle).
It works unchanged with any joint law. At each cycle start use
only the previously traversed cycles to compute the marginal cost
of an edge, the negative logarithm of its probability. The least
cost $m$ over the present cycle suffices to transmit this cycle
given $T$, up to an overhead linear in its length $L$. The
lengths total $2n$. The probabilistic analysis always conditions
on individual edges in traversal order, without $T$ or the choice
of a minimum.

Within a cycle let $s_j$ be the negative logarithm of the
conditional answer probability on the $j$th traversal step.
Append a repeat of the first query, so $s_1\ge m$ and $s_{L+1}=0$.
For $2\le r\le L+1$ look at the history before step $r-1$.
This step queries one matching and gets an answer $a$ with
probability $q_a$. Step $r$ queries the other matching at $a$
in the reverse direction. Write $j$ for this second answer,
and use the following probabilities of that particular edge
of the second matching.

| Symbol | Conditioning |
|---|---|
| $v$ | start of this cycle |
| $u$ | just before query $r-1$ |
| $w$ | after query $r-1$ gives $a$ |

For a given $a$ the location of the second query is already
specified, so $u$ is the entry at that location in the marginal
array before learning $a$. Set
$$
      b_0=-\log q_a=s_{r-1},\qquad
      t=-\log u,\qquad c_0=-\log w=s_r,\qquad
      J_r=(t-c_0)_+ .
$$
The joint answer probability in this history is $q_a w$.

The chain rule gives
$$
                \mathbb E\sum_{\rm cycles}\sum_r J_r\le I+O(n).    \tag{4}
$$
Indeed, in a fixed history let $A$ be the answer to the first
query and $Q_*$ the entire other matching. The conditional
expectation of $t-c_0$ is a mean of relative entropies of the
second answer, comparing its laws after and before $A=a$ at
the same query location. By the log-sum inequality this is at
most the mean of the corresponding relative entropies of $Q_*$,
which is the mutual information between $A$ and $Q_*$ in this
history. Since $A$ is a function of the first matching this is
exactly the expected decrease in the posterior mutual information
of the two whole matchings. Each actual query appears as first
query just once, so these expectations sum to $I$. Replacing the
log ratio by its positive part adds at most $1/(e\ln 2)$ per
query since $w\log(u/w)\le u/(e\ln 2)$ for $w<u$ and the $u$'s
sum to one over possible second answers for fixed $a$.

## The part of a drop not paid by mutual information

Apply $\psi(x)=x/(1-\ln x)$, extended by $\psi(0)=0$, to every
entry of both posterior marginal arrays and let $\Phi$ be their
sum. Again $\Phi\le 2n$. For $D(u,v)=\psi(u)-\psi(v)-\psi'(v)(u-v)$
we have $D\ge0$ and
$$
           v\le u/2\quad\Longrightarrow\quad
           D(u,v)\ge \frac{u}{32(1+t)^2}.                       \tag{5}
$$
Indeed $\psi''(x)\ge 1/[x(1-\ln x)^2]$. Integrate
$(u-x)\psi''(x)$ just on $[u/2,u]$ and use
$1+\ln(2/u)\le2(1+t)$.

Track a running minimum starting at $m$. Just before step $r$
write $d=\min(m,s_1,\ldots,s_{r-1})$. It decreases by
$(d-c_0)_+$. We give a bound for the sum of its decreases down
to zero.

* If $d<r$, charge the entire remainder to $L+1$ and stop.
* If $d-t\le1$, the decrease costs at most $J_r+1$.
* Suppose $d-t>1$. If $d-t+c_0<6\log(d+2)$, pay $J_r$ and
  stop, allowing a further $6\log(m+2)$ for the entire remainder
  including this step. Indeed $d-J_r\le d-t+c_0$.
* Otherwise charge at most $d$ to the potential, as follows.

In the last case $d\le m\le-\log v$ gives $v\le u/2$.
Also $b_0\ge d\ge r$. Thus
$$
 \begin{aligned}
 d q_a w
 &=d\, u\,2^{-(b_0-t+c_0)}\\
 &\le d\,u\,(d+2)^{-6}
 \le 32(r+1)^{-3} D(u,v).
 \end{aligned}
$$
This is a bound on the expected charge from the particular pair
of answers, valid pointwise even when $d$ depends on later
answers through $m$. Sum over all $a,j$, using the full arrays
on the right. There is no repetition of an entry for fixed
history since $a$ specifies the location of the next query.

Write $\Phi_i$ for the value after $i$ edges of this cycle. At
a fixed $r$, stop the history at $\min(r-2,L)$ before taking
expectations. Just as in the independent case the martingale
of edge probabilities gives
$$
       \mathbb E\sum_{\text{both arrays}} D(u,v)
          =\mathbb E[\Phi_{\min(r-2,L)}-\Phi_0]
          \le \mathbb E[\Phi_L-\Phi_0]
$$
conditional on the cycle start. The full arrays use the same
two times for all their entries. The inequality is conditional
Jensen. Histories already finished at this index incur zero
charge. Summing the convergent series over $r$ and telescoping
over cycles bounds all potential charges by $O(n)$.

Finally write $X=\mathbb E\sum m$. The other charges, (4), and
Jensen over at most $n$ cycles (padding by zeros) give
$$
                  X\le I+O(n)+6n\log(2+X/n).
$$
First absorb the logarithm using $6\log(2+x)\le x/2+O(1)$.
Then substitute $X\le 2I+O(n)$ back into the logarithm. The
conditional code has expected length $X+O(n)$, proving (1).

[Checks of the posterior chain rule and the potential charges](verify_correlated_pair_products.py).
