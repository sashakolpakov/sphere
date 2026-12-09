# Readout paths with a total incidence budget

A clock readout need not have a uniformly bounded number of choices at every material station. What matters is the total logarithmic ambiguity, including the cost of specifying the stations. This can avoid an unnecessary bounded-valence requirement in the native construction.

Let a finite incidence graph have O(N) vertices and edges. It may be the cell-flag graph of an N-tetrahedron triangulation, or its vertex-edge incidence graph with separate occurrences retained for loops and multiple edges. Mark endpoints and local roles with a fixed palette. Suppose a family of bounded-length readout paths visits any vertex at most R times in total, where R is fixed. There are at most exp(O_R(N)) such marked path systems, including all choices of the paths and their endpoint associations. Distinct paths are not assigned arbitrary global names: they are identified by their marked starting occurrences, and a bounded number starting at the same occurrence have finite local roles.

To encode a system, give every incidence germ its usage multiplicity, from zero through R, and its bounded collection of local roles. This costs exp(O_R(N)). At each vertex at most 2R used germs need to be joined into path passages or terminated; their possible local continuations have a fixed finite bound. Following these continuations recovers the paths and their endpoint associations. This also allows a fixed number of branch roles at a vertex. An unused high-degree vertex costs only its incidence markings. A repeatedly visited shared pole with unbounded congestion is outside this statement unless its continuations are supplied by separate bounded physical port charts.

For a sequential readout on a given set of distinct private stations, the simpler bound

    product_v (1+degree(v))^R <= exp(R sum_v degree(v))

gives the same conclusion. In a tetrahedron table the sum of vertex-corner incidences is 4N and the sum of edge occurrences is 6N. One can select the relevant vertices and occurrences with finite marks at exponential cost. A high degree at an individual private station is therefore harmless if that station is used only a bounded number of times. Merely knowing that each path has bounded length is insufficient: arbitrarily many paths routed through one unrecorded global hub can still encode a factorial permutation.

## Consequence for the native clock inverse

The [pending merge-forest inverse](pending-cohort-pairing-by-merge-forests.md) pairs actual pending AC bridge halves with exponential ambiguity. To connect a selected parent or query report to such a half, it is enough to exhibit bounded-congestion material paths with finite endpoint roles. A uniform bound on the valence of every spent station is unnecessary.

For example, an actual cap-to-retired-station route followed by station-to-H and H-to-AC incidences can be priced this way if each private station and H occurrence belongs to only boundedly many reports. Similarly a marked query edge ending at an actual w daughter can choose an appropriate w-H incidence and its AC page using the total star budget. The hypothesis still requires that the correct incidences exist on that SAME daughter after the query and persist to the output. A name shared by two station daughters does not satisfy it. Source poles such as A,C,U,B cannot replace the private incidence routes without their own recorded continuation charts.

Combining an exponential path-system code, exponential pending-pairing code, and the causal clock replay still gives an exp(O(N)) fibre. With q>=c n selected clocks and input count h^q exp(-O(n)), a realization of size N=O(n a(h)) would therefore retain

    log(number of outputs) >= q log h - O(n a(h)).

Thus a(h)=o(log h) suffices, provided all the geometric hypotheses hold. This is a relaxation of the readout budget, not an assertion that the current binding attachment has those incidences.
