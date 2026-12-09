# A material prefix dictionary shares nonidentical permutation ports

The repeated-row construction can share all common geometric prefixes
of a dictionary, not just copies of identical completed ports. This
supplies an actual embedded carrier for the earlier
[whole-prefix tree lemma](whole-prefix-tree-cylinders-with-nonabelian-readout.md).
It is a positive amortization of setup cost. Its row-address term still
pays for the choice of dictionary entries, so no superexponential lower
bound follows yet.

## Statement

Let T be a finite rooted ordered tree with P designated leaves. Internal
entries can be made leaves by private identity stubs. Give every directed
edge e a relative g-strand disk port of size t_e and transport sigma_e.
End disks have actual ordered g-site diameters and the fixed lateral
frame of the
[row-port convention](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order).
Let pi_w be the product transport along the root-to-leaf path to w, and
put

    B = g |V(T)| + sum_e t_e.

For r rows, independently assigned designated leaves w_1,...,w_r, there
is one fully meshed ball port carrying the row-preserving permutation

    (row x, coordinate i) -> (row x, pi_(w_x)(i))

in the original row order, of size

    O(B + rg + r log(P+1)).

If the input rows are already grouped in the fixed leaf order, the
last term is unnecessary. The constant is independent of g, depth,
P, r and the knotting of the supplied edge ports. The output remembers
the actual row permutations; it need not remember a choice of word
when two dictionary leaves have the same product.

More generally, if the leaf-address list has k nonempty constant runs,
the last term can be replaced by k log(P+1). The row endpoints still
cost rg; the lengths of the runs are not being encoded for free.

## Building the carrier, before any row is copied

At every tree vertex keep g state sites. For a vertex with c children,
fork each state into c copies, then transpose the g-by-c array to obtain
c consecutive child-major banks. The forks are disjoint local stars;
their total size is O(gc). The fixed transpose has O(gc) cells and actual
input and output charts. Attach the child's edge port to its bank, and
then its recursive continuation. Distinct child balls attach along
disjoint disks. A ball with finitely many balls attached in this way
remains a ball; the construction uses O(B) cells in total.

All branch stars and edge-port strands form a genuine embedded forest.
Forgetting their embeddings, this is the g-sheeted graph cover of the
tree T specified by the bijections sigma_e. Every graph cover of a tree
is a disjoint union of trees. Thus there are exactly g components Q_i,
one for each root state. The leaf w is met by Q_i at its site pi_w(i).
This is the essential point: the shared carrier is already material,
and it has no cycles to be filled or unpriced mergers to be performed.

The input is one g-site disk. The terminal disks occur in the ordered
tree's leaf order on the rest of the ball boundary. Their actual
diameters concatenate in that order: when a child ball is attached,
replace the parent diameter's segment across its attachment disk by
the first lateral seam of the child, its output diameter, and its
second lateral seam. All these seams are included in the supplied
relative frames. At a fork the child banks were already consecutive.
This gives a simple boundary path through all terminal sites, of total
size O(B), without prescribing a new arbitrary order on a sphere.
A boundary disk and its standard diameter chart can be installed by
the usual linear half-disk collars. Keep the g root sites on the
separate input disk.

## Cable the whole forest, not each expanded prefix

Take disjoint framed regular neighbourhoods N(Q_i) in one fixed derived
subdivision. Their actual frontiers have O(B) cells in total. Choose the
local ribbon order at each branch to be the child order of T, transported
through the given edge-port frames. A ribbon thickening of a tree is a
disk. Its boundary rim and all transverse frames can be carried in
O(B) frontier cells: each coarse tree edge is followed only a bounded
number of times. Arbitrary knotting between the disjoint trees does
not change these relative neighbourhood statements.

If a transported terminal diameter has the opposite direction from its
prescribed packet order, a half-turn in that coarse aperture chart fixes
it. These are finite local frame choices, costing O(B) in total; no
arbitrary permutation within a packet is introduced.

Let r_w be the number of rows assigned to leaf w. At root i place r
points, ordered first by leaf and then by row within that leaf. At the
pi_w(i) terminal of Q_i place r_w points in the matching row order.
This root-to-terminal matching is noncrossing in its ribbon disk.
Apply the whole-tree relative lemma simultaneously to all Q_i. It
replaces their interiors by disjoint strands at total cost

    O(B + rg),

fixing the real external frontier maps and the terminal identifications.
It does not retain intermediate edge-port cross-sections. Retaining
them would defeat the amortization by subdividing every copy at every
prefix. Here the required datum is only the final row permutation.

At the root, transpose coordinate-major order to the desired row-major
order, using O(rg) cells. At leaf w transpose its g-by-r_w terminal
array to row-major order, with cost O(g r_w). These are the fixed matrix
transposes, not arbitrary permutations. The leaf disks already occur
in their fixed order, so the resulting output rows match the grouped
input rows. This proves the grouped-row bound.

For an arbitrary original row list, stable-sort its r coarse rows by
their leaf addresses and apply the inverse sort at the other end.
The coarse sorts cost O(r log(P+1)); cabling each completed coarse sort
by g strands costs O(rg + r log(P+1)), as in the existing repeated-row
lemma. This restores both original row banks and proves the theorem.

For the run refinement, sort the k whole run packets instead. A run of
length a has ga strands, and the coarse cabling lemma permits unequal
packet widths. Thus the completed coarse sorts cost O(rg+k log(P+1)).
Stable sorting retains the order of every row within each run and each
leaf bank. The same whole-forest construction processes the grouped
rows, and the inverse coarse sort restores their original run order.

## What is gained, and what remains

Separate construction of each product port would charge every shared
edge template once for every descendant dictionary entry. The new
construction charges it once. For example, a dictionary of all prefixes
of a chain of L supplied ports replaces the sum of expanded prefix
template costs by the sum of the L original template costs, plus the
actual gL terminal stock. This comparison is with that concatenated
template construction, not a claimed lower bound on the minimum cost
of a completed permutation port.

The input may contain many distinct products and arbitrarily many
independent row selections; the shared forest and all their registrations
are explicit. Nevertheless there are at most P^r row assignments, and
the r log(P+1) term has exactly their information scale. In the
fixed-g asymptotic target the entire dictionary is an allowed one-time
setup B_g anyway. The remaining task is to reduce that actual address
registration cost while retaining enough independent row information.
This lemma removes repeated prefix geometry, but does not remove or
hide the selector cost.

## Independent audit (words)

The construction passes with the stated actual edge-port and frontier
hypotheses. In particular, there is no independent ordering assumption
at the accumulated output bank. Each child attachment replaces one
segment of an already simple boundary diameter. Its two supplied side
seams and its output diameter give a proper arc in the boundary disk
left after removing the child's attaching disk. Replacement arcs lie
in disjoint child boundary disks, so the substitutions cannot cross.
Induction gives the asserted simple path in fixed leaf order, with
only the charged O(B) seams. Its regular neighbourhood is the required
output disk and stays disjoint from the root input disk.

The fork charts also provide the ribbon order, rather than leaving it
to an arbitrary permutation of high-valence directions. At a state
star its child ports have the prescribed child order; edge frames
transport the strips between stars. Since each Q_i is a tree, the
resulting orientable ribbon is a disk. A fixed derived subdivision of
the material carrier supplies disjoint neighbourhoods and their rims
at O(B) total cost. Possible twists along a tree edge can be absorbed
in its framed strip; the remaining terminal reversal is exactly the
stated local half-turn, not a new within-packet matching.

For each root state i, its terminal sites occur once per leaf in that
same order, even though the terminal coordinate pi_w(i) varies with w.
Thus grouping root endpoints by leaf makes the required pairing
noncrossing in this actual ribbon disk. The whole-tree replacement
fixes its external frontier, so every strand retains its own root and
terminal site and hence the product pi_w. It need not preserve the
intermediate cross-sections, and none is used by the stated decoder.
The two matrix transposes consequently restore precisely the desired
row-preserving products.

For constant runs, the coarse sort acts on k actual run packets, and
the completed-sort cabling has widths g times the run lengths. Stable
order within each leaf is retained on both ends. All row sites and
run lengths remain paid for by the O(rg) endpoint stock. This verifies
the claimed O(B+rg+k log(P+1)) bound under the existing unequal-width
cabling lemma, without a charge per expanded root-to-leaf traversal.
