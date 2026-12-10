# A moving flag with a renewable supply of sphere-preserving partners

For every even $q\ge10$ and $r\ge0$, there are at least
$$
              \frac{(q/2-3)^r}{144\,[q+r(q-2)]}
$$
unmarked generalized sphere triangulations on $6[q+r(q-2)]$
tetrahedra. Each step uses the flagged cube and one of $q/2-3$ partners
in an off-diagonal attachment. The previous state, flag and chosen
partner are recovered from the last flagged cube and its three axes.
The inverse costs no factor per step.

## Changing the donor while preserving its marking

Let $U_q$ be the alternating cycle of $q$ embedded cubes. Cut its
central hexagons in ordered slots 0 and 3. Give the first port the
chart $(0,2,1)$ and the second the identity, in image notation. At
$q=6$ the cut exterior is a solid torus. Gluing it along this marking
to the cut exterior of the six-cube bipyramid seed gives first homology
$\mathbb Z$. Both cuts are orientable solid tori with the same complete
marked boundary triangulation. Their primitive meridians therefore
agree up to sign, and the marking extends to a homeomorphism. The
[native verifier](verify_moving_hexagon_flag.py) performs the two
recognitions and the marked gluing. The meridian argument is given
in the [relative plug theorem](marked-solid-torus-for-the-off-diagonal-splice.md).

Ordinary cube sums with a four-cube cycle extend either run between
the two ports by two cubes. Perform the sum at a cube other than the
ports. This replaces a ball relative to its entire boundary, including
its intersections with the two port hexagons. Thus the marked cut
exterior remains the same for every even $q\ge6$. This also treats
every eligible opposite-parity pair of a $U_q$ by lengthening its two
runs separately from the two runs of $U_6$. The cycle labels are
transported with the identity on axes.
[Cycle host and marked cut](quadratically-many-sphere-preserving-triangle-pairs.md)

It follows that $U_q$ can serve as donor for every host with the
specified marked cut, with the same three sphere-preserving phases as
the bipyramid donor. Use the phase $(1,2,0,0)$ throughout. Rank-1
and rank-2 vertices survive bijectively on the host side. The four
hexagon maps for this phase, viewed in matching boundary charts on
both sides, interchange the two mixed faces by inverse maps and give
involutions on each of the remaining two faces. Thus the same
edge and vertex incidence calculation applies with the summands
interchanged. In particular the six middle vertices of the donor
also survive injectively. Its four common edges have two splits
and two rejoins. Unmarked donor cubes stay embedded, and each orphan
has six distinct middle vertices since its entire middle hexagon
comes from an embedded host port. The poles are distinct. Starting
with an all-embedded host gives an all-embedded output.

## Replenishing the next flag

Start with $U_q$ flagged at its even cube 4, with its native axes.
Use $U_q$ with ports $(0,3)$ at every insertion. Flag surviving
donor cube 4 in the output. In the donor's long run all the pairs
$(4,t)$, $t=7,9,\ldots,q-1$, have opposite parity and are
non-neighbors. Their endpoints lie in the same cyclic interval after
the cut at 0 and 3. Thus their four shared sides stay together, the
other sides remain distinct, and their lower and upper germs retain
the original cut markings. This is the same interval argument as for
[simultaneous attachments](noncrossing-hexagon-batches-with-unmarked-inverse.md),
applied on the donor side. Thus these $q/2-3$ partners work with the
same fixed charts at every depth. The cube count rises by $q-2$ per
step.

For the inverse, give the output its rank order and mark the current
flag with its native axes. The rank-$03$ diagonals recover the cubes.
Starting at donor cube 4, follow intact square pairings of the known
donor template. Between consecutive surviving donor cubes all native
adjacencies persist. At donor cube 0 both types of upper adjacency
survive in its orphan. At donor cube 3 both types of lower adjacency
survive in the other orphan. Ports 0 and 3 are non-neighbors. These
square pairings therefore cover the whole cyclic dual adjacency of
$U_q$, so face propagation identifies every donor cube and its three
axes uniquely.

Remove the identified donor halves and restore the two missing host
half-cubes using the inverse fixed charts. For instance, for a restored
host lower square at the first slot, carry its axis to donor port 0,
cross that native donor square to its surviving donor neighbor, and
read the output square there to find the original host neighbor.
The upper slot is restored in the same way. The host halves in the
two orphan cubes locate both original slots. The old first slot is
the previous flag, with its axes recovered from the known orphan
registration. Iterating recovers every choice of $t$, including the
first in the known initial $U_q$. There are at most 24 rank assignments,
$q+r(q-2)$ final flag locations, and six orderings of its axes. This
gives the bound.

The verifier checks every length-three history for $q=10$ and $q=12$,
including marked compatibility at every insertion and the complete
backward recovery of the phase-independent partner word. For fixed
$q$ the bound is exponential. The guaranteed supply uses $q-2$ added
cubes for $q/2-3$ partner choices. Further growth requires options
retained across more than one generation of donors.
