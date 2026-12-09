# Physical checks of the newest-root directory

The [implementation](measure_time_ordered_directory.py) stores the full
tetrahedron face table. Every directory node has a particular physical
`p-h` edge, represented by a surviving tetrahedron corner pair. Its parent
is a particular `p-h-parent` triangle bank. Repeated true helper names
are never identified merely by name.

The initial sphere is `C4*C_(2n)`, with `8n` tetrahedra. A promotion
pillows the actual `ph` between its newest-root page and the chosen child
page. The promoted child gets the new `p-R-child` face on its old radial.
The two new `ph` edges each get their own `p-h-R` parent face. Every other
parent face retains its old tetrahedron occurrence, which locates its
correct daughter without copying any extra contact.

After both sites reach the root, a pillow on `pR` creates their marked
pair edge. The two actual new `pRx` banks, with spent endpoint `x`, give
the path `R_1—x—R_2` used for the next tree slit. Its new receipt is the
next root. The two old root directions become its assigned children.
The consumed directions are removed from the active directory. Thus,
with `P` promotion pillows, the exact final cell count is

    N = 14n + 2P.

## Checks and inverse

In native mode, every pillow is independently performed with Regina's
`zeroTwoMove`, selecting its ports by **physical triangle index**.
Every root slit is independently performed by the earlier native
occurrence-split routine. The resulting isomorphism signatures agree
after every move, and Regina recognizes every intermediate sphere.
The physical parent incidences and strictly increasing assigned parent
times are checked after every promotion. The final vertex count also
agrees with the actual fresh-vertex births.

All old tetrahedra remain. The fixed opposite `V` link table is literally
unchanged, so it retains the original site cycle. Each recorded pair
edge is recovered from an old tetrahedron occurrence and checked to
remain physically distinct from every other recorded pair edge. Its
two true source endpoints give the exact input permutation. This is a
marked-edge inverse: it does not claim that birth times or all data roles
are intrinsic without the usual finite-role accounting.

Native checks use three independently shuffled permutations of size
eight, each with shuffled query order. These checks cover every move
under all three policies below. The larger measurements still retain
the entire exact tetrahedral occurrence table; they omit repeated calls
to the native recognizer, not the geometry or physical edge identities.

## Three separate policies

* **Assigned:** follow only the stored parent chain.
* **Monotone:** find a shortest path through all actual directory
  contacts whose true-helper birth times strictly increase, then install
  that actual path as the parent chain before promotion.
* **Contact:** breadth-first search in the full actual `p` link, allowing
  nonmonotone contacts and spent or virgin source directions. Reject a
  path extension that repeats a true vertex name. Retain only one visited
  path per physical direction, so this is a heuristic for the constrained
  shortest-path problem. Use the assigned path if the search fails.

The contact policy can split a virgin source radial used internally. In
that case its active lookup is reassigned to one actual daughter; both
daughters have a newest-root parent face. New intermediate directory
directions are installed only when used. After promotion, the assigned
parents again increase in time. The four corners in every new
tetrahedron remain distinct, as required by the occurrence model.

This third policy is not the strict assigned-parent process in
[the origin-script bound](strict-newest-root-directories-and-origin-scripts.md).
It also does not change working poles: all routing here is in one `p`
link. It should not be conflated with a proposed full three-dimensional
face-path router.

The earlier [pair-path measurements](unrooted-pair-and-dense-batch-measurements.md)
use pure tree slits and a retained plane helper tree. Here promotions are
two-face pillows, and all tetrahedral cross-contacts remain available to
the latter two policies. The present sources are permutations between
two indexed halves; the earlier pair trials use uniform perfect
matchings. A comparison of their traffic constants would therefore need
the same inputs, query order, move costs, and inverse convention.

## Measurements

Each size uses seeds 0 and 1, a uniform permutation of the second bank,
and the first bank processed in order. The following are mean promotion
counts divided by the number of pairs. No asymptotic fit is made.

| Pairs n | Assigned | Monotone contacts | Nonmonotone contacts |
|---:|---:|---:|---:|
| 16 | 5.03125 | 5.03125 | 3.34375 |
| 32 | 6.125 | 6.109375 | 3.828125 |
| 64 | 7.0859375 | 7.0703125 | 4.859375 |
| 128 | 8.40625 | 8.390625 | 5.7734375 |
| 256 | 9.5703125 | 9.501953125 | 6.642578125 |

The retained contacts give a measurable saving here. These finite data
do not demonstrate a sublogarithmic promotion bound or a superexponential
sphere lower bound.

All thirty larger runs and nine native runs completed without a failed
invariant. The contact policy used no assigned-path fallback in these
trials. At size 256 its two actual spheres have 7,030 and 6,940
tetrahedra, against 8,512 and 8,456 for assigned routing on the same two
permutations.

The raw records are
[assigned](time-ordered-directory-assigned-measurements.json),
[monotone](time-ordered-directory-monotone-measurements.json), and
[contact](time-ordered-directory-contact-measurements.json).
The corresponding native checks are
[assigned](time-ordered-directory-native-checks.json),
[monotone](time-ordered-directory-monotone-native-checks.json), and
[contact](time-ordered-directory-contact-native-checks.json).

Example invocation in the repository's Regina environment:

```sh
PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python \
  worklogs/measure_time_ordered_directory.py --n 8 --seeds 3 \
  --native --order random --policy contact
```
