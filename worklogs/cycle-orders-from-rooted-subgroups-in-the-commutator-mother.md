# Recovering cyclic orders by rooted permutation groups

Use the [comparison graphs of the commutator mother](generation-and-folding-in-the-commutator-mother.md)
in the separately transitive case. For right actions the plane
conditions are $c(p)+c(D)+c(Dp)=n+2$ and the same equality for $v$.

Assume $(p,D)$ and $(v,D)$ transitive plane as in the comparison.
Suppose **only the partition of the sites into $D$ cycles** has been
given, along with the usual fixed $p,v$. If the graph $X$ is connected
and its circulation map to the two-vertex graph $\Gamma$ is onto over
some field, then the remaining choices of $D$ number at most $C^n$.

Supply the two plane charts anonymously, retaining the shore names.
Their cost is $O(n)$ bits by the [tree and noncrossing pairing count](local-names-for-the-return-quotient-of-the-commutator-mother.md#recovering-the-erased-and-exceptional-labels). The task is then to match the occurrence
cycles of $D$ in the two charts and give their offsets. Once all
pairings and offsets are known, the site pairing across the two charts
is known. The two permutations $p,v$ and this pairing act transitively
on the doubled sites by connectedness of $X$. Thus one dart image
recovers the entire renaming into fixed coordinates.

Let $S$ be any subset of the labels (cycles of $D$). On the doubled
sites keep the permutations $p$ and $v$ in their respective copies.
For each installed label in $S$, join the two copies of each site by
a matching edge. For each remaining label, keep its star of occurrences
on each side separately, **forgetting** their orders. This structure
is known in fixed coordinates. It is also known in the anonymous
charts once the pairs in $S$ and their offsets have been given.

For $S$ empty there are just two components. For $S$ nonempty there
is exactly one. Indeed give each component a scalar potential over
the field of surjectivity. On $X$ this gives vertex potentials whose
differences are constant per $D$ label and vanish on $S$. Those
differences descend to potentials on $\Gamma$ by the surjectivity
on circulations. A vanishing label equates the two potentials, so
all differences vanish, and $X$ is connected.

Process bands of sizes $(2^{j-1},2^j]$ in descending order, including
size one at $j=0$. Keep one rooted dart on each original shore and
its true image, supplied once. Put $k=2^j$ and let $m_j$ be the number
of labels in the current band. All remaining stars have degree at most
$k$. Consider all isomorphisms of the current structures that respect
the two roots and take the retained permutations to each other.
Their restrictions to the $2m_j$ stars in the band give a coset of
a permutation group $P$ of degree $2m_j$. We need only specify one
such restriction.

Every prime divisor of $|P|$ is at most $k$. Indeed the same holds
for the rooted automorphism group mapping onto $P$. By Cauchy's
theorem a larger prime divisor would yield an automorphism of that
prime order. It propagates fixed darts through each known permutation
and through the matching, and it fixes every dart of a star once
one dart there is fixed, since the star has fewer darts than that
prime. Thus the roots force the entire automorphism to be trivial.

Consequently
$$
 \log|P| \le \sum_{q\le k\ {\rm prime}} v_q((2m_j)!)\log q
 \le 2 m_j \sum_{q\le k\ {\rm prime}}\frac{\log q}{q-1}
 = O(m_j\log(2k)).
$$
Indeed $1/(q-1)\le 4\lfloor k/q\rfloor/k$ for $2\le q\le k$
and the product of $q^{\lfloor k/q\rfloor}$ over these primes
divides $k!$. The decoder can enumerate all isomorphisms and their
distinct restrictions. The chosen restriction names the two anonymous
stars of each current label. Their cyclic orders allow at most $k$
choices of offset to install the matching for that pair. Then erase
the stars of this band and continue.

Since $\sum_j m_j(j+1)=O(n)$ this gives an exponential inventory.
No planarity beyond the initial anonymous chart count was used.

In particular at fixed $p,v$, the logarithms of the count of
passing permutations and of their distinct orbit partitions
differ by at most $O(n)$ whenever the count is positive.
This removes all internal orders from the superexponential
lower-bound question for this comparison. The generation test
still has to hold for at least one order on each proposed partition.

[Checks](verify_rooted_order_groups.py) test the orbit and prime
conditions, successive alignments with independent anonymous names
and final recovery. The group argument also works on examples
without the initial plane equalities when the anonymous charts
are supplied.

## Arbitrarily many joint orbits

The same exponential bound holds without either separate transitivity
assumption. Require each chart plane on each of its components, $X$
connected, and surjectivity on circulations onto the usual $\Gamma$
whose vertices are now the joint orbits of $(p,D)$ and $(v,D)$.
Indeed $\Gamma$ is known in fixed coordinates by the given partition.
Choose a deterministic spanning tree $T$ of it in these coordinates.
For every $S$ containing $T$, the all-dart structure is connected.
The same descent of potentials applies, since vanishing on all tree
edges equates all vertex potentials of $\Gamma$.

Supply the anonymous charts along the tree. Use one root vertex and
its shore, then give the rooted ordered tree shape and the connected
plane chart at each vertex in tree order. Mark the star used by the
parent edge, if any, and the set of stars used by child edges. The
order of the children is chosen by the encoder to be the order of
their marked stars in a deterministic traversal of the supplied
local chart. These masks cost $O(n)$ in total. Give one offset per
tree edge to pair its two stars. Thus the tree matching is known
anonymously, and the same matching in fixed coordinates uses site
identity on the deterministic tree labels. There is no charge for
a bijection between the two lists of tree vertices.

Start the descending bands with $S=T$, supplying one rooted dart
image. All remaining arguments are unchanged. This extension uses
the same fixed $p,v$ and field hypothesis and yields the same bound.
