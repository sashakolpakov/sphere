# The subgroup cost of pairing the two signs of a height

Let the pinned height group be free on the ordered basis
\(a_1,\ldots,a_m\). At the base coset of \(H\le F_m\) record the endpoints
\(Ha_i\) and \(Ha_i^{-1}\) of the oriented basis letters. The order of
the height addresses must be recoverable in any triangulation application.

Let \(l\) be the number of basis loops at the root and \(q\) the number
of distinct endpoints away from the root. Then
\[
                  \operatorname{rank} H\ \ge\ 2m-l-q .
\]
This is the exact minimum for the prescribed equalities. A label with
a loop at the root uses one edge for its two signs. Every other label
uses two distinct edges, one pointing towards the root. The connected
star has \(2m-l\) edges and \(q+1\) vertices. Its cycle rank gives the
lower bound by inclusion into a graph. Conversely give one vertex to each
prescribed nonroot class and insert the named oriented edges. The only
consistency requirement is that both signs of a letter meet the root if
either does. The resulting graph has at most one incoming and one outgoing
edge of each label per vertex. Attach fresh tree edges recursively at missing
oriented incidences to complete to a Schreier graph of exactly this rank.

## A freely chosen sign registration

For \(\sigma\in S_m\) take
\[
              H_\sigma=\langle a_i a_{\sigma(i)}:1\le i\le m\rangle .
\]
Use one satellite \(s_i\) for the outgoing \(a_i\) and the incoming
\(a_{\sigma(i)}\). This star is folded and its free basis consists of
the displayed length-two loops. Thus \(H_\sigma a_i=H_\sigma a_j^{-1}\)
exactly when \(j=\sigma(i)\), with distinct endpoints for each sign.
There are \(m!\) conjugacy classes of these subgroups in the fixed
alphabet for \(m\ge2\). The root has unique degree \(2m\) inside the
finite core. An unbased label-preserving isomorphism therefore recovers
every satellite pair.

If the positive port of letter \(i\) has address \(i\) and the negative
port of \(j\) has address \(\mu(j)\), the observable matching is
\(i\mapsto\mu(\sigma(i))\). A counting lower bound only needs the
composites to have the required inventory.

The normal quotient of the base group is also exact. In
\(F_m/\langle\!\langle H_\sigma\rangle\!\rangle\) each successor
letter is the inverse of its predecessor. Eliminating around each cycle
gives a free product with one infinite cyclic factor per even cycle
and one order-two factor per odd cycle. In odd degree every full
\(\sigma\) gives exactly \(C_2\). Consequently \((m-1)!\) systems of
length-two words have the same order-two normal quotient. To apply the
degree-two sphere transfer one needs simultaneous native attaching
curves with these words, a bound on their total cost, and recoverable
registrations. The coset equalities by themselves do not supply the
attaching curves.

## A fixed three-generator mother and a linear-degree imprimitive action

Take odd \(m\ge3\). On \(\{0,1,\ldots,m\}\) let \(c=(1\,2\,\dots\,m)\)
and \(t=(0\,1)\). Extend any full \(d=\sigma\) on the positive indices
by fixing zero. Use right-to-left permutation composition. With
\(t_i=c^{i-1}tc^{1-i}\), set
\[
     a_i=(t_i d^{-1} t_i d)^{-1}=(0\ i\ \sigma^{-1}(i)).
\]
Then \(a_i(0)=i\) and \(a_i^{-1}(0)=\sigma^{-1}(i)\). Thus the action
reads \(\sigma\) from the coincidence of the two signs. The conjugates
of \(t\) by \(c\) are all the star transpositions, so these two fixed
generators already generate the natural symmetric group. Its centralizer
is trivial. Consequently the \((m-1)!\) inputs give that many
nonconjugate actions of the fixed free mother on three generators.

For an imprimitive action let \(z\) interchange a common pair of levels
and send the three generators to \((c,1),(t,1),(d,z)\) acting on
\(\{0,\ldots,m\}\times\{0,1\}\). The first two generate the full
symmetric factor and the third supplies the independent flip. The image
is exactly \(S_{m+1}\times C_2\), transitive with a system of size-two
blocks. The word \(a_i\) has even flip parity. Any equivalence
intertwining the first two generators fixes the numerical coordinates
and may only interchange the two levels. It therefore preserves \(d\).
The count is again \((m-1)!\) at degree \(2(m+1)\). All the words can
be evaluated with \(O(m)\) group operations using successive conjugation
of \(t_i\) by \(c\). A bound on this shared computation is distinct from
the cost of native attaching curves. The abstract height words act here as
permutations, and their length-two relations fix the chosen sheet when
read in the traversal order of the sign register.

There is an immediate native check. In the direct four-colour placement
\((I,c,t,d)\), the positive \(m\)-point component of \((I,c,d)\) has
cycle sum \(2+c(c^{-1}d)\), so planarity forces \(d=c\). In the doubled
placement the positive \(2m\)-point component has two cycles of \((c,1)\),
one cycle of \((d,z)\) since \(m\) is odd, and at most \(m\) cycles
of \((c^{-1}d,z)\) since it flips levels. Its genus is at least
\((m-1)/2\). Thus none of these doubled actions passes that direct native
placement. An application has to realize the length-two equations in a
different native chart.

[Native height table](a-hidden-full-root-with-one-height-per-clock-cycle.md) ·
[Existing simultaneous band relations](folded-chords-in-the-mixed-height-banks.md)

## Counting finite records in the cycle-and-matching model

For each coset \(s\) take an oriented numerical \(m\)-cycle. Connect
position \(i\) in the \(s\)-cycle to position \(\mu(i)\) in the
\(sa_i\)-cycle. The edges are distinguished only by clock or transverse
role and orientation. Consider a connected finite subgraph of size \(L\)
(edges plus vertices), with any fixed finite palette of marks. Contract
each visited clock in the ambient graph to a point and keep each transverse
edge used by the subgraph. Let \(r\) be the cycle rank of the resulting
connected multigraph. Parallel edges and loops are counted. Uniformly
over all \(H,m,\mu\), the number of isomorphism classes of such records
with these parameters is at most
\[
                             C^L (2r-1)!! .
\]
Here the empty pairing has count one. Indeed take a tree of the projected
multigraph and cut the \(r\) other transverse edges at their midpoints.
After restoring the whole clock at every visited vertex, the result is
a tree of cycles with marked half-edges. Every component of the actual
cut record is therefore planar, including when several disconnected
arcs were retained on one clock. Root and order its components for
encoding. Their plane maps, roots, directions, colours and endpoint
stubs have exponential inventory in the total size. The deleted edges
are recovered by a pairing of the \(2r\) stubs. The projected graph is
a subgraph of the Schreier graph, so \(r\le\operatorname{rank} H\).
For the universal cover this gives \(C^L\) for all ordinary path
records. A finite number of local roles per site and edges represented
by paths of uniformly bounded length obey the same estimate using the
enlarged path support: once that support is encoded, bounded degree
leaves a constant number of local choices per site. This assertion uses
the ordered clock only through its retained edges. High-valence material
vertex links can supply additional data.

[Permutation verifier](verify_signed_height_cosets.py)
