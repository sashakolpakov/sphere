# Reading loop partners from a single blue plane map

In the [perfect arc matching model](perfect-arc-matchings-on-one-plane-map-for-the-sphere-count.md) there are at most
\[
                       \exp(O(s))\,(2h-1)!!
\]
rooted records with \(s\) arcs, planar connected red and blue maps, and at most \(h\) matched pairs containing no red loop. The estimate includes all red substrates and all choices of root positions. Use \((-1)!!=1\). In particular the whole loop-to-arc factorial pool has an exponential upper bound after the blue planarity test, even when the substrate and its face partitions vary. The bound also applies to loops separating other red arcs at their common site. The normal-generation assumption is unnecessary for this estimate.

## The end correspondence

Write \(J=P\sigma B\) as in the perfect matching model. Index the red directed arc \(i\) by its terminal port, so it goes from \([P^{-1}i]\) to \([i]\). Index the blue arc \(i\) by its initial port, so it goes from \([i]\) to \([Bi]\). Write \(I_i,O_i\) for its incoming and outgoing red ends, and \(I_i^b,O_i^b\) for the blue ends. In the red map the local cyclic order is the concatenation of
\[
                            I_k,\quad O_{Pk}
\]
over the ports \(k\) of the site in \(\sigma^{-1}\)-order. The two directed successors of red arc \(k\) are indeed \(Pk\) and \(P\sigma k\). In the blue map, incoming at port \(k\) is the end of blue arc \(B^{-1}k\), and outgoing there is the beginning of arc \(k\). Thus the blue rotation in the same cyclic direction consists of
\[
                     O^b_k,\quad I^b_{B^{-1}\sigma^{-1}k}
\]
over \(k\) in the same order, allowing a cyclic shift at each vertex. Under \(J=P\sigma B\) the two orders agree under the end correspondence
\[
                   O^b_i\longleftrightarrow I_i,\qquad
                   I^b_i\longleftrightarrow O_{Ji}.
\]
This is an identity for every perfect matching, before any use of its loop partners.

Choose a loop \(l\) in a matched pair \(\{a,l\}\), taking just one if both are loops. The blue arcs form an oriented path
\[
                      [a]\ \xrightarrow{a}\ [l]\ \xrightarrow{l}\ [P^{-1}a].
\]
Indeed \(Ba=\sigma^{-1}P^{-1}l\) has the site \([P^{-1}l]=[l]\), and \(Bl=\sigma^{-1}P^{-1}a\). Its intermediate blue ends \(I_a^b,O_l^b\) correspond to the two red ends \(O_l,I_l\) of this very loop.

Around any site the end pairs of the chosen red loops are noncrossing. Excise a small open disk at that site in the red sphere. The loop interiors are disjoint arcs in the complementary disk joining the split boundary ends, also when some loops separate nonempty sectors. By the cyclic end correspondence, the intermediate blue ends therefore form a noncrossing partial matching.

## A decoding that retains the original sites

Encode a rooted directed blue plane map on \(s\) arcs. Flag the intermediate ends and give their noncrossing matching separately in each cyclic vertex order. The blue map has an \(O(s)\)-bit code by the usual plane spanning tree and the noncrossing pairing of its remaining ends. The endpoint flags use \(2s\) bits. On \(2k\) flagged ends there are at most \(\operatorname{Cat}_k\) matchings. Summing \(k\) across all vertices again costs \(O(s)\) bits.

For a paired incoming and outgoing blue end, their parent arcs \(a,l\) are mates in \(J\). Each blue arc belongs to at most one such pair. Supply an arbitrary perfect matching of the remaining blue arcs to finish \(J\); at most \(2h\) arcs remain. Reading the displayed end correspondence now reconstructs both ends of each named red arc and the cyclic order at every red site. Equivalently, the intermediate ends reconstruct the chosen red loop, and the terminal ends of its two-arc path reconstruct its red mate in reverse. When a loop separates other ends, the abstract decoding still keeps every residual end at its original site. It never has to reconnect a vertex through a smoothing chord.

A fixed named red template costs at most \(s\) choices for an isomorphism from the recovered one, because the port pair \(P,\sigma\) is transitive and one port image determines the map. This is absorbed by the exponential factor. For \(h=O(s/\log(2+s))\) the resulting count is still exponential. A superexponential lower bound using the full pool therefore needs inputs for which the number of pairs without a red loop has \(h\log(2+h)/s\) unbounded.

The [checker](verify_noncrossing_loop_partners.py) takes one representative of each \(\sigma\) cycle type and exhausts the compatible \(P,J\) through six arcs when every pair contains a red loop. It checks noncrossing in blue coordinates and reconstructs \(J\) and every ordered red star. All 4,224 records passed; 2,736 include a loop paired to another loop.
