# A complete join carries one-shore lists of candidate partners

Put $j=ab$ with $a,b\ge3$. Number both banks by pairs
$(i,s)\in[a]\times[b]$ in row-major order. Given a matching $\pi$,
write $w(i,s)$ for the column of $\pi(i,s)$. An output reading $w$
gives each source a concrete list of $a$ possible target cells. Each
column occurs exactly $a$ times, and **every** such balanced word
allows exactly $(a!)^b$ full matchings. Independently assign the $a$
different target rows to the sources in each column to attain that
fibre.

The sphere $C_a*C_b$ supplies actual cross-edges for the $j$ source
addresses and actual vertices for the target columns. With one joint
relative strand port of $t$ tetrahedra the following construction
costs at most $t+Cj$ tetrahedra. The port need only transform $w$ to
a concatenation of at most $a$ weakly increasing runs. Run lengths
and the order within each target column are free. Thus the identity
port already works in $O(j)$ for every balanced word with at most
$a-1$ descents, wherever its descents occur in the original source
rows.

## An aperture through the row balls

Call the cycle vertices $A_i$ and $B_s$. The join triangulates $S^3$
by the $ab$ tetrahedra
$A_i A_{i+1} B_s B_{s+1}$ with cyclic indices. Its $A_i$ link is
the suspension of the $B$ rim with poles in the two neighbouring
$A$ directions. Reserve a small ball about each $A_i$ and join
successive balls by tubes along the $A$ cycle with its last edge
omitted. The resulting region $D$ is a ball by tree gluing. Fixed
derived-neighbourhood charts outside $D$ have size $O(ab)$. In
particular the open parts of all $A_iB_s$ cross-edges survive.
On the row-ball portion of $\partial D$, let $p_{is}$ be its actual
intersection with this original cross-edge. Its surviving segment
goes to $B_s$.

For a proposed output word, cut it into at most $a$ weakly increasing
consecutive runs, using empty runs to reach $a$. Let $m_{is}$ be the
number of occurrences of $s$ in output run $i$. No constraint fixes
its row sum; its column sums are $a$. Next to $p_{is}$ put $m_{is}$
output terminals. Take parallel arcs outside $D$ from these terminals
to $B_s$ along the original cross-edge. Keep the old segment from
$p_{is}$ to $B_s$ separately as a source-identification mark.
Each cross-edge has four incident tetrahedron occurrences. A thin tube
in these sectors carries one transverse disk with $m_{is}+1$ sites
and its interval product; short terminal fans continue to $B_s$.
On the link of $B_s$ use a private small sector for each incoming
cross-edge and cone the modified link. These disjoint tube and
endpoint changes use $O(ab+\sum m_{is})=O(j)$ cells altogether,
also when one direction carries many parallel lanes.

The row portion of $\partial D$ with the two tube mouths removed is
an annulus. In the first and last row use a little disk at the unused
pole for the analogous end chart. A simple arc enters from the first
pole, reaches the equator in the gap between $B_b$ and $B_1$, follows
it through $p_{i1},\ldots,p_{ib}$, and leaves through the other end
of the gap for the second pole. A disjoint parallel arc carries the
output terminals, in packets of widths $m_{i1},\ldots,m_{ib}$ near
the respective old directions. Route both arcs through the successive
axis tubes with consistent order. They give two disjoint long arcs
on $\partial D$. The first reads the actual source cells in row-major
order. The second reads precisely the specified consecutive runs.
Both arcs, including the pole turns, use $O(j)$ cells.

The source sites have retained physical names even though $D$ replaces
the old row vertices. Mark the start and direction of the first arc
and the first source of each row. The place of $p_{is}$ on this arc
determines $i$, and its old exterior cross-edge segment ends at the
actual vertex $B_s$. The intact $B$ cycle has a root and direction.
One may also keep a separate row star: in the wide sector between
the two parallel arcs on the row annulus put a hub and fan to all its
source terminals. This sector is a disk with the source terminals
in order on one boundary side. A fan from the opposite side and
its surrounding chart cost $O(b)$ per row. Its spokes and the
old exterior segments give a subdivision of the original complete
bipartite incidence graph. The arc and old segments already suffice
for the inverse.

Insert the supplied port in $D$, keeping its interior mesh. Its ends
have the standard boundary charts with ordered terminal diameters
and its lateral annulus has the fixed frame. To match the two long
arcs above, take narrow disk neighbourhoods of them on $\partial D$.
Use the terminal arcs as diameters, extending each end a little to
the disk rim. Across each diameter interpolate the two ordered lists
by rectangles, allowing extra nonterminal subdivisions. Each
half-disk product can then be coned on its whole boundary with
independent charts on its two ends. The exterior of the two disks
is an annulus. Take one spanning arc in it and cut its collar along
the corresponding rectangle to give a ball; cone its boundary and
reglue the rectangle. One spanning arc of length $O(j)$ in the given
chart suffices, since no lateral twisting is prescribed. The
entire collar is linear in the two boundary sizes, both $O(j)$.
Replacing a ball by a ball preserves $S^3$. Following an input
strand from $p_{is}$ through the port and along its output lane ends
at the actual global bucket $B_{w(i,s)}$.
[Standard port frames and volume conventions](prepared-strands-for-composition-and-cabling.md)

## Independent rows, shared ports, and lists without names

For any input $w$, let $n_{is}$ count the occurrences of $s$ in its
**input** row $i$, and put $p_i(s)=n_{is}/b$. A stable alphabetic
bucket sort on that row costs $O(b[1+H(p_i)])$: use a prefix code
for the positive probabilities in symbol order of average depth at
most $H(p_i)/\log 2+2$, then stably separate the two children at each
visited node. Each source is charged its code depth. Sort the rows
independently, take their parallel union, and use $m_{is}=n_{is}$.
This gives an unconditional candidate-list sphere of size
$$
                         O\!\left(j+\sum_i bH(p_i)\right).
$$
For a fixed occupancy matrix there are exactly
$\prod_i b!/\prod_{i,s}n_{is}!$ intrinsic row words. Its logarithm
is $\sum_i bH(p_i)+O(j)$ uniformly, by the elementary factorial
bounds applied to the positive counts. With each column used once in
every row, the count is $(b!)^a$. Forgetting all names of the global
bucket vertices of any such balanced word identifies exactly $b!$
named words for a fixed rooted source order. It does not allow a
different renaming at each row.
[Alphabetic partition ports](adaptive-routing-of-sparse-catalogue-supports.md#relative-port-operations)

For a row port already in the standard frame, it can instead be
installed in its own row ball at its supplied volume plus $O(b)$ if
that row has $b$ outputs. Thus arbitrary independent standard
width-$b$ ports cost $Cj+\sum_i t_i$ in the transversal case.
Conversely, when the whole local gadget is a row ball with disjoint
strands from its named inputs to the specified output packets on its
boundary, adding the same boundary collar exhibits a relative port
at its actual size plus $O(b)$ in this standard-terminal setting.
This converse concerns row-local strand constructions.

The joint ball also permits actual sharing. To perform the same
permutation $\sigma$ on every row takes one prepared width-$b$
port for $\sigma$ plus $O(j)$ tetrahedra: transpose the rectangle,
cable the common port with width $a$, and transpose back.
More generally, if the source word admits a partition into $h\le a$
weakly increasing subsequences, a stable separation by their $h$
classes leaves at most $a$ increasing runs. This costs
$O(j[1+H(q)])$ for their size fractions $q$. A decomposition into
consecutive runs needs only the identity port. No separate target
sort is present in any of these bounds.

## How many words the identity port reads

In the balanced word population, the number of ways to specify
$a$ labelled increasing runs, permitting empty ones, is
$$
                     \binom{2a-1}{a-1}^{\,b}.
$$
Independently distribute the $a$ copies of each column over the
$a$ runs. Forgetting where the breaks were placed gives exactly the
balanced words with at most $a-1$ descents. A given word admits at
most $\binom{j+a-1}{a-1}$ placements of these weak breaks. Hence as
$a,b\to\infty$ the number of distinct words obtained is
$\exp((\log 4+o(1))j)$. Indeed the logarithm of the numerator is
$j\log 4-O(b\log(a+1))$, and the logarithm of the placement bound
is $O(a\log(b+1))$.

There is also an exact count. If $A_k$ is the number of balanced
words with $k$ descents, splitting any fixed such word into $u$
possibly empty increasing runs has $\binom{j+u-k-1}{j}$ choices
for $u>k$, and none otherwise. The run indices are weakly
increasing and must strictly increase at every descent. Consequently
$$
 \binom{a+u-1}{a}^{\,b}
       =\sum_{k<u}A_k\binom{j+u-k-1}{j},\qquad
 \sum_{k<a}A_k
       =\sum_{h=0}^{a-1}(-1)^h\binom{j}{h}
                             \binom{2a-1-h}{a}^{\,b}.
$$
The second equality follows by multiplying the generating series in
$z^{u-1}$ of the first by $(1-z)^j$ and taking coefficient $a-1$.

This also quantifies the effective size of a library of joint port
permutations. Write $D=\sum_{k<a}A_k$ and $M=j!/(a!)^b$. Every fixed
joint permutation handles exactly $D$ of the $M$ balanced source
words by choosing these output runs. A library covering every word
therefore needs at least $M/D$ permutations. Without a material-size
restriction on their ports, $\lceil(M/D)(1+\log M)\rceil$ suffice:
choose them independently uniformly in $S_j$. The sites act
transitively on balanced words, so each word is missed with
probability at most $\exp(-D\,\#\mathrm{library}/M)$; summing over
the words gives positive probability of full coverage. Thus the
actual unsorted output runs supply $\log D=(\log4+o(1))j$ nats per
joint port in this construction, and the least set-cover library
matches this logarithmic saving up to $O(\log(2+\log M))$. Its
existence proof assigns no small triangulation cost to the chosen
permutations.

## A sharp limit for a fixed mesh with finite markings

For any lists of allowed target sites of row sizes $r_x\ge1$, the
number of compatible permutations is at most
$\prod_x(r_x!)^{1/r_x}$. To see this, choose a uniform compatible
permutation and expose its assigned targets in an independent random
order of sources. Condition on the previous assignments to bound
each conditional entropy by the expected logarithm of the number of
available members of its list. For a fixed permutation, the owners
of these $r_x$ targets include $x$; its rank among these owners is
uniform in the exposure order. Thus its expected logarithm is
$\log(r_x!)/r_x$. Summing proves the claim, including overlapping
and nonpartition lists. If all $r_x\le r$ the bound is
$(r!)^{j/r}$. Equal disjoint blocks of size $r$ attain it when
$r\mid j$, as the target columns do here.

On one fixed $O(j)$-tetrahedron triangulation with a fixed finite
palette there are only $\exp(O(j))$ decorated readings. To cover
all $j!$ inputs by such readings with list sizes at most $r$ requires
$r=\Omega(j)$, by the preceding bound and the factorial estimates.
Thus the join's unchanged tetrahedra and finite markings alone
cannot deliver a vanishing fraction of all targets as the list for
every source and every matching. Replacing $D$ changes the actual
triangulation. The constructions above specify the volume of that
change. Distinct marked candidate words transfer to bare sphere
types after uniform finite-role subdivision; direct erasure of the
marks can instead cost a factor exponential in the mesh size.
[Finite-role inverse](expanding-matchings-and-recoverable-sphere-surgery.md#recovering-the-action-after-surgery)
