# Natural alternating steps in the folded flag count

Use the [uniform quotients of the flag action](commutator-orbits-of-differences-between-permutation-lifts.md#the-flag-mother-on-a-uniform-system-of-blocks).
The estimate below allows arbitrary groups on the fibres.
Only the natural actions containing the alternating group can
require a nonlinear cost, and their cost is discounted by the
product of subsequent degrees.

Let $H\le\Gamma=A_4*_{C_3}S_3$ be a one-vertex flag input at
index $12N$ with free restrictions to both factors and full binary
return rank. Write $g=N+1$. Start with a packet tree and the
resulting fixed matching and rotation on $6g$ slots. Choose a
quotient with $b$ site pairs over which triples map bijectively
to triples, the two matchings have no collapsed link, and every
alternating circuit lifts without length change. The last condition
means identity transport on the fibre. A chain of such quotients
is allowed, including no quotient ($b=g$).

Refine the lift from the quotient to the original action into
primitive steps, with degrees $a_1,\ldots,a_s$ in that order and
groups $G_i\le S_{a_i}$. Put
$$
 g_i=b\prod_{j\le i}a_j,\qquad B_i=g/g_i,\qquad
 W_*=\sum_{\substack{i:\ a_i\ge5\\ A_{a_i}\le G_i}}
                    \frac{\log a_i}{B_i}.
$$
The groups are induced by the block stabilizers on the children
of a block in the **slot action**, including the unknown matching.
They need not be groups on blocks of the original packet tree.
All intermediate steps retain the slot conditions, since the
three positions already project bijectively and a circuit closing
after one turn on the original slots does so on every intermediate
quotient as well.

**Bound.** Counting conjugacy classes admitting some such choice
with $b\le b_0$ and $W_*\le w$ gives log count at most
$$
           \frac{16}{83}\big(b_0\log(1+b_0)+gw\big)+O(N).        \tag{1}
$$
For quotients obtained as [balanced kernel classes](refining-the-kernel-classes-in-the-flag-mother.md#a-coarse-return-matrix-and-its-fibres)
one can omit the whole $b_0$ term and add $O(L)$, with
$L=\sum d_p\log(2+d_p)$ for the original return lengths.
Thus with bounded periods, this case is exponential whenever
$W_*$ is bounded. There is no restriction on the number of
solvable steps, the sizes of alternating composition factors
in other permutation representations, or the degree of the
coarsest action in this second estimate.

## Proof

Give the ordered tree record. The known matching and rotation
are transitive together. The whole chain of partitions costs
$O(\log^3(2+N))$ bits by the
[overgroup count](commutator-orbits-of-differences-between-permutation-lifts.md#counting-through-a-chain).
In particular the receiver knows the fixed matching and rotation
at every level in compatible names. The unknown crossings have
full binary row rank at every level. Indeed the lifted matrix
restricts on functions constant on fibres to the matrix at the
next coarser level. Invertibility upstairs implies injectivity
there, and the matrices remain square by the circuit condition.

On the coarsest slots use the
[forward queue estimate](forward-queues-in-the-flag-mother.md)
to obtain the first term in (1), with linear overhead. In the
balanced case the record already gives the matching at that level
by position and opposite sign, for $O(N+L)$ bits in total.

### Steps without the natural alternating group

At a primitive step of degree $a$ over $m$ pairs ($ma=g_i$),
choose coordinates on the fibres by transport along a fixed
tree of known links on sites, using a common index at all
three positions of a site. There are $3m$ fixed link permutations
and $m$ crossing permutations in the fibre group. The link
permutations alone generate a transitive group in these coordinates,
since the lifted fixed graph is connected. The tree transport
makes all tree permutations identities. All other transports
are read by going out along the tree and returning along it.

For $a\ge5$ and $G_i$ not containing $A_a$, choose a representative
of the primitive group up to conjugacy. The number of choices
is $a^{O(\log a)}$ by [Pyber and Shalev](https://www.sciencedirect.com/science/article/pii/S0021869396968180).
Its order is at most $4^a$ by the [Praeger–Saxl bound as given by Maróti](https://www.renyi.hu/~maroti/primitive.pdf#page=1).
A degree below five just costs a constant per arrow.
Store all $4m$ permutations, including the known links, in the
representative. This costs $O(ma)$ bits.

Returning to the original names costs at most $\log_2 a+O(1)$
further bits. Give the image in the named reference fibre of one
point of the representative. Every other identification is
forced by transport along known arrows. Equivalently the choices
differ by a centralizer of a transitive group. This deals with
the fact that all slots were named before the group was chosen.

### Natural alternating and symmetric steps

Here $a\ge5$. Each site has at most $a$ possible mates since
its mate in the parent action is already known. In the queue
estimate with $n=ma$ active rows, $s'$ seeds and $t$ special
forward operations, the record therefore costs at most
$$
       s'\log_2 a+O(n+Kt)
$$
bits. Indeed mark seed sources on the named sites and give each
its target index in the prescribed fibre. The other marks, local
bijections and decoder do not depend on how the seeds were
specified. The pivot estimate, before using any short returns, is
$$
              s'\le \frac{16K-8}{83K-42}n-\frac{t}{230}.
$$
Use $K=\max(6,\lfloor\epsilon\log_2 a\rfloor)$ with a sufficiently
small absolute $\epsilon>0$. The special cost is absorbed by
the negative term up to $O(n)$ since $t\le n$. The difference
between the displayed coefficient and $16/83$ is $O(1/K)$.
Thus the log count for this step is
$$
                     \frac{16}{83}g_i\log a_i+O(g_i).
$$
The $g_i$ grow at least geometrically, so $\sum_i g_i\le2g$.
Summing proves (1). No naming overhead from one step multiplies
the cost at a later step.

For example, if every natural alternating step satisfies
$\log a_i\le C B_i^{1-\epsilon}$ with fixed $C,\epsilon>0$,
then $W_*\le C/(1-2^{-\epsilon})$. This permits unbounded
natural degrees. In contrast a final natural step has $B_i=1$.
Nothing here rules out such steps of arbitrarily large degree,
or forces a useful balanced quotient when the class sizes differ.
