# Paying for weighted owner cycles instead of all child transfers

Run the exact all-successor model on a permutation of n queries. For each
nonempty donor gate p-to-q, put an undirected edge pq in G with integer
weight w(pq) equal to the number of b children transferred there. The
vertices are query owners, before any true vertices are identified.
There are at most Lambda edges. They are different from the co-swept-card
adjacency graph: here vertices are owners and weights count whole lists.

For any forest F in G, realize its arrows with the two-cell far-owner merge
and realize all other arrows by individual two-cell child peels. Every
selected forest edge has different true endpoints when processed: earlier
true identifications have used only other edges of that same forest.
The local peel remains legal when its two owner corners have the same true
name, because their radial directions are different actual edges and its
new opposite edge still joins an owner to b. These are two realizations of
exactly the same abstract list transfer. Their native proofs and the
station-edge decoder are in [the merger note](spent-owner-far-frame-merges.md).

Consequently an actual sphere retaining the matching has size

    N <= C(n+Lambda) + 2 sum_{e outside F} w(e).

Choose a maximum-weight spanning forest. For each positive integer t let
G_t contain the edges of weight at least t, with all n vertices retained.
Write beta_1(G_t)=|E(G_t)|-n+c(G_t), where c includes isolated vertices.
Descending Kruskal selection restricts to a spanning forest of every G_t.
The layer-cake identities for integer weights therefore give the exact
residual cost

    R = sum_{e outside F} w(e)
      = sum_{t>=1} beta_1(G_t)
      = integral_0^infinity beta_1({e : w(e)>s}) ds.

This is a direct integral of the cycle rank of a finite graph filtration.
Contracting the chosen forest leaves its ordinary free cycle generators;
the integral counts how long those generators persist through the weight
thresholds. Its role is a proved accounting identity for native moves,
not a borrowed logarithmic potential or an assertion that cycle rank alone
determines an arbitrary three-manifold filling.

On the counted cap family Lambda=O(n), so N=O(n+R). Its logarithmic input
count is Omega(n log log n). A uniform R=o(n log log n) on an equally large
subfamily, or a suitable expectation bound followed by Markov selection,
would therefore prove the requested superexponential sphere count.
The preserved centre-to-station-edge decoder gives the matching even after
owner mergers. Forgetting its fixed finite mark palette and root costs
only exp(O(N)) times a polynomial factor; bounded subdivision and exact-size
pigeonholing have the already established linear and polynomial costs.

There is no bound of the required order on R yet. In particular the
threshold graph of weights at least two need not be a forest. The aligned
family already has cycles at this threshold. The separate quadratic atom
potential is a possible source of a bound, but the implication
R=O(sum of squared atom sizes) has not been proved.

There is also a local sufficient estimate that avoids computing the
maximum forest. In the degree-two input family every newborn owner has at
most two occupied incoming arrows. Keep only a heavier incoming arrow at
each vertex. The resulting graph is a forest: in an undirected cycle its
latest-born vertex would have two selected incoming edges. If d_1(q),d_2(q)
are the two incoming weights, taking a missing weight as zero, this gives

    R <= sum_q min(d_1(q),d_2(q)),
    N = O(n + sum_q min(d_1(q),d_2(q))).

The choice can be determined from the full abstract schedule. It does not
require merging every available distinct-owner arrow online. On the cap
family the two candidates are the immediately preceding rank and the
immediately preceding time query. Controlling the expectation of their
smaller occupied list would suffice; their statistical independence is not
assumed. A bound on one marginal list or on an unrelated atom moment does
not imply the required estimate for this minimum.

The native hybrid replay was independently rerun under both chronological
and maximum-weight forest choices. Its seventeen-query example performs
six true-owner merges and one child peel with equal true owner endpoints,
then completes all writes with 150 ordinary sectors. Physical paths,
station-edge matching records, unspent seed charts and the ambient spheres
are checked. This verifies the hybrid moves, not the missing family-wide
estimate on the cycle integral.

## Compressing the residual weighted cycles

The hybrid satisfies the physical hypotheses of the mixed-row turn
reconstruction, as checked independently by root and crossings from the
[completed hybrid archive proof](spent-owner-far-frame-merges.md#compressing-the-completed-hybrid-fork-archive).
Keep the O(n+Lambda) native, ordinary, chord and forest-merger cells fixed.
Each remaining peel has its owner corners red and V,b blue.

A forest merger identifies only its stipulated old V-owner directions and
identifies faces only inside its new private pillow. It never identifies
two old one-red V-owner-b triangles or two old physical Vb edges. Pinching
can therefore repeat a rim vertex but not a physical rim face. A folded
receiving-bank shortcut carries a nonempty target cohort through whole-owner
mergers and must open before completion. Each completed end rim is
edge-simple, and physical Vb multiplicity in a gate row is at most two.
A red loop has two different endpoint germs in its owner's sphere link.

The link-sphere rim graph has O(n+Lambda) wedges, fixed triangles and charged
ends. An uncharged leaf would repeat a rim edge in one wedge. Euler's
identity bounds the branching incidences, hence coherently matched bank
intervals, by O(n+Lambda), including red loops. The turn reconstruction
applies to the 2R active peel cells and gives

    N = O((n+Lambda) [1+log(2+R/(n+Lambda))]).

The updated material audit retains the two owner-corner roles when their
true names coincide. Root reran both seventeen-query policies and checked
completed rim-face injectivity, gate-core distinctness and blue multiplicity
alongside the native paths and records. The proof uses actual face
occurrences, not a count of different true names.

For the aligned family n=21h*2^h and log|F_n|=Omega(n log h).
R <= n*(log h)^C for any fixed C would now give N=O(n log log h), so
the logarithmic count per output tetrahedron grows at least on the order
of log h/log log h. More generally log(2+R/n)=o(log h) suffices.
No such family-wide estimate on R has yet been proved. A suitable
expectation bound under uniform construction choices would retain a
constant fraction of the counted family by Markov's inequality.
