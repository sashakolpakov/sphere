# Probability levels in the cubic mother

Use the [index-six subgroup](universal-extensions-of-one-symmetric-action-in-the-cubic-mother.md)
of $\Lambda=S_3*_{C_2} S_3$. Fix $Y,Z$ on $n$ names. Consider a family
$\mathcal F$ of extensions $K^2=YKZ$ for which
$$
               (T_K x)_i=x_i+x_{Ki}+x_{Zi}
$$
is invertible over $\mathbb F_2$. This is necessary for the native
presentation to be trivial. Composition is rightmost first.

Use the [common triangle dictionary](triangle-completions-in-the-cubic-mother.md)
of the family, or any common superset. The actual triangle at $i$ is
$$
   (i\to u,\quad u\to v,\quad Zi\to Y^{-1}v),
                   \qquad u=Ki,\quad v=K^2i.                       \tag{1}
$$
**Hypothesis.** In each actual triangle, at least two of its three
occurrences have at most $d$ dictionary completions given their
arrow and role. Call two such occurrences cheap. No matching of
triangles to distinct cheap owners is assumed.

Here are two bounds on named extensions. They use $O(n\log(2d))$
bits of local data. All logs are base two.

* The remaining cost is at most $\log(r!)$ for
  $r=\lfloor n/10\rfloor$. If $Y^2=1$ one can take
  $r=\lfloor\min(n/14,|\operatorname{supp}Y|/10)\rfloor$.
* Alternatively the remaining cost is at most the mean integral
  of a component count in (5) below, maximized over the local data.
  This can be linear even with many components and without a
  cheap perfect matching. A sufficient condition is that on all
  the tested levels every component with boundedly many outgoing
  triangles either contains a local mate or has all its boundary
  pairs represented by mates, and that the integral for the
  components with more outgoing triangles is linear.

The hypothesis is additional to binary rank. Neither the hypothesis
for all passing families nor a uniform linear bound on the integral
is proved here.

## Fixed links, components and the rank calculation

Give each name two sites $O_i,I_i$. The mates $O_i,I_{Ki}$
represent the unknown arrows. The fixed links are
$$
               O_i O_{Zi},\qquad I_u O_u,\qquad I_v I_{Y^{-1}v}.
$$
The six alternating steps of (1) use one of each kind. Keep the
ports of the links distinct, including at loops. Each fixed link
is used exactly once, and each mate is used in three roles.

In source order record at each arrow which roles are cheap and
the index in each such list. This defines a fibre of the family
at the stated local cost. In this fibre knowing one cheap occurrence
recovers its entire triangle. Draw directed arcs from each cheap
occurrence to the other two. A vertex of this graph is an actual
arrow. In particular, the two cheap occurrences communicate in
both directions. Later we also use some extra free arcs.

Consider a nonempty set $S$ of $s$ arrows connected by undirected
triangle adjacencies and closed under predecessors of the cheap
arcs. Let $a$ be the number of triangles entirely in $S$, and
$h$ the number with exactly two occurrences in $S$. The latter are
called outgoing. Their two occurrences in $S$ must be the cheap
ones. No row meets $S$ just once. Hence
$$
       3s=3a+2h,\qquad 3\mid h,\qquad a\ge 1.                    \tag{2}
$$
Indeed if $a=0$ the indicator of $S$ is in the kernel of $T_K$.
If $S$ is empty none of these data are needed.

On the $2s$ sites of $S$ take the connected components of the
induced fixed links, called patches. Their total number of exposed
link ends is $2h$. On the $v$ patches make two multigraphs.

* $\Gamma$ has one edge per mate in $S$.
* $E$ has one edge per outgoing triangle. Its two ends are the
  patches joined by going out along a fixed link, through the
  exterior mate of this triangle, and back along a fixed link.

The graph $\Gamma$ is connected by the connectivity of $S$.
An internal triangle gives a binary cycle in $\Gamma$. These
$a$ cycles are independent since the corresponding full rows of
$T_K$ vanish off $S$ and are independent. Thus
$$
                      v\le s-a+1=1+2h/3.                         \tag{3}
$$
Also $E$ is connected. Colour its components arbitrarily by bits.
Assign to each mate in $S$ the difference of its endpoint colours
and assign zero outside. Internal rows sum to zero. So do outgoing
rows because their two mates in $S$ give a walk between ends of
an $E$ edge. Invertibility and connectedness of $\Gamma$ force
all colours equal.

A loop of $\Gamma$ gives a mate entirely inside a known patch.
If a nonloop of $E$ has the same ends as an edge of $\Gamma$,
knowing its exterior mate identifies the two patches by their
exposed links. One can read a mate between them. In either case
we call this an activation. Conversely a loop of $E$ allows one
to read its exterior mate directly. The record of the indicated
endpoints is detailed below.

When $h=0$ there is just one patch. When $h=3$ and $\Gamma$ has
no loop, it contains a triangle by $a\ge1$, so (3) forces it to
use all three patches and every pair is represented. In particular
there is an activation at every nonloop of $E$.

### The extra pairing for involutive $Y$

If $Y^2=1$, use $M=Z^{-1}K$. It is an involution, since
$Y=(KZ)M(KZ)^{-1}$. Record its fixed points by a bitmap and
install their arrows. Add free arcs in both directions between
the two arrows starting at $i$ and $Mi$. Add fixed links
$O_i I_{Zi}$. For a set closed under the extra arcs these links
never cross its boundary. Include them when forming patches,
and use connectivity with the extra arcs allowed. The paired
mates run between the same two patches in reverse directions,
so $\Gamma$ is still connected.

Use only sets $S$ avoiding the installed fixed points. Then $s,a$
are both even. In fact the rows at $i,j=Mi$ for $i\ne j$ are
$$
           x_i+x_{Zj}+x_{Zi},\qquad x_j+x_{Zi}+x_{Zj}.
$$
Rows at fixed points just kill their own letter. After identifying
$x_i=x_j$ and killing the fixed letters, the remaining square
matrix, with one row per two-cycle, is invertible. A kernel vector
would lift to a kernel vector of the original matrix. Thus the
$a/2$ internal rows still give independent cycles on the
$s/2$ paired edges of $\Gamma$. This gives
$$
             2\mid s,\quad 2\mid a,\qquad v\le 1+(s-a)/2=1+h/3.                \tag{4}
$$
In particular now $h=6$ also gives activation at every nonloop
of $E$ if there is no loop of $\Gamma$. At $h=9$ at least one
activation still exists. Indeed the complement of a connected
loop-free graph on at most four vertices containing a triangle
is disconnected, whereas $E$ is connected. We keep (2) in
the original occurrence count. The two-cycle rows contribute
in pairs to $h$, but rows at fixed points can contribute singly.

## Recording nested patches

Here is the accounting used by both arguments. Fix a constant
$H$. Suppose the sets $S$ used for activations or for reading
exterior mates form a laminar family, meaning any two are nested
or disjoint, and satisfy $h\le H$. They may be chosen after seeing
$K$. The costs below are $O_H(n)$ bits. We never need to tell the
decoder which separated patches belong to the same $S$.

The patches themselves are laminar in the fixed graph and have
at most $2H$ exposed link ends each. Retain a separate node for
a patch repeated at successive nested sets if needed. There are
$O_H(n)$ nodes by (3) and the linear size of a laminar family
of distinct nonempty sets. In each patch contract its immediate
child patches and choose a spanning tree of the connected quotient,
with the fresh sites as the remaining vertices. Record the rooted
ordered tree and the type of each vertex, and recursively include
the description of a child there. Label the ends of the tree edges
by the constant-size ports of a fresh site or the enumerated exposed
links of a child. Pass the list of at most $2H$ exposed ends of the
patch to its parent, marking these ends at the appropriate quotient
vertices with their new indices. This takes linear total space
by the usual parenthesis code for trees. The expanded trees identify
all physical sites from just one starting site per maximal patch,
since every port determines a fixed link. Choose the first fresh
site in the expanded description as the start and give these starts
by a bitmap in name and site order, with descriptions in that order.

Keep a representative mate per occupied unordered pair of patches
of $S$, including loops. This takes boundedly many terminal labels
per patch. For each representative its two ends are either both
fresh in $S$ or both in one immediate child set, because the sets
are unions of whole mates. In the latter case choose the child's
representative for the corresponding patch pair. Each terminal is
therefore indicated at a fresh site or by referring to a terminal
of a direct child patch. Record these labels locally at quotient
vertices. No pointer has to name an arbitrary interior site of a
large child. The choice of representatives can be made from the
smallest sets upwards.

For a loop read mark its two terminals within one patch. For a
reverse activation mark each of its two exposed ends with the
local terminal to use when the exterior mate is known. The
exterior mate and its role specify exactly the two fixed links
of that occurrence, so no pairing of remote marks needs sending.
For an exterior mate read mark the two exposed ends in one patch.
In the uses below at most one reverse activation uses any given
exterior occurrence. The patch descriptions themselves, terminal
references and the extra marks all have linear total cost.

## Counting by sources

Start with the cheap arcs, including also the involution arcs
when using (4). Delete installed arrows and all their descendants.
Take a source strongly connected component of the remaining
digraph whenever it has $h\le6$ and admits an activation.
When using (4), allow $h\le9$ instead.

For a loop of $\Gamma$, install the representative immediately.
For a reverse activation insert the arc from the exterior mate
to the representative. This is a free instruction as just
described. If the exterior mate was installed, the component is
now reached. Otherwise it and the exterior mate merge in a
strongly connected component since the original cheap arcs
already went out to that mate. Repeat until no such source remains.

The sets used are laminar. Strongly connected components only
merge, or are deleted whole with all their descendants. An
exterior occurrence used for a merge becomes internal to the
merged component, so cannot be used again. Every component
remains connected under the original undirected adjacencies,
since each merge uses an existing outgoing triangle of the
source and all vertices on return paths. Each source is closed
under the original predecessors, including with the deletions
since no arc from a deleted arrow can enter the remainder.

One supplied arrow per final source now suffices. Give the two
subsets of arrow ends by bitmaps and the bijection by a permutation.
All known arrows propagate along the recorded free instructions.
The bound in (4) makes each remaining source use $h\ge12$ and
$a\ge2$, hence at least 14 triangles and 10 nonfixed arrows.
Triangles touching distinct sources are disjoint since each
such triangle has at least two occurrences in its own source.
This proves the stated factorial bound for involutive $Y$.

### The six outgoing triangles in the unpaired chart

Here we show that a remaining source with $h=6$ has $a\ge4$.
This also describes the two binary relations it leaves on
exterior occurrences. For $h\ge9$ already $a+h\ge10$, so this
finishes the general factorial bound.

There is no loop in $\Gamma$ and its underlying simple graph
is disjoint from the nonloops of $E$. Each such nonloop joins
points at $\Gamma$-distance two by the outgoing triangle.
There is an internal triangle $abc$ on three distinct patches
(here $a,b,c$ denote patch names, temporarily using $t$ for the
number of internal rows). By (3) there are at most five patches.
With just one extra patch the complement of $\Gamma$ cannot be
connected, since the extra patch must be joined to the triangle.
So there are exactly two more patches $d,e$.

Their sets of neighbours on $abc$ are disjoint, since each of
$a,b,c$ needs a neighbour in $E$. There cannot be an $E$ edge
$d e$ as it would require a common neighbour. Hence $d,e$ have
a common neighbour in $E$ on the triangle by connectivity. Their
two neighbour sets in $\Gamma$ on the triangle together have
size at most two. Neither is empty. For example, if $e$ has no
triangle neighbour, $e$ is joined to $d$ in $\Gamma$ and can
only see triangle neighbours of $d$ in $E$, so there is no
common neighbour in $E$.

Relabel so that $d$ is attached to $a$ and $e$ to $b$. Every
internal row is on $abc$. Their $t=s-4$ cycles span the full
cycle space since $v=5$. Consequently $ad,be$ are bridges of
multiplicity one and $de$ is absent. The six incidences of
$ad,be$ must all be in outgoing rows and no row can contain
both. In fact the four possible nonloops
of $E$ form the tree $b,d,c,e,a$ in that order, so all four
must occur. Each bridge is used at least twice on distinct
nonloops. There is no room for a repeated occurrence of a
bridge in a single row. Thus each outgoing row uses exactly
one bridge, and $E$ has no loops.

Let $k,l$ be the multiplicities of $dc,ec$ in $E$, both in
$\{1,2\}$. Those of $db,ea$ are $3-k,3-l$. The numbers of
occurrences on $ac,bc$ respectively are $t+k,t+l$, each a
multiple of three. Thus $k=l$, excluding $t=3$. In particular
$E$ has two doubled edges, one at each of $d,e$. The internal
rows force exactly the gradients of bits on the patches of
$\Gamma$, by the cycle space equality. The exterior letters
must be differences on $E$. Since the simple graph of $E$ is a
tree, this projects the six rows to two equalities, one per
doubled edge. They remain independent after identifying any
repeated exterior letters by full rank of the original rows.

If $t=1$ then $k=2$, and each of $ab,ac,bc$ occurs as one
mate. At patch $a$ there are two fixed links between the sites
of $ad,ac$, and each is also linked to the site of $ab$.
Parallel links between distinct sites in the original fixed
graph require a $Y$ or $Z$ transposition. The remaining ports
are their rungs $I_i O_i$, which cannot end at the same site.

If $t=2$ then $k=1$. There is one mate on each of $ac,bc$ and
two on $ab$. At $c$ the two sites are joined twice, so have
the same type $O$ or $I$. The sites of $ac,bc$ at $a,b$ are
therefore both of the opposite type, say type $L$. Each is
linked to both $ab$ sites in its patch by the two independent
internal rows, and once to its local bridge. Each needs two
neighbours of type $L$ and one of the other type. Since the
two $ab$ mates together have only two ends of type $L$, both
bridge sites at $a,b$ have type $L$. At patch $a$ the $ac$
and $ad$ sites therefore both require a rung to the single
opposite-type $ab$ site, again impossible. This proves $t\ge4$.

## Counting components across probability levels

Fix a fibre and take $K$ uniformly in it. For any of its actual
arrows $e$ and triangles $T$ use the information in bits
$$
       w_e=-\log\Pr(e),\qquad W_T=-\log\Pr(T).
$$
These are marginal probabilities in the fibre. Every triangle
has occurrence weights $W_T,W_T,w$ with $w\le W_T$, since the
two cheap arrows each determine the triangle. A query for the
triangle from any one occurrence costs at most
$1+W_T-w_e$ bits by a conditional prefix code on its list.
Mates paired by $M$ in (4) have equal weights.

Use the undirected adjacency of arrows in triangles, adding
the extra partner edges if using (4). Delete the weight-zero
arrows, already known. At any time keep the deleted set closed
under cheap propagation and the extra partner edges. At level
$u>0$ take the induced graph of remaining arrows with $w_e\ge u$.
Each component $S$ satisfies (2) since a predecessor has weight
at least that of its successor and cannot have been deleted.

Fix a constant $H\ge6$. If at any level such a component with
$h\le H$ has a loop of $E$ to a still present exterior mate,
choose the **largest** such level. The test changes only at
the finitely many arrow weights. Read that exterior mate from
the patch containing the two exposed ends. Delete it and all
its free descendants. These have weight strictly below $u$,
so the test is unchanged at and above $u$. Repeat, resolving
ties in any fixed way. The chosen levels never increase and
every recorded component survives intact at its own level.
Its patches are therefore laminar with the other recorded
patches and with those of all final level components. A set
may be used several times for these deletions, but at most
$H$ exterior occurrences are involved in that set.

On the final graph let $b_K(u)$ count its level components
satisfying either of these conditions.

1. $h>H$.
2. $h\le H$, $\Gamma$ has no loop, and some nonloop of $E$
   to a still present exterior mate is absent from $\Gamma$.

Then
$$
 \log|\mathcal F|\le O_H(n\log(2d))+
       \max_{\text{fibres}}\ \mathbb E
              \int_0^{\log n} b_K(u)\,du .                         \tag{5}
$$
For example, (3) excludes components with $h\le3$ from this
charge, and (4) excludes $h\le6$. In (4), $h=9$ is possible
only when $M$ has fixed points. The source argument needs
just one usable entrance, while (5) tests a particular entrance.
The strength of (5) over counting just the sources is that the
cost is proportional to the interval of unresolved probabilities.

### Choosing the queries

Start each connected component of the final graph with a
single mate supplied by a path. All its exterior mates are
deleted and known. The connected graph $E$ supplies paths
between the patches using fixed links and these known mates.
Thus the ends of any one mate are joined by such a path of
length $O(s+h)$, by using a simple patch path and simple paths
inside its successive patches. These costs sum to $O(n)$ over
the disjoint final components by (2). Record in site order the
starting sites and the path words in the bounded set of ports
and installed mate steps.

Give an adjacency edge $pq$ weight $\min(w_p,w_q)$ and choose
a maximum spanning tree of each final component. At every level
the induced tree forest has the same components as the level
graph, by Kruskal's algorithm. Without any activations, orienting
a tree from a supplied root and charging that root its weight
would give a total ideal cost
$$
             \sum_p w_p-\sum_{pq\text{ in tree}}\min(w_p,w_q).
$$
This is the integral of the number of level components, by
subtracting edge count from vertex count at every level.
Activations allow one to omit many of these charges.

After installing a starting mate, recurse on each untouched
tree branch. A branch $U$ has a designated entry $p v$, with
$p$ visited and $v$ inside. For every other tree edge $f z$
entering $U$ from outside maintain
$$
   w_f\le w_p,\qquad
   \text{all weights along the tree path }z\ldots v
                 \text{ inside }U\text{ are at least }w_f.         \tag{6}
$$
Initially there is no other entering tree edge.

If $w_v\le w_p$, query from $p$ at zero ideal cost. Otherwise
consider the levels $w_p<u\le w_v$. At each such level the
component of $v$ lies entirely in $U$, by (6) and the spanning
tree property. The entry is through a triangle whose two cheap
occurrences are in that component and whose exterior occurrence
is $p$. Partner edges never go uphill.

If at any such level $h\le H$ and there is a loop of $\Gamma$
or the $E$ edge of this entry has its pair represented in
$\Gamma$, activate a representative $r$ in that component
instead of querying from $p$. The required patch instructions
are available because $p$ has been visited. The path $v\ldots r$
has weights at least $u$. In all other cases install $v$ by
querying from $p$, paying ideal cost $w_v-w_p$ for an uphill
query. Every level of this paid interval is charged in $b_K$,
since the preliminary deletions left no active exterior loop
of $E$ at those levels.

In either case remove the one visited vertex ($r$ or $v$)
from $U$ and recurse on each resulting branch using this vertex
as designated parent. For each old boundary edge $f z$ the
path from $z$ to the new visited vertex has weights at least
$w_f$ by (6) and, for a changed root, the path $v\ldots r$.
This holds also for the old designated edge if it remains on
the boundary. Taking subpaths proves (6) in each new branch.

At a fixed level every paid interval crossing it visits a
vertex in a level component wholly in its untouched branch.
No later such interval can use that component because it
already contains a visited vertex. This proves the integral
bound with upper limit infinity. For the tail,
$$
 \mathbb E\int_{\log n}^{\infty} b_K(u)\,du
 \le \sum_i \mathbb E (w_{i\to Ki}-\log n)_+
 \le n\int_0^\infty 2^{-t}\,dt .
$$
The last inequality uses the at most $n$ possible targets
at each source.

### No order or tree to transmit

Record ordinary query instructions by the role at the visited
arrow and the role to install, with flags in source order.
Each arrow has boundedly many adjacencies. Include the conditional
prefix words. A reverse activation through a given exterior
occurrence can be used only once. Its two cheap neighbours
are connected already above the exterior weight, so at most
one tree edge to them from this occurrence can go uphill.
The activations use the laminar record above. Each activating
component contains the newly visited vertex and thus cannot
be chosen again by the recursion.

The decoder does the exterior loop reads and closes them
under free propagation first, then uses the paths for the
final component starts. Fire all remaining instructions when
their premises become available. A successful read remains
correct after further installations. The recursive order
proved above guarantees completion even though the record
does not have to specify it. Use a common fixed decoder
order for firing ordinary queries, write their prefix
words consecutively in that order, and consume every marked
query once, even if its target is installed already. All
other records have bounded alphabets and linear total length
with ordinary flags and tree parentheses. Thus the entire
code is prefix decodable. The mean length bounds the log size
of the fibre, and the number of fibres costs the initial
$O(n\log(2d))$ bits. This proves (5).

[Checks of the level accounting, branch changes and six outgoing triangles](verify_cubic_probability_levels.py)
