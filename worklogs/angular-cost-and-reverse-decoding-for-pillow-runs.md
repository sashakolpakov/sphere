# Reading a pillow run in both directions

In a closed triangulation, a native 0→2 move takes two physical faces uvx and uvy on the same physical edge uv. Assume four distinct true corners. A move touches the preceding packet if at least one selected face has a bank in either tetrahedron born in the preceding move. Outside faces, repeated types and repeated physical bank use are allowed.

## Reverse reading

Given an unlabelled endpoint of size N, guess the final core among at most 6N physical edges. It has degree two. Undo its pillow. The local inverse exposes both restored faces, with at most four bank tetrahedra. Under the touching condition one of those tetrahedra belongs to the preceding packet, so its core is one of at most 24 edges there. Recursing after each deletion recovers a list of physical insertions. Thus an unmarked terminal triangulation has at most 6N·24^(k−1) reverse core lists for k>0. The removed packet and its two exterior joins identify the unordered pair of old cut faces and the old central edge. If an input counts orientations, which input face was first, or an ordering of corners, multiply by a constant per step. A labelled fixed seed introduces at most its automorphism factor. No face needs to survive permanently. More generally a dual walk of length l from a recovered bank to the previous packet can be described with two bits per step plus its encoded length.

## Forward angular code

Choose the first face from the preceding two tetrahedra and the centre from its three sides, a bounded choice. From that physical occurrence the other face is specified by a direction around the central edge and the shorter distance s in tetrahedron sectors. A self-delimiting binary code for s costs O(1+log(s+1)) bits.

At old degree d the daughter degrees are s+1 and d−s+1, where 1≤s≤d/2. Each of the four transverse physical edges gains two sectors, and the new core has degree two. Other degrees are unchanged. For the potential

    Φ(T) = sum over physical edges e of log(deg(e)),

the split contributes log((s+1)(d−s+1)/d) ≥ log(s+1)−log 2. The other contributions are nonnegative. Moreover 0≤Φ(T)≤6N since the degrees sum to 6N. The sum of log(s+1) over all k positive moves is therefore at most 6N+k log 2. The initial bank costs O(log N). All touching positive histories from one specified seed have an O(N)-bit forward code uniformly in the seed. Starting r further runs at arbitrary banks changes this to O(N+r log N).

The [quadratic row-copy chain](fresh-edge-row-copy-on-two-clique-sphere-seeds.md) has a good inverse, but no choice of branching policy within the positive touching rule can yield unbounded entropy per final tetrahedron. This is a restriction on that construction. The [coloured dipole argument](../positive-dipole-descendants.md) uses the analogous split potential. A named first bank suffices here without a cyclic-list search structure.

## Signed moves

If other moves intervene, let D be the sum of the positive parts of their potential decreases. Telescoping now gives

    sum over positive pillows of log(s+1) ≤ Φ(final)−Φ(initial)+k log 2+D.

This prices only the pillow partners. A code for the entire history must also price the other moves and all starting banks. A degree-two deletion fusing two long edges can release a logarithm for two tetrahedra removed. A large release supplies room in this accounting, not by itself distinguishable outputs. The [signed pocket transfer](signed-transfer-of-a-pocket-on-a-restored-lookup-edge.md) gives one such fusion and tracks the archive it leaves.

The [physical replay verifier](verify_physical_pillow_run_decoder.py) encodes the last core and the ordinal of each preceding core among the recovered bank edges. Its decoder starts from only an anonymous isomorphism signature and these integers; the stored prefix signatures are used to check the answers. In the 32-move run, 23 first banks were exterior faces of the preceding packet and 25 quartets repeated earlier types. Every reconstructed prefix matched.
