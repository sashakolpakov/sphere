# A lower bound from stellar subdivisions and arbitrary sphere insertions

For unlabelled, unoriented generalized triangulations of the three-sphere, counted by their original number \(N\) of tetrahedra,
\[
                       \lim_{N\to\infty}S_N^{1/N}>8.64198706 .
\]
The construction allows all sizes and all numbers of vertices in the balls inserted at the last step. Its starting data are lower counts for one-vertex spheres. The proof uses the [exact decomposition at embedded triangular rims](closed-sphere-cores-and-unrestricted-triangular-insertions.md) and the [rational arithmetic certificate](verify_unrestricted_child_sphere_rate.py). All flags order the four parameter corners of one tetrahedron. Forgetting a flag costs at most \(24N\), and the [connected-sum argument](../sphere-growth-alternatives.md) gives existence of the extended limit.

## Building cores with identifiable choices

Start from a one-vertex sphere of size \(n\) with old vertex \(o\). First, any original tetrahedron may be stellarly subdivided by coning its four faces to a new centre. Repeat independently in its four descendant tetrahedra, to a prescribed depth. Each subdivision adds three tetrahedra. Its six new internal faces correspond to the six parameter edges of its parent. The three edges or vertices of an old face may have identifications. Radial edges from a fresh centre to different parameter corners are physically distinct even when their endpoints agree. These operations take place inside the parameter tetrahedron and preserve the sphere after the old outside face pairings are reapplied.

Next put an ordered sequence of two-tetrahedron pillows on each original physical \(ooo\) face. Each pillow consists of two copies of the cone from a fresh centre over the parameter triangle, paired across the three side faces. At the two ends the old order transports the three formal corners. This is a relative ball replacement even on a folded triangle, by attaching the pillow to its bank in the parameter tetrahedron before taking the outside quotient. Each fresh centre \(v\) supplies three new internal faces of type \(voo\). Finally, on *each* face of type \(voo\) made in either step put an ordered sequence of pillows. A pillow inserted there has a fresh centre \(w\), one internal \(woo\) face on which this operation can be repeated, and two internal faces with distinct true vertices \(w,v,o\). These last two use different physical \(w\)-to-\(o\) edges. In a stellated cell of any depth, every new face with distinct vertices also has a unique rim, as its two radial edges uniquely select the two corners. A later operation keeps these physical edges distinct and every new rim includes fresh edges. No two distinct-vertex triangles in the resulting closed sphere have the same physical rim. It is therefore a core for the exact substitution theorem.

Here is an inverse on unflagged objects, accounting for the symmetry factor used below. Original edges survive and the only vertex incident to a loop is \(o\). Stellar and pillow operations introduce no loop. Strip the pillows before undoing stellar subdivisions. Every pendant pillow centre has corner degree two and the two incident tetrahedra carry the two cone charts. Erasing them composes the outside pairings using corresponding parameter corners; the two surviving radial side pairings suffice to recover this correspondence even when two bases coincide in the quotient. An ancestor pillow with a child on an internal face has gained incident corners and becomes removable only after its dependent pillows have been erased. Pillows on the same original site that are simultaneously removable are in an actual linear chain between its two banks. Record this chain and its attachments, retaining the physical pairing data, when contracting. The old vertex stays identifiable, and stellar centres always have degree at least four.

More explicitly, in a type-\(voo\) pillow the new centre has two distinct spokes to \(o\) at birth, and an edge to its parent \(v\). The centres of pillows higher in a single sequence all attach to that same parent. Different positions on a site are read from bank to bank after removing descendants. A child on the internal continuation face has the preceding centre as its parent. The first pillow on an \(ooo\) site and every other pillow in that sequence have three distinct spokes to \(o\) at birth. Descendant pillows introduce edges to their fresh centres, leaving these old spokes intact. Formally one may keep a record on each restored pairing as degree-two centres are stripped: the two outside records concatenate in the physical order of the banks, and records on the three side faces become decorations of the erased pillow. A degree-two centre cannot have a surviving insertion on one of those side faces. This reconstruction is independent of removal order: removals in disjoint sites commute, and adjacent removals in a single chain concatenate in the same order. Bank orders can be chosen after the parent is recovered using its flag.

With all pillows gone, a surviving nonold stellar centre has corner degree four exactly when its four immediate children are still tetrahedra: any subdivision in one of them increases its degree. Its tetrahedra restore one parameter tetrahedron with the inherited outside maps and the centre's four radial edges recover its four formal corners. Stripping leaves recovers the whole ordered hierarchy up to the symmetries of the original sphere. Two removable centres are in disjoint tetrahedron interiors of this hierarchy, so their contractions commute. These arguments also apply to original self-adjacencies. Automorphisms of a final core act exactly as automorphisms of its decorated source. Fixing an old tetrahedron with an order of its corners kills every automorphism of the decorated object: all faces, child slots and pairing charts are then named. Thus a decorated object of size \(N\) from a base of size \(n\) contributes \(24n/|\mathrm{Aut}|\) choices with an old flag and \(24N/|\mathrm{Aut}|\) with a final flag.

## The counting operator

Use \(z\) per tetrahedron and \(e=1+u\) per face with three distinct true vertices. Eventually \(u\) is the mass of an arbitrary flagged sphere slit on such a face. Let \(J\) count a sequence at a \(voo\) site, including its recursively decorated continuation faces. Let \(I\) count a sequence on an original \(ooo\) face. Order each sequence from its specified bank. Then
\[
 J=1+z^2 e^2 J^2,\qquad I=(1-z^2J^3)^{-1}.
\]
For each next stellar generation, use the four corner types \(oooo,ooob,oobc,abcd\), with different letters denoting distinct vertices. Write their multipliers as \(A,B,C,F\), initially all 1. Update all four simultaneously from the previous depth:
\[
\begin{aligned}
 A'&=1+z^3J^6 B^4, &
 B'&=1+z^3J^3e^3 C^3 B,\\
 C'&=1+z^3J e^5 F^2 C^2, &
 F'&=1+z^3e^6 F^4 .
\end{aligned}
\]
For example the six parameter edges of \(oobc\) give one internal face with a repeated \(o\) and five with three distinct vertices. Deleting one old corner at a time gives two children of type \(abcd\) and two of type \(oobc\). Each original sphere has \(2n\) physical faces and \(n\) original tetrahedra, so its weight factor is \(x^n\) with \(x=zAI^2\).

Let \(a_n\) count one-vertex spheres with a full flag. For any coefficientwise lower bounds \(a_n^{\rm lo}\), use
\[
 G(z,u)=\sum_{n=1}^{75}(a_n^{\rm lo}/n)\,x^n,
 \qquad P(z,u)=\frac{1+u}{2}\,\partial_u G(z,u).
\]
For the exact stock, a decorated core with \(r\) available faces contributes \(24 z^N e^r/|\mathrm{Aut}|\) to \(G\). Multiplying its derivative by \(e/2\) changes that coefficient to \(12r/|\mathrm{Aut}|\), exactly its number of flags whose first face has three distinct vertices. All coefficients are nonnegative, so replacing \(a_n\) by lower bounds preserves the inequality. The double of one tetrahedron (two tetrahedra) and the boundary of a 4-simplex are two additional cores with one flag orbit each. Every face qualifies. Their vertices carry no loops, distinguishing both from the preceding library. Thus the exact native operator \(\Psi\) satisfies
\[
            \Psi(z,u)\ \ge\ P(z,u)+z^2(1+u)^4+z^5(1+u)^{10}. \tag{1}
\]

## Certificate

The one-vertex coefficients through size seven are census flag counts. At sizes eight through ten use the unflagged census and subtract the [upper bounds on flags lost to symmetries](census-and-symmetry-lower-the-sphere-series-radius.md). The resulting one-vertex inputs are 399637690, 6134646108 and 93608206428, respectively. Above ten, the [one-vertex renewal and two-piece inequalities](supermultiplicativity-and-a-renewal-inequality-for-all-child-sizes.md) give two lower bounds on \(N a_N\): sum \(1728n a_n a_m\) over positive \(n+m=N-10\), or take any one term \(216(m+10)n a_n a_m\) with \(m\ge2\). The certificate uses the larger lower bound, rounds the result for \(a_N\) up to an integer, and truncates the stock at 75.

Take eight stellar generations and \(z=1/8.64198706\). The right side of (1) minus \(u\) is convex in \(u\ge0\) wherever finite. The certificate encloses its values at four rationals \(u=0.55235988+j(0.0000015)\), for \(j=-2,-1,1,2\). It uses the smaller Catalan root for \(J\), outward rational rounding and logarithmic derivatives of the four multipliers. The left pair has negative secant slope, the right pair positive. A secant extrapolated outside its defining interval bounds a convex function below. The two extrapolations cover the whole nonnegative line and give a uniform gap greater than \(2.98\cdot10^{-9}\). At points where the positive series diverges the inequality is immediate. Hence \(\Psi(z,u)>u\) for every finite \(u\ge0\).

For strictness in the stated rate, take a finite substock still exceeding \(u\) everywhere, as in the [finite-witness proof](closed-sphere-cores-and-unrestricted-triangular-insertions.md). Its polynomial inequality persists when \(z\) decreases slightly, by compactness on a bounded interval and one degree-two-or-higher term beyond that interval. Thus the sphere radius is strictly smaller than \(1/8.64198706\). The one-layer stock alone gives the separately checkable rate \(>8.52514922138\). Neither estimate proves divergence of the rate.
