# Measured return bands of a red–blue filling

A row is the parameter three-ball formed by the join of a red edge and a blue interval I. Open circular rows at their specified stations. Give red corners height one and blue corners height zero, extending affinely. At height one half the two red barycentric coordinates sum to one half, as do the two blue coordinates. Normalizing each pair independently identifies this level with the rectangle [0,1] × I. Each one-red bank facet pairing induces a map between subintervals of its vertical ends. The height descends on every colour-preserving union. The return calculation uses only the parameter charts if exterior heights are unspecified.

Give each interval a positive finite transverse length. Pair finitely many open bank subintervals by translations or reflections, with disjoint domains on each port. A paired seam e has width w_e. The unpaired bank intervals form the exposed ports E. Native charts admit this metric by assigning any positive real length to each physical blue edge and using that length on all its occurrences. The flow statement allows arbitrary consistent real seam widths.

## Exit transport

From x in E cross the rectangle at constant blue coordinate. At a paired bank cross into its mate using the specified isometry. Stop at the next exposed port. Retain both travel orientations separately, including at reversed matches. Set aside all trajectories hitting a bank endpoint, a countable union of null sets. Assume almost every directed crossing reaches an exposed port when followed backwards. By reversal the corresponding forward condition holds too. In the native archive, inside a physical blue edge this walk follows successive tetrahedral sectors in its actual circular link and reaches its retained fixed sector.

An entry x together with j from 1 to its exit time τ(x) identifies almost every oriented rectangle crossing exactly once. To recover x and j, run backwards until the first exposed port. On each fixed finite itinerary this correspondence is a composition of isometries on its domain. Reversing the path gives a measure-preserving first-exit involution of E, defined almost everywhere. For any nonnegative measurable row densities ψ_i and seam densities φ_e transported to their mates, summing over the itinerary domains gives

    ∫_E Σ_visits ψ_i(x_i) dx = 2 Σ_i ∫_{I_i} ψ_i,
    ∫_E Σ_crossings φ_e(x_e) dx = 2 Σ_e ∫_e φ_e.

The factor two counts the two directions of travel. Nonnegative summation permits countably many finite itineraries. In particular the integral of τ is twice the sum of the row lengths.

There are finitely many maximal constant-itinerary entry intervals under these hypotheses. Every finite itinerary has an open parameter domain away from its endpoints. A boundary of one such domain is either an exterior port endpoint or maps, at a first finite step, to a bank junction. At that step specify the particular incoming endpoint germ, including its side. Its backwards continuation up to the first exposed port or a previous junction is unique. By the first-junction condition a germ therefore accounts for at most one such incoming break, independently of the number of preceding row visits. There are finitely many bank endpoint germs. A remaining complementary open interval cannot consist of nonexiting inputs, by the measure assumption. The resulting strips of trajectories, grouped by itinerary, can have large integer heights. The sum of inlet width times height is twice the total row width.

## A measured drop for erasing seams

Keep the band and all exit paths, marking a set S of seams as unresolved. An elementary erasure removes one seam from S and thus removes its letter from the unresolved itinerary on every trajectory through it. With a fixed scale a>0 set

    P_a(S) = (1/2) ∫_E Σ_{crossings e in S} log(1+w_e/a)/w_e dx.

Seam flux gives P_a(S)=Σ_{e in S} log(1+w_e/a). Erasing an entire seam of width w decreases this integral by exactly log(1+w/a), even when an itinerary crosses it repeatedly. Choosing density one gives a drop of w. The logarithmic density is chosen to compare with the separate material scale bound. Simultaneously rescaling the widths and a leaves P_a unchanged.

Subdividing a seam of width w=u+v into two newly designated seams with unchanged exit map instead increases the log potential by exactly

    log(1+uv/[a(a+w)]).

The increase at a midpoint cut of a very wide interval is unbounded. An exit-equivalent operation that erases one seam and splits other seams must price those splits.

## Relative geometry and its lattice cost

To realize one erasure by joining two current parameter balls, the two closed cone-on-interval faces must be embedded disks in their respective boundaries, with the specified identification. Joining these balls realizes the same measured band union with the seam internal. The three-dimensional disk lies on the one-red bank and intersects the halfway level in the specified interval. A forest of matches between independent row pieces allows this attachment inductively. Attaching each new parameter ball along its disk preserves the embedding of every previous row. Other face and corner identifications are deferred. Coning the resulting parameter boundaries and restoring their maps recovers the original sphere relative to the exterior and therefore keeps its owner records.

With real widths this is a PL gluing at the specified endpoints. In the native unit lattice, erasing a seam of d complete paired triangles internalizes 2d old boundary faces. Reconing the completed forest uses precisely 2b+z+2Σ_{e outside F}d_e tetrahedra, where b counts row pieces, z counts original exterior bank triangles, and d_e counts full triangles on one side of a run. A breakpoint in the interior of an old physical blue edge can instead require subdividing its entire incident link. In particular the ordinary stellar insertion in that edge divides every incident tetrahedral occurrence; its cost is independent of how close the breakpoint is to the endpoint. The cap and remaining seam measures are worked out separately in the [measured forest and material scale proof](independent-measured-interface-resolution.md).

In the [repeated two-sector replacement](recursive-shortening-of-native-fan-turns.md), a shortcut can retain the sum of its two constituent widths as its inherited metric label. The demonstrated contraction is in the number of current material sectors, assigning one unit to the shortcut. The real exit and drop formulas above are exact for the specified measured bands; the mesh bound uses the separately certified relative balls and unit-sector estimates. Bounding the residual interfaces or routing costs for an entropy-rich native family remains necessary.

The dependence on the marked vertical boundary can be arbitrarily large even for balls. Take the join of a red path of m edges and one unit blue edge. It consists of m successive unit rows. For every m the entry-to-exit map consists of the same two unit intervals paired by the identity, and the entrance metric is unchanged. Its marked three-ball boundary nevertheless has 2m+2 triangles: the two cones over the red path contribute 2m and the two cones over the blue edge contribute two. Any tetrahedral extension fixing those triangles uses at least (2m+2)/4 cells, since one tetrahedron supplies at most four boundary faces. The missing cost in this family is the length of the protected sides along the trajectory. This example is a relative-ball statement; a permitted retriangulation that also moves those sides has a different boundary condition.

For a whole lattice tower P_s*I_d, both long red sides and both transverse ends occur. Its fixed boundary has exactly 2s+2d triangles. The flux identity controls the width-times-height sum, while reconing also involves the unweighted sum of the heights s. Finitely many inlet endpoint germs give finitely many towers and do not bound this latter sum independently of their heights. Erasing a label of a seam on a cycle has the measured meaning above even where the associated parameter ball attachment has not been justified.
