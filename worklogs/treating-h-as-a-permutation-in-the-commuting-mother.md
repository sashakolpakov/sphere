# Treating $h$ as a permutation in the commuting mother

Take the [commuting mother](all-finite-quotients-of-the-commuting-register-mother.md)
in generators $s,h,w$, with $sh=hs$, $r=s^{-1}w$,
$H=hws$ and $K=h w^2=Hr$. On a transitive action of degree
$m$, let $G$ be the point stabilizer modulo the first returns
of $r,H,K,h$ with all access words.

**Theorem.** At transposition length $|h|\le k$, there are
at most $C^m(3k)!$ simultaneous conjugacy classes for which
$G$ has finite abelianization. This permits arbitrary numbers of
cycles of $r,H,K$. In particular the count is exponential when
$k=O(m/\log(2m))$. At $h=1$ the group itself has a description
by a tree and involutions below.

## The action with $h$ replaced by the identity

Keep $r,s,w$ and put
$$
                  H_0=w s,\qquad K_0=w^2=H_0 r .
$$
Let $p=o(r,H_0)$ and $u=o(r,w)$ be the joint orbit counts.
If $w$ has $e$ even cycles, the graph joining the $p$ orbits
by those cycles has $u$ components. Each edge joins the two
$K_0$ cycles of an even cycle of $w$. Put
$$
   a=e+u-p,\qquad 2g=m+2p-c(r)-c(H_0)-c(K_0).
$$
Here $a$ is the cycle rank of that graph, and $2g\ge0$ by the
cycle inequality. These are the two potential factorial costs
in recovering $r,w$.

Label $r,w$ arrows additively over the rationals. Values for
$s=w r^{-1}$ are thus determined. Require zero sums on returns
of $r,H_0,K_0$. The dimension before dividing by differences of
site potentials is
$$
                           m-u+2g+a .                             \tag{1}
$$
To see this, temporarily label $K_0$ arrows independently of
$r$, using $H_0=K_0 r^{-1}$. On these $2m$ labels the three
families of sums have just $p$ dependencies. Indeed the sum on
a $K_0$ cycle uses its own labels, while the sum on an $H_0$
cycle uses, at index $i$, the $K_0$ label at $r^{-1} i$ minus
the $r$ label there. To cancel both types of label the three
coefficients must agree up to sign on every joint orbit.
Conversely each orbit gives this dependency. This leaves
$m-p+2g$ dimensions.

Now realize the $K_0$ labels as $x_i+x_{w i}$ from labels $x$
on $w$. Around each odd cycle the recursion has a unique solution.
On each even cycle the two separate $K_0$ sums are zero, so the
alternating compatibility condition holds, leaving one free
value. Thus we add $e$ dimensions, proving (1).

## Restoring $h$

Give $h$ arrows zero values. Requiring the $s$ labels constant
on $h$ cycles imposes commutation and costs at most $k$ conditions.
Each of $H=h H_0$ and $K=h K_0$ uses the old arrow values with
a permutation applied to their targets. To retain zero sums,
use a shortest sequence of left transpositions for $h$ on each
of $H_0,K_0$. At a join the old sums already imply the new one.
At a split one new equation suffices for both new sums.

Let $u$ be as above. The edges of the transpositions connect
the $u$ orbits because $\langle r,w,h\rangle$ is transitive.
At least $u-1$ steps join previously disconnected parts and
must be joins for **both** permutations. Hence the total cost
for the two families is at most $2(k-u+1)$. More precisely
one may use the sum $b_H+b_K$ of the two split counts.

The surviving labels give homomorphisms to the rationals
annihilating all four return families. Finite abelianization
makes every such homomorphism zero, so the labels are differences
of site potentials. Those potentials are $h$-constant since
$h$ arrows carry zero. Their dimension modulo constants is
$m-|h|-1$. Using $|h|$ in place of $k$ for the cost of
commutation gives
$$
                2g+a \le b_H+b_K+u-1
                         \le 2k-u+1.                            \tag{2}
$$

## Reconstructing the action

Use the [pair and square-root count](counting-the-commuting-mother-by-cycles-missing-fixed-cosets.md#recording-the-permutations).
For $r,H_0$ the cost apart from an exponential factor is $(2g)!$.
Then $K_0=H_0 r$ is known. Mark cycles for pairing, interleave
along a spanning forest with one offset per pair, and match
the remaining $2a$ slots at cost at most $2^a a!$. This gives
the $u$ components of $r,w$, recovering $s$ there too.

To restore $h$, use a bipartite graph with one vertex per
component of $r,w$ and one per nontrivial cycle of $h$. The
edges are the moved sites. This graph is connected and has
cycle rank $|h|-u+1$. At a component mark the incident sites,
and at a cycle use slots in its cyclic order. Encode a rooted
spanning tree using parent slots and visiting children in local
order, with the component descriptions supplied on first arrival.
This leaves at most $(k-u+1)!$ choices of how to match slots.
The three factorial arguments sum to at most $3k$ by (2).
This proves the theorem.

## Quotients with trivial $h$ action

For $h=1$ the previous conditions $g=a=0$ are also sufficient
for finite abelianization, and
$$
                    G\simeq \mathop{*}_{i=1}^{l} C_2 ,
$$
where $l$ counts the odd cycles of $w$. To see this in the
based arrow presentation, use multiplicative labels in traversal
order. The singleton returns kill $h$ labels. Regard $r,K_0$
as independent, first requiring all returns of $r,K_0,H_0$
to be one. Since $g=0$ the labels are differences of potentials
on each joint orbit. Here is the direct argument.

Take a spanning tree per joint orbit in the graph of $r,K_0$
arrows on the sites and normalize those labels to one. The
remaining arrows connect the return words in the dual incidence
graph, with one edge joining the two words using each arrow.
Indeed the full graph of words is connected on the orbit by
transitivity. Any cut supported on the first tree would be a
nonempty even subgraph of that tree, since each word is a closed
walk. The remaining edges therefore connect all words and
are a tree by $g=0$. Solving the word at each successive leaf
makes every remaining label one.

Thus on every $w$ cycle the labels alternate inverses.
The even cycles form a tree on the $p$ orbits since $a=0$
and $u=1$. The remaining changes of coordinates, one per orbit
with a root fixed, normalize one edge label per even cycle.
Each odd cycle contributes just one independent involution.
This proves the formula, including the trivial group for $l=0$.
In particular finiteness requires $l\le1$.

This conclusion applies to **every system of blocks** on which
$h$ acts trivially, if the original return quotient is finite.
Indeed the block stabilizer $V$ contains the point stabilizer
$U$ with finite index, and $N(U)\subseteq N(V)$. Hence
$[V:N(V)]\le[V:U][U:N(U)]$. With $U=N(U)$ the order of the
block quotient divides the block size. In particular for odd
block size in this case all cycles of the induced $w$ are even.

[Checks](verify_h_permutation.py) verify the character dimensions,
the split counts and the order-two factors against the original
relations.
