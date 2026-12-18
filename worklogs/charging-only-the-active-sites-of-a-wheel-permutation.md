# Charging only the active sites of a wheel permutation

In numerical coordinates for the flag mother Γ=A₄ ∗_{C₃} S₃, fix three black-to-white permutations u,v,w on n sites and an identity matching. The three fixed matchings form the anchor. Write W(p) for one positive word per cycle of p on the site letters Xᵢ, and write J(u,v,w) for the group with those three sets of relators. For a connected planar anchor its triviality is the peripheral normal-generation test. In the [wheel](eight-wheel-words-for-the-mother-group-sphere-count.md) these rows are B,AB,CB. Common right multiplication by s reassigns the black sites of the anchor relative to the identity.

Fix h≥2 sites I, and let p[I] denote first return to I. Suppose the restricted three-row anchor u[I],v[I],w[I] is planar componentwise. There is no degree bound on the original anchor. The number of distinct permutations s on I, extended by the identity off I, with J(us,vs,ws)=1 satisfies

    #{s} ≤ 48h S_{8h}.

The same bound holds under the weaker test J(us,vs,ws)/⟨⟨Xᵢ : i outside I⟩⟩=1, allowing a nontrivial original group. The budget counts the retained sites, irrespective of the intervening lengths of the returns. The construction recovers each s up to the indicated readings even when the restricted anchor has identical components.

## First returns and a fixed decoding chart

Since s preserves I and fixes its complement, the first return of ps is p[I]s. Erasing the letters outside I from W(ps) leaves exactly these cycle words on I and empty words. Thus the group on I is the displayed quotient. Put a=v[I]u[I]⁻¹ and c=w[I]u[I]⁻¹. Planarity of the restricted anchor is the planar rotation identity for a,c on each joint orbit, by normalizing u[I] and swapping shores. Choose a common full clock above the two prefixes on each orbit and concatenate the clocks in any fixed order. The [common-clock construction](three-positive-cycle-systems-from-complementary-packet-transports.md#exact-factorization-over-the-common-orbits) supplies them. This names the h sites once, independently of s.

With b=u[I]s the restricted rows are b,ab,cb. The [four-phase transfer](four-phases-on-one-fixed-quartet-anchor.md) gives a sphere on 8h tetrahedra for every successful b on this one numerical clock. It encodes b literally as a phase of its moving row, and u[I] recovers s. For h≥2 the fixed quartet rows have simultaneous centralizer precisely the h rotations by the [clock-centralizer proof](a-full-four-block-wreath-image-on-the-fixed-quartet-anchor.md#conjugacy-and-recovery). Restoring colour and shore names costs at most 48.

The construction also applies when the starting rows and I vary together. Collect the restricted triples, up to simultaneous conjugacy, for which the three-row anchor is planar and the positive presentation is trivial. If there are D distinct classes on h sites, then D ≤ 48h S_{8h}. Indeed for each class choose any common clock for its two relative permutations and number it in cyclic order. Its quartet code recovers the numbered triple. Distinct classes therefore occupy disjoint sets of codes. Recovering an order on unnamed sites requires enough of the other returns to distinguish it up to simultaneous conjugacy.

## When the first-return anchor is automatically planar

Assume the original three-row anchor is planar and each of the three triples involving the identity is planar. A site i is eligible for deletion if its black and white vertices belong to a common alternating circuit of two of u,v,w. Every subset Z of eligible sites can be deleted simultaneously while keeping the anchor planar componentwise. There is no assumption that any permutation fixes an eligible site.

Assign each site in Z one witnessing colour pair. In each alternating face of that pair put a chord joining the two ends of each assigned identity matching. Its chords are noncrossing. In the planar triple formed with the identity, the identity halfedges on a given alternating circuit are on the same side under the bipartite rotations. Keeping only the edges with both ends on this circuit gives a planar bouquet after contracting the boundary circle to a vertex on that side. Two chords with alternating ends would already have genus one on their four halfedges. Thus the chords can be inserted in the corresponding face of the original anchor. Different faces have disjoint interiors and different sites have disjoint endpoints.

Contract these added edges. At each resulting vertex the six old halfedges appear in a list of three colours followed by the reverse list, because the original rotations are opposite and the added edge entered in the same colour sector at both ends. Smooth each equal-colour pair using three nested noncrossing arcs. The resulting rotations are planar, including if smoothing splits a component. A colour circuit with no retained site drops out. Every surviving colour arrow follows its old permutation until reaching the first surviving site. This proves the assertion for the three independent first returns.

For a useful baseline take prefixes A,C≤L and let B₀⁻¹ lie on a shortest transposition path from A to C. Put (u,v,w)=(B₀,AB₀,CB₀). If ⟨A,C⟩ is transitive this baseline passes by the [two-system tree proof](planar-rotations-and-three-registration-counts-for-the-wheel.md#an-explicit-free-group-on-the-missing-registrations). Every site is eligible with the same witnessing pair v,w. The permutation v preserves each cycle of wv⁻¹=CA⁻¹, and these cycles are exactly the white sides of the alternating v,w circuits. Consequently any retained set I works. For disconnected ⟨A,C⟩, apply this argument componentwise: v preserves the cycles of CA⁻¹, so B₀=A⁻¹v also preserves the ⟨A,C⟩ orbits.

## Allowing the active supports to vary

For a fixed baseline with every site eligible suppose M successful right multipliers have support of size at most h, with 2≤h≤n. Extend each support deterministically to an h-set. Some h-set accounts for at least M/binom(n,h) multipliers, whence

    S_{8h} ≥ M / [48h binom(n,h)].

For multiple possible baselines divide also by their number, counting distinct baseline/multiplier pairs. For example if M=exp(Ω(h log h)) and n=O(h log h), locating the support costs only O(h log log h) in the logarithm. More generally [log M − log binom(n,h) − log(number of baselines)]/h unbounded suffices. Different routes through dormant sites yielding the same s count once.

The [permutation verifier](verify_active_wheel_sites.py) checks simultaneous deletions and compares the resulting groups with native quartet tables. For a genuine sphere with a disconnected anchor, the [component formula](disconnected-anchors-and-sparse-face-voltages.md) computes the exact free group after letters outside I are killed.
