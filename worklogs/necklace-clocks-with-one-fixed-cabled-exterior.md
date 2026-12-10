# Cube matchings with one fixed linear-size necklace exterior

Let \(h\ge3\) be prime, \(n=2^h\), and let \(R\) rotate the \(h\) bits.
There is a family of
\[
             \exp\bigl(\tfrac12 n\log h-O(n)\bigr)
\]
distinct cubic graphs, with a marked directed cycle factor, whose entire
exterior outside the cycle-vertex balls is one fixed triangulated
punctured sphere of \(O(n)\) tetrahedra. There are
\((n-2)/h\) variable balls, each with exactly \(h\) ports, and two
constant-size one-port balls. Only the cyclic order in which each local
cycle visits its boundary ports varies.

All interface subdivisions and the parallel-strand transports are part
of the fixed exterior. The statement supplies this exterior, not cheap
fillings of the variable balls. The generic fillings still give
\(O(n\log h)\) tetrahedra. The construction removes the other fixed
coordinate generator and all changing cable widths from this remaining
geometric problem.

## Rotation alone retains the entropy

The bit rotation has two fixed points and
\(a=(n-2)/h\) cycles of length \(h\). Hence
\[
 |C_{S_n}(R)|=2h^a a!\le 2(n-2)^a\le 2^{n+1}.
 \tag{1}
\]
Let \(M\) run through the perfect matchings of the \(h\)-cube.
The permanent bound gives at least \((h/e)^{n/2}\) choices.
Any isomorphism of the named graphs \((R,M)\) commutes with \(R\),
so (1) bounds its fibre. In particular the second clock generator
\(T(x)=x\mathbin{\mathrm{xor}}1\) need not be retained.
[The two-shuffle clock and matching count](two-shuffle-generators-register-cube-forests.md)

The undirected graph is cubic, allowing the two loops supplied by the
fixed points of \(R\). A matching edge cannot coincide with an R-edge:
rotation preserves Hamming weight and a cube edge changes it.
Forgetting the named factor and its orientations costs only
exponentially many readings. Indeed choose its complementary perfect
matching with at most three incident-edge choices per vertex, then
orient each remaining cycle in at most two ways. Thus the displayed
entropy also survives in ordinary unlabelled cubic multigraphs.
Connectedness of each output is not asserted or needed for its sphere
host.

## The fixed necklace quotient

The fixed graph \((R,T)\) has a material sphere host of \(O(n)\)
tetrahedra. Delete the two R-loops and one R-edge from each nontrivial
R-cycle. The remaining R-paths, and the two fixed-point vertices, are
disjoint embedded trees.
Replace a small regular-neighbourhood ball of each tree by the cone on
its actual boundary, keeping all its T-germs. Derived neighbourhoods
and the replacement charts have linear aggregate cost.

This produces a fixed material sphere host for the quotient \(Q\) whose
vertices are the R-orbits and whose \(n/2\) edges are the old T-edges.
It has no loops, although it can have parallel edges. All these old
edge occurrences remain distinct.

Every rotation orbit of cube edges has exactly \(h\) members and contains
exactly one T-edge: rotating its changed coordinate to bit zero gives
that edge uniquely. Orient this representative from its bit-zero
endpoint \(u\) to \(T(u)\). Its other members are
\[
                 \{R^j u,R^jT(u)\},\qquad 0\le j<h.
 \tag{2}
\]
For a matching define \(m_e\) to be the number of selected edges in
this orbit. Then
\[
                       \sum_{e\in E(Q)}m_e=n/2.
 \tag{3}
\]
Every nontrivial necklace vertex has total incident load \(h\);
each fixed-point vertex has load one.

## A linear exterior for one rich load fibre

Give the old edge \(e\) a positive integer tube cost \(\ell_e\) in the
material quotient host, with
\(\sum_e\ell_e=O(n)\). This includes its subdivisions and the local
endpoint charts. It is not necessary to assume that all individual
edges have bounded length.

Under the uniform distribution on cube matchings, every cube edge is
present with probability \(1/h\), by coordinate symmetry. Formula (2)
therefore gives \(\mathbb E m_e=1\), without an independence assumption.
Consequently
\[
              \mathbb E\sum_e m_e\ell_e=O(n).
 \tag{4}
\]
At least half the matchings have a linear weighted tube cost.
The number of possible nonnegative vectors in (3) is at most
\[
                 \binom{n-1}{n/2-1}<2^n.
 \tag{5}
\]
One fixed vector \(\mathbf m\) therefore supports at least
\((h/e)^{n/2}/2^{n+1}\) matchings satisfying the linear bound.
Quotienting by (1), and optionally forgetting the cycle-factor roles,
still leaves the stated logarithmic count.

For this vector replace every old edge tube by \(m_e\) parallel tracks.
Ordinary product cabling through its actual \(\ell_e\) cells costs
\(O((1+m_e)\ell_e)\). Delete tracks when \(m_e=0\).
The endpoint collars have the same aggregate bound. By (4) for the
selected vector, the entire cabled host has \(O(n)\) tetrahedra.
Remove its vertex balls, retaining the actual port disks and their
maps. This is the promised fixed punctured-sphere exterior.

The ports of each ball may be put on one fixed visiting rim using a
tree contour in its actual boundary chart, at linear aggregate cost.
This fixes a boundary order separately in every ball; it is independent
of the varying matching. No other ordering is silently imposed.

## What varies, and the exact inverse

For each edge \(e\), list its selected phases \(j\) from (2) increasingly.
Assign the corresponding matching edges to the cable tracks in that
order. The same phase order is used at both ends, so the fixed exterior
always pairs track \(t\) with track \(t\). It does not require a
variable transport along an edge.

At each nontrivial necklace, put a directed \(h\)-cycle in its ball,
with one short stem to each boundary port. Arrange its ports around
that cycle in the R-order of their actual endpoint sites. The matching
condition ensures that every one of the \(h\) sites appears exactly
once. A fixed-point ball uses the constant one-loop template.
The resulting graph is exactly \((R,M)\), after suppressing its
material subdivisions.

This inverse needs neither the phase names nor the labels of the
quotient edges: the cycle factor and complementary edge paths already
give the named graph, whose original-input fibre is bounded by (1).
The track numbering only specifies the forward construction.

If the supplied relative cycle balls have sizes \(t_v\), replacing the
holes by them is an actual sphere construction of size
\[
                         O(n)+\sum_v t_v.
 \tag{6}
\]
Arbitrary knotting inside those balls is allowed. A fixed finite palette
records the cycle factor and the complementary paths, so forgetting
those roles costs \(\exp(O(N))\) in an \(N\)-tetrahedron host.

No subentropy estimate for \(\sum_v t_v\) is established here.
In particular a cycle visiting many prescribed boundary ports is not
being treated as a free local operation. Any gain must occur in these
actual relative balls, or in a construction that abandons their
separate-ball interfaces.

## One actual ball can share all repeated local patterns

The separate-ball interfaces can indeed be removed at linear cost,
without claiming that arbitrary local patterns become cheap. Let
\(\pi_v\) be the full \(h\)-cycle on the fixed ordered ports of
necklace \(v\), and let \(\mathcal D\) be the set of distinct such
permutations occurring, with \(P=|\mathcal D|\). If \(p_h(\pi)\)
is the actual relative permutation-ball cost, there is a sphere host
of the same named graph of size
\[
 O\!\left(n+a\log(P+1)+
                 \sum_{\pi\in\mathcal D}p_h(\pi)\right)
   =O\!\left(n+\sum_{\pi\in\mathcal D}p_h(\pi)\right).
 \tag{7}
\]
The equality uses this specific regime: \(a=(2^h-2)/h\), \(P\le a\),
and \(\log a<h\log2\). It is not an assertion for arbitrary numbers
and widths of sockets.

Choose one unused attachment disk at a gap of each socket's port rim.
If necessary a twig in its actual boundary chart carries the gap to
that disk, with linear total cost. In the fixed exterior choose a
tetrahedral-dual tree joining these disks as separate leaf spikes.
Its interior misses the embedded edge tracks, and it has \(O(n)\)
cells. A small regular neighbourhood of this tree together with all
the socket balls is one PL ball \(B\). Its frontier has \(O(n)\)
triangles. The original exterior graph remains literal outside \(B\).

A ribbon contour on the connecting tree concatenates the opened
socket rims, each as one contiguous row, in the tree's leaf order.
The two sides of every tree strip and the chosen gaps supply the
actual seams; no independent row permutation is prescribed. This
gives one fixed boundary rim for \(B\) with all the rows in that
order, including the two constant one-port rows.

Use the [repeated-row port construction](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order)
inside \(B\). Stably sort the \(a\) coarse rows by their pattern,
cable the completed sorter with width \(h\), and later apply its
inverse. At a group of \(k\) identical rows transpose the
\(k\)-by-\(h\) array, cable one chosen port for \(\pi\) with width
\(k\), then transpose back. The cost is
\(O(ah+a\log(P+1)+\sum_{\pi\in\mathcal D}p_h(\pi))\), including
the actual two banks and their return to the original row positions.

Finally bring the incoming and outgoing germ of each site to two
adjacent slots next to its original boundary foot, using one fixed
two-list interleaving. Join them at a private trivalent vertex and
keep its short stem to that foot. The strands of row \(\pi_v\) then
form its directed cycle. The two-bank port attaches to the surrounding
collar ball along one disk containing both banks and their side seam,
so the replacement remains a ball. All these closing charts cost
\(O(n)\).

Thus one supplied port is paid for once per distinct pattern,
regardless of its multiplicity. The old individual socket balls need
not survive; different cycles may become spatially linked inside
\(B\). Their named abstract graph and all its original exterior
attachments survive, which is exactly what the inverse above uses.
Routing independently checked the tree-of-balls, gap seams and
contiguous-row frontier construction.

This establishes repeated-pattern sharing, not the needed bound for
a high-entropy catalogue of distinct patterns. Applying a prefix
dictionary is also permitted when its actual framed edge ports are
supplied, at the [proved shared-prefix cost](shared-prefix-dictionaries-for-nonidentical-permutation-rows.md);
no shorter Four Russians implementation for arbitrary distinct local
patterns is inferred.

## The cost of a dense catalogue of distinct orders

There is a joint construction for an arbitrary set $A\subseteq S_h$ of $P\ge1$ distinct patterns. Give the rows a canonical order as below. Their joint registered port costs at most
$$
 O\bigl(Ph+P\log(h!/P)\bigr).
$$
In particular the **entire** lookup $(\pi,i)\mapsto(\pi,\pi(i))$ on $h!$ consecutive rows costs $O(h\,h!)$. Distinctness of the individual patterns can coexist with linear total cost.

Factor a permutation by successively adjoining letters $j=1,\ldots,h$. At level $j$ left-multiply the preceding permutation by $(x\,j)$, allowing the identity when $x=j$. The preceding permutation fixes $j$, so the image of $j$ identifies $x$ in the inverse. The ordered tree with children in increasing $x$ has exactly $j!$ prefixes at level $j$ and has all $S_h$ as its leaves. Take $b$ maximal with $b!\le P$, $b\le h$, and put $r=h-b$. Retain the prefixes through level $b$ that occur in $A$, then add a single edge to each selected leaf for its entire remaining product (omit this step if $b=h$). Order children by their original leaf intervals. The tree has $O(P)$ vertices because $\sum_{j\le b}j!=O(b!)$. Each early edge is a single transposition and has cost $O(h)$. Each final product is supported on at most $2r$ letters, so stable extraction, a generic port on those letters, and reinsertion cost $O(h+r\log(2+r))$. For $r\ge1$, maximality of $b$ gives $h!/P\ge h!/(b+1)!\ge r!$. The same displayed budget holds for $r=0$.

Apply the material prefix-tree construction to this compressed tree, supplying the rows in leaf order. It charges $O(h)$ per tree vertex and the sum of the edge port costs **once**, including all branching charts. The resulting cost is $O(P(h+r\log(2+r)))$, which proves the claim. With $k$ requests and repetitions, the same construction costs $O(kh+Ph+P\log(h!/P))$ for rows grouped in this leaf order. An arbitrary prescribed request order adds $O(k\log(P+1))$ for the coarse packet sort. At the necklace scale $\log k=O(h)$ this last term is linear in $kh$. [Material prefix-tree construction](shared-prefix-dictionaries-for-nonidentical-permutation-rows.md#statement) · [Sparse output correction](same-degree-three-return-fractions.md#repairs-in-the-output-collar)

Thus every catalogue occupying a fraction at least $e^{-Ch}$ of the permutation population has a grouped joint port of linear cost per site for fixed $C$. For sparser catalogues the term $P\log(h!/P)$ has the same order as the logarithm of the number of possible $P$-subsets, up to $O(P)$. A saving in this term for sufficiently many sparse catalogues would advance the sphere count.
