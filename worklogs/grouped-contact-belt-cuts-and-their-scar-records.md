# Grouped cuts of the contact belts

Let $j=kb\ge2$ with $k,b\ge1$. There are marked triangulations of
$\#^{j-k}(S^1\times S^2)$ of size $O(j)$ that distinguish at least
$$
                    \frac{j!}{k!}
$$
records of the original $j$-contact matching. Each cut copies the order
of $b$ actual contacts onto a single scar. The records distinguish
positions within each group and allow the $k$ groups to be interchangeable.
For example, for $b=2$ each target belongs to an intrinsically ordered
pair, and the number of records is $j!/(j/2)!$. At $b=1$ the
construction reaches the sphere and this particular record has one value.
Writing $s=j-k$, one has
$$
       s\log j-j\ \le\ \log(j!/k!)\ \le\ s\log j .
$$
Indeed subtract $s\log j$ and sum $\log(r/j)$ for $k<r\le j$.
The result lies between $\log(j!)-j\log j\ge-j$ and zero.
Padding both banks by $O(m)$ fixed modules preserves the construction
at size $O(m)$ whenever $m\ge j$. Thus for fixed $b\ge2$ and
$j\asymp m\log^*m/\log m$ the grouped record retains
$\Theta(m\log^*m)$ logarithmic choices while reducing the genus by
the fixed fraction $1/b$.

## The group sphere in the native mesh

Take the two banks of rooted binary trees of the [fixed-knot contact
construction](positive-genus-sphere-covers-of-one-fixed-hyperbolic-knot.md).
On each bank use a directory of height $\lceil\log_2 k\rceil$.
Below each of its leaves put a copy of a full binary tree of height
$\lceil\log_2 b\rceil$. Use the first $b$ leaves of each of the
first $k$ copies. Equal depths on the two banks give opposite shores
after joining the two roots. Internal slots order the children and the
root contact fixes the direction. For $k=1$ or $b=1$, the height-zero
tree consists of its root. This gives $m=O(j)$ modules even with the
unused leaves. The two-bank skeleton, the incoming slots, and the
dedicated matching slot are fixed before choosing the bijection $\pi$
from source leaves to target leaves.

Use the sheet-ball and tube charts with the unit twist on each module
annulus. An original matched contact supplies one bounded doubled co-core
sphere transverse to its spine edge. Cut all $j$ of these old belts
temporarily. The result $P$ is a three-sphere with $2j$ balls removed,
with source and target sockets $A_i,B_y$, and spine stubs at their
boundaries. The original manifold is obtained by welding $A_i$ to
$B_{\pi(i)}$ in the original bounded chart. After separating the
welds one can use the same marked $P$ for every $\pi$. The fixed
twists and the two marked bank trees lie in this common chart.
[Contact disk and relative mesh](shared-prefix-scars-on-the-fixed-knot-contact-backbone.md#physical-cuts-and-cap-charts)

For each active source block take a sphere $S_g\subset P$ surrounding
the $b$ source sockets in that block. Here is a placement with
controlled size and marked intersections. Temporarily fill its source
sockets with auxiliary balls. Join them by a thin tree running along an
off-spine parallel of the block's source subtree, trimmed to the active
leaves. Use a short side track at each end to reach the auxiliary ball
away from the marked stub. A small regular neighbourhood of these balls
and the connecting tree is a ball, since thickening a tree joins balls
along disks. Its boundary is $S_g$. Inside $P$ its pocket is a
ball with the $b$ original socket balls deleted. At each leaf include
a short full socket collar, so $S_g$ crosses that leaf's source stub
once. All other sections of the tree track miss the protected spine.
In particular the original rooted source tree stays outside every pocket.
The pockets for different blocks use disjoint subtrees and socket collars.

On $S_g$ mark a copy of the ordered tree reaching exactly those $b$
intersections. One concrete placement takes a narrow ribbon along the
connecting tree, chooses a parallel tree on one face of its thickening,
and extends the terminal branches across their own socket lobes to the
stub intersections. A rooted tree has a consistent such face, by choosing
the framing successively away from its root. Local branch and direction
marks distinguish the root and the order of the outgoing branches.
Equivalently one may keep the padded tree and distinguish its active
outlets. For $b=1$ just mark the one intersection.

Each block uses $O(b)$ cells. Each visited tree edge uses one parallel
track, every branch module has bounded degree, and the terminal socket
collars have bounded size. The parallel track, the frontier, its
marked tree, and the stub segment at each terminal are obtained by
subdivision in these bounded local charts. There are finitely many
chart types, including the bounded module twists; the tracks can be
placed in the upper sheet handlebody away from the glued boundary
except where they reach their assigned socket collars. A product collar
of the frontier and a cone on either copy therefore cost $O(b)$
tetrahedra. The auxiliary socket balls are removed before welding.
Total size, including the rest of the original chart and all cap balls,
is $O(m+j)$.

## Capping and the inverse

Split $P$ along the $k$ spheres $S_g$ and cap both sides of each
split. The central chamber still contains both bank trees, $j$ target
sockets and the copies of the scars met by the initial source stubs.
Each of the $k$ peripheral chambers contains exactly the $b$ source
sockets in its block and the other copy of the ordered scar. From outlet
$t$ of this **peripheral** copy the segment of the old stub in its
pocket reaches socket $A_i$ at position $t$. Weld the original
sockets now. The segment continues across $A_i=B_{\pi(i)}$ into the
central chamber and along its old target stub to the leaf $\pi(i)$.
This is exactly cutting and capping $S_g$ in the welded manifold,
since the $S_g$ were disjoint from the old welds. Use one role to
select all peripheral copies and mark these continuing segments. The
central copy remains attached to the initial source stubs. No curve
joins the two copies of the same scar after the cut.

All the capped chambers are punctured three-spheres. Their gluing graph
has a central vertex and $b$ parallel welds to each of $k$
peripheral vertices. Gluing a spanning tree of these welds joins
punctured spheres to one punctured sphere. The remaining $j-k$
orientation-compatible self-welds add one $S^1\times S^2$ summand
each. This proves the stated topology.

Number the target leaves by the surviving ordered target tree. For each
peripheral scar follow its $b$ outlets in the marked order to read a
tuple of distinct target numbers. The result is an unordered set of
$k$ ordered $b$-tuples, partitioning all $j$ target numbers.
There is a canonical inverse to the quotient description. Sort the
tuples by their least target number, assign them in that order to the
source blocks, and match their consecutive entries to those blocks'
ordered leaves. Every record occurs, and the $k!$ assignments of
its tuples to named source blocks give exactly its preimages among the
$j!$ bijections. Thus $j!/k!$ is the exact number of values of the
decoder. Extra information in a triangulation could distinguish different
inputs with the same value. Only finitely many simplex roles were used.
They can either be encoded by bounded local subdivision, or forgotten
at a cost of at most $\exp(O(m+j))$ in the count at these sizes.
[Finite-role encoding](expanding-matchings-and-recoverable-sphere-surgery.md#recovering-the-action-after-surgery)

## Naming unequal blocks by the scars themselves

Give the source blocks sizes \(b_1,\ldots,b_k\) with sum \(j\), and let \(m_s\) count blocks of size \(s\). Give all active terminals on a bank the required depth parity by adding at most one terminal edge per leaf. Use mirror copies of the two bank trees so their terminals occupy opposite shores and the module count is even. Each block uses its own binary tree with \(O(b_i)\) nodes; the directory uses \(O(k)\). Keep the ordered positions in each block and its fixed place in the source directory. Its peripheral scar has exactly \(b_i\) active outlets, so two size classes cannot be exchanged. The unordered tuple decoder gives exactly \(j!/\prod_s m_s!\) records. In particular blocks of sizes \(1,2,\ldots,k\) recover **every pair** after \(k\) cuts at linear size when \(j=k(k+1)/2\). The unrepaired rank is still \(j-k\).

For arbitrary sizes one can also write the binary rank of each block among the blocks of its size on that block's scar. Put a chain of marked triangles in a small disk of the sphere frontier before cutting; a collar and coning over the modified disk charge a bounded number of tetrahedra per bit. Both scar copies inherit the inscription. This restores the full matching at \(O(j+\sum_s m_s\log(2+m_s))\) tetrahedra. In particular \(k=O(j/\log j)\) equal blocks can be named within linear total volume. At \(k=O(j/\log^*j)\) they still fit within the iterated-log budget for \(j!\) inputs. [Paired cap glyphs](shared-prefix-scars-on-the-fixed-knot-contact-backbone.md)

## What the final simultaneous cuts retain

First consider a common system of $j$ disjoint spheres in $P$,
each surrounding a subset $I_v$ of **source** sockets and no targets.
Root the nesting tree at the component on the target side. The class
of the welded sphere, evaluated on the contact generators, is the
indicator of $I_v$, up to orienting that sphere. Suppose these rows
are a unimodular basis. Subtract from each original row the original
rows of its immediate children. The resulting rows are the indicators
of the pairwise disjoint private sets
$$
                 J_v=I_v\setminus\bigcup_{w\text{ child of }v} I_w .
$$
The simultaneous row operation has determinant one. With $j$
independent rows and $j$ sockets, every $J_v$ is a singleton and
they exhaust the source sockets. After splitting and capping, each
nonroot chamber has exactly one old socket. Its weld attaches it as a
marked three-ball at one target socket of the root chamber. The copies
of its parent and child scars are inside this same ball. In particular
the old inclusion tree of the spheres does not attach different
target balls to each other.

More generally, let the common system in $P$ surround any mixtures
of source and target sockets. Cut and cap its $j$ spheres first.
There are $j+1$ punctured-sphere chambers, since disjoint PL spheres
in the filled $P\subset S^3$ separate it into punctured spheres.
Each of the $j$ original welds gives one edge between the chambers
owning its sockets. The result is a connected sphere exactly when this
graph is a tree. Connectivity is necessary, and a tree of punctured
spheres fills to a sphere. This permits a chamber with several target
sockets. Its neighbours in the final decomposition are then joined by
the actual welds of this tree.

For a **fixed pre-weld marked chamber inventory**, let $m_\tau$
count chambers of each intrinsic type, forgetting external socket
names, and let $T$ include the entire material mesh and marks.
The number of marked sphere readings obtained by tree welds is at most
$$
                    C^j\frac{(j+1)!}{\prod_\tau m_\tau!}
$$
for bounded old socket charts. To encode a welding, root its tree.
Choose a canonical ordering of the sockets in a representative of each
chamber type. Order children by their sockets. Encode the resulting
plane tree and the word of chamber types in preorder. At each nonroot
vertex additionally specify the parent socket. These choices cost at
most $\prod_v \max(1,\deg v)\le 2^{2j}$. The bounded simplicial
weld maps add only a constant per edge. The encoding reconstructs the
glued marked manifold. An automorphism of a chamber only creates more
than one encoding.

In particular, if the fixed inventory yields at least
$\exp(cj\log j)$ distinct sphere readings for fixed $c>0$, it
already contains $j^{c/2}$ distinct chamber types of size
$O_c(T/j)$ for all sufficiently large $j$. For example, call a
chamber large if its size exceeds $4T/(cj)$. At most $cj/4$
occurrences are large. Pick their positions in the preorder word and
specify those occurrences by inventory index; the logarithmic cost
is at most $O(j)+(cj/4)\log(j+1)$. Each remaining place costs at
most $\log K$ for $K$ available small types. If $K<j^{c/2}$,
the preceding encoding falls short of the required count. Capping a
small chamber's sockets with distinguishable-role cones on their actual
triangulations gives a marked sphere at linear cost from which its
punctured chamber is recoverable. With $T=O(j\log j/\log^*j)$
this locates unbounded exponential rates already at size
$O_c(\log j/\log^*j)$ if such a family is achieved. The
conclusion concerns a common inventory. A cut system chosen separately
inside $P$ for each matching can change that inventory.

## Exchange of transverse sphere patches

There is also a version of the tree statement when the new cuts cross
the old socket spheres. Fix in $P$ a common collection of disjoint
proper planar patches $F_a$, with disjoint boundary circles in the
old sockets. Permit a weld only if it matches the boundary circles and
assembles the patches to the desired disjoint, two-sided cutting
spheres. Split $P$ along all the patches. To each resulting copy of
$F_a$ attach its own ball whose boundary is $F_a$ completed by one
disk per boundary circle. A closed patch uses a whole ball boundary.
This yields a fixed inventory $P'$ before any weld is specified.

Each connected region $Q$ of an old socket cut along its circles is
planar. Along its boundary it now adjoins precisely the corresponding
disks of the attached patch balls, giving a boundary sphere
$\overline Q$ of $P'$. Weld corresponding spheres
$\overline Q$ across the original socket maps, extending over the
added disks. This gives precisely the manifold obtained by cutting and
capping the assembled spheres. Indeed, on either side of any one
assembled sphere its patch adjacency graph across the disjoint circles
is a tree. The associated patch balls glue along one disk for each
tree edge, so their union is the one capping ball with exactly the
desired boundary. Using coned boundary circles and coned completed
patches gives linear additional size in the total triangulated area of
the supplied patches and sockets. Their embedding and relative mesh in
$P$ are an input to this assertion. The resulting cap subdivision can
also recover the usual cone on the whole cutting sphere. Give all
cap-ball tetrahedra one common role. Their components under adjacency
across cap-interior faces recover the assembled cap balls, so each may
be replaced canonically by the cone on its marked outer frontier.
Additional interior marks depending on the weld would require separate
data.

If a weld gives a sphere, the closed seam spheres $\overline Q$
separate it. Hence the chambers in $P'$ are punctured spheres and
their gluing graph is again a tree. With $I$ seam circles counted
once per welded socket, it has $j+I$ edges. The costs of possible
individual simplicial weld maps are still at most exponential in total
seam area, since an isomorphism of connected triangulated spheres is
determined by the image of a single flag. Thus transverse seams with
a shared patch template also admit an explicit chamber decomposition.
