# Reusing a cap across Euler readings

Fix a connected quartic dual graph with N vertices, with its physical
half-edges distinguished by its existing chart. An unoriented Euler
transition system chooses one of the three pairings of the four
half-edges at every vertex. Those choices decompose all edges into
circuits. If there is just one circuit, a directed starting edge fixes
its entire traversal. Therefore there are at most

    4N * 3^N

rooted directed Euler readings of this one core. Loops and parallel
edges do not change the argument. Choosing bounded local frames, lane
splits, signs, or refinement templates only multiplies this by exp(O(N)).
The 24N+9 registered Euler code is a deterministic transform of these
records and hence has no larger growth rate on a fixed input sphere.
The factor 3^N already appears in the older Euler inverse bounds; the
point here is its consequence for amortizing the geometric cap.

In particular a factorial family of readings cannot come from one core
with O(N) chambers. A family of F_N Euler-coded outputs uses at least
F_N/exp(O(N)) distinct underlying cores. If a larger capped triangulation
with T chambers is used to obtain more readings, the same estimate is
exp(O(T)), and its 96T+9 code also has linear size in T, not in a smaller
original port parameter.

For a family of cores with cardinality F, suppose its common completion
budget is A and each retained Euler record has its explicit O(N) chart.
The construction that uses one cap and k independent record charts has
size of order A+kN and at most F exp(CkN) choices. Quantitatively,

    (log F + C k N)/(A + b k N)
        <= max(log F/A, C/b)                         (A,b>0).

Thus this reuse does not improve the entropy rate beyond the original
core family and a constant. The known chart has a positive amount of
stock per retained station, so its k disjoint record copies really have
linear total size kN. This is a claim about that explicit construction,
not a universal lower bound for arbitrary sphere encodings.

Nor does retaining k readings merely as marks on the same fixed mesh
create independent uncoloured outputs. With a fixed finite role palette,
a common mesh with M cells admits only exp(O(M)) markings. Its set of
all Euler circuits is already determined by the core. To distinguish
R^k selected ordered lists solely by such marks requires
M=Omega(k log R); if R=exp(Theta(N)), this is Omega(kN).

A hypothetical nonlocal selector which stores many independently chosen
Euler readings more cheaply would need a new intrinsic registration
mechanism, beyond choosing local transitions on the shared core. Neither
the Euler identity nor reuse of its expensive filling supplies one.
This leaves open such new geometry; it closes the proposed improvement
from Euler multiplicity alone.
