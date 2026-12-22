# Two plane pairs and one tree for arbitrary four-block transports

Use the notation and rightmost-first convention of the
[arbitrary-order test](arbitrary-orders-in-the-four-block-mother.md).
There is no assumption on the cycles of $\rho,\sigma$ or $H$.
Write
$$
 V=\sigma H^{-1},\qquad Y=H^2\sigma H^{-2},\qquad
 U=\rho^{-1}H^{-1},\qquad Z=H^2 V H^{-2},
$$
and put
$$
 A=\sigma\rho,\qquad B=Y\rho.
$$
Thus $AU=V$ and $BU=Z$. The hypotheses we need are precisely

* $\langle\rho,\sigma\rangle$ transitive,
* $c(A)=c(B)=d+1-c(V)$,
* the only binary assignment with zero sums on $\rho,\sigma$
  cycles and $h_i+h_{Hi}$ constant on $V$ cycles is zero.

For every pass of the test these hypotheses hold. In particular
the cycle counts follow by substituting $c(V)=d-a$. The full group
condition implies the binary one by taking the additive group of
two elements.

**Conclusion.** Both $(A,U)$ and $(B,U)$ are plane on each joint
orbit. Make a bipartite graph on the joint orbits of the first pair
and of the second pair, with one edge for each cycle of $U$.
It is a tree. In particular, up to simultaneous renaming at most
$C^d$ triples
$$
                       (U,V,Z)
$$
arise. For each such triple a single remaining permutation $H$
would recover $\rho=H^{-1}U^{-1}$ and $\sigma=VH$. It must satisfy
$H^2 V H^{-2}=Z$. The display alone does not impose all the tests.

## The binary step

Suppose $f$ is a binary function invariant under $A,B,U$. From
these three invariances we have
$$
        f_{\sigma i}=f_{\rho^{-1}i}=f_{Hi}=f_{Yi}.
$$
Put $h_i=f_i+f_{Hi}$. Its sums on $\rho$ and $\sigma$ cycles vanish
by telescoping. Furthermore
$$
                 h_i+h_{Hi}=f_i+f_{H^2i}
$$
is constant on $V$ cycles. Indeed $f$ is invariant under $AU=V$
and $BU=Z$, and $H^2 V=Z H^2$. Thus $h=0$ by the hypothesis.
The displayed equalities now show $f$ invariant under both
$\rho$ and $\sigma$, hence constant.

This proves that the graph is connected. A function taking a
constant on each connected component would otherwise supply a
nonconstant $f$ as above, by pulling its values back along the
$U$ cycles.

## The cycle inequalities

Let $o_A,o_B$ be the joint orbit counts and $b=c(U)$. The two
permutation inequalities give
$$
   d+1+b=c(A)+c(U)+c(AU)\le d+2o_A,\qquad
   d+1+b=c(B)+c(U)+c(BU)\le d+2o_B.
$$
Connectedness gives $o_A+o_B\le b+1$, forcing equality throughout.
Thus $b$ is odd, $o_A=o_B=(b+1)/2$, and the graph is a tree.
Each pair has equality on every orbit separately since the
individual deficits are nonnegative.

## Encoding the three permutations

Root the tree at a vertex on the $A$ side. At each vertex supply
its local pair up to renaming with a marked site. At a nonroot
vertex mark a site in the incoming $U$ cycle. The incident edges
are the local $U$ cycles, so traverse the remaining cycles in a
deterministic order from the mark to read the children.

Store the ordered tree by parentheses and the local sizes by a
composition of $2d$. By the
[plane case of the permutation pair code](arbitrary-orders-in-the-four-block-mother.md#a-bound-by-the-transposition-length-of-the-square),
the marked local pairs cost $O(d)$ bits together. On each edge
identify the two copies of the indicated $U$ cycle by matching
the child mark to one of the sites of that cycle in the parent.
There are at most the cycle length many choices since the
directions must agree. These lengths sum to $d$. The tree lets
us make all the identifications successively, with no further
registration. The identified sites carry $U$ and both $A$ and
$B$, recovering $V=AU$ and $Z=BU$.

## Why the intermediate conjugate needs another argument

The same cycle equality can fail at $H\sigma H^{-1}\rho$.
For example take
$$
  \rho=(0\ 2\ 3\ 1),\quad \sigma=(0\ 1\ 4)(2\ 3),\quad
  H=(0\ 4\ 2\ 3).
$$
Here $c(A)=c(B)=3$ but $c(H\sigma H^{-1}\rho)=1$.
This is a full group pass. The $\rho,\sigma^{-1}$ products give
$h_4=1$, $h_1=h_0^{-1}$ and $h_3=h_2^{-1}$. Writing
$w_i=h_{Hi}h_i$, the two comparisons for $V=(0\ 2)(1\ 4)$
force $h_0=1$ from $w_0=w_2$, then $h_2=1$ from $w_1=w_4$.

[Checks of the orbit tree and anonymous recovery](verify_four_block_joint_tree.py).
