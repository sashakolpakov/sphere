# Collapse a guarded source into its archive at birth

Use one two-edge retired packet a--s--b, with guards a,b and source
s. Both coarse edges have retiring class one. Write A for the active
pole, U for the working hub, V for the retired hub and T for the fresh
archive. This is the ordinary guarded initializer, before bin pooling.

The source spoke T-s has four incident cells, with physical left/right
copies distinguished:

    L0 = A U T s,  L1 = A T V s,
    R0 = A U T s,  R1 = A T V s.

The left and right A-T directions are distinct. U-s has degree two,
with cells L0,R0 joined on their U T s and A U s faces. Their opposite
edges are precisely those distinct A-T directions. A legal 2-to-0 at
U-s removes these two cells, identifies the A-T directions and pairs
the A U T bank faces. It merges no true vertices.

Now T-s has degree two, with cells L1,R1. Its parameter link is the
two-edge circle on A,V. Ordinary contraction of T-s removes L1,R1,
identifies T with s, and pairs each remaining A V T face with its
A V s mate. The net change is minus four cells. The direct native
degree-four T-s contraction also succeeds; the factorization gives
the explicit local repair and external maps.

No removed cell contains B. All passive A B a s and A B s b cells,
and all their face maps, remain literal. The source is still the same
corner occurrence in the ordered passive A-B link; its true vertex
is now T. Later allowed archive/bin identifications can be decoded
by equality of these source-corner names. Separate true vertices
are unnecessary for keeping the source index.

Working-edge caps have guard tips, not s, so none is removed. The
working radial A-U loses exactly its two L0,R0 incidences. The paired
A U T faces splice the two packet guard rows along their archive
bank. The T-s red-core row has been removed before later radial
subdivisions; its long Type-II history is never created. This does
not remove the archive/fine rows on the two packet guards.

Identifying T with its already retired source introduces no source
into a surviving virgin interval or a guard wall tip. It also does
not identify T with a live working vertex. The later local owner
page therefore still has distinct archive, old working and fresh
live tips. A repeated-initialization proof must retain these actual
pages and the private A-T direction pairs; endpoint names alone
are insufficient.

The native probe is probe_early_guarded_source_spoke_collapse.py.
For classes 0,1,1,0 and lengths 3,1,1,4, hasCollapseEdge holds for
the degree-four source spoke, giving a valid sphere with 53 -> 49
tetrahedra. Every passive index cell and all 36 of their face maps
are untouched. The two-step replay has has20 at U-s and then
hasCollapseEdge at the degree-two T-s, with the same size and true
source/archive equality.

This is a birth-chart lemma, not a claim about arbitrary late source
spokes. After pooling, a bin endpoint can also occur as an opposite
blue cohort corner. The early move avoids that alias issue. It also
does not yet supply a cheap forest for all remaining guard/fine rows.
