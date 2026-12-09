# Even exact completion sets can overcharge a sphere code

This separates uniform branching from the information needed to encode
a matching. It does not obstruct nonuniform prediction, fixed templates
or the annotated return-cycle decoder.

On q named rows let c_0=c_2=id and let c_1 be one q-cycle. This connected
bipartite three-colour anchor is planar: its three bicoloured circuit
counts are q,1,1, giving Euler characteristic 2 for its orientable
surface. The identity moving matching D=id is spherical, since all
colour-0 return words are singleton generators.

So is every transposition D=(i j). All other generators are killed by
their singleton colour-0 returns. Multiplying c_1^{-1} by (i j) splits
its one cycle into two, with i and j in different cycles. After the
other letters have been killed, these two return relations read x_i=1
and x_j=1. Thus the full positive group is trivial, and the planar-anchor
sphere criterion applies.

Now expose any subset B of the identity matching and choose any
unexposed black row i. For every unused white label j, a sphere
completion exists: use the identity if j=i, and the transposition (i j)
otherwise. These choices retain every previously exposed identity pair.

Consequently even an exact oracle that discards every destination with
no spherical completion must retain all q-|B| unused partners at this
prefix. In every fixed or adaptive reveal order on D=id, its uniform
candidate cost is exactly

    sum_{k=0}^{q-1} log(q-k) = log(q!).

The same holds for the row-clock expectation of that cost. No stronger
topological rejection test can change it, since all these individual
trials have genuine sphere completions. The many alternative trials do
not assert that their arbitrary combinations complete to spheres.

The matching D=id itself has constant description once the anchor is
known, and the return-length certificate decodes it with no seeds.
Even the family containing only the identity and its transpositions has
just 1+binom(q,2) members. Uniform branching along one special path can
therefore be much larger than the logarithm of the whole accepted set.

For an exponential upper bound, the
[endpoint group](endpoint-potentials-for-sphere-completions.md) must be
combined with decoder-known nonuniform prediction, bounded witness
advice, or the [hybrid certificate](hybrid-sphere-matching-certificate.md),
unless one proves that suitably chosen universal representatives avoid
this issue. The counterexample is about all spherical matchings on this
raw anchor; it does not force the same bad code in every possible
representation of an uncoloured sphere.
