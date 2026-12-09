# Short returns give primitive meridians

Let a bipartite four-coloured crystallization represent an integral homology three-sphere. Write k for the common number of 01 and 23 cycles. Assume k>1. The standard Heegaard surface for the opposite pair 01|23 has genus k-1. Its two meridian families are the 01 and 23 circuits; they cross once at each native graph vertex. Removing any one disk from either family gives a complete meridian system. These facts also follow by thickening the two capped three-colour spheres used in the [opposite-cycle presentation](fixed-sheets-in-planar-chart-registration.md).

Use the k-by-k signed intersection matrix D of that presentation, with 01 columns and 23 rows. Its row and column sums vanish. Deleting any one row and any one column gives an integral presentation matrix for H_1. Thus every such minor has determinant +1 or -1. In particular D has rank k-1 over every prime field, with both kernels spanned by the all-ones vector.

## A curve meeting only two opposite cycles is primitive

Suppose a 01 curve alpha meets only the two 23 cycles r,t. Its signed column is a(e_r-e_t). It cannot be zero when k>1. Any square presentation minor retaining this column is divisible by a, so |a|=1.

Omit the meridian t from the complete 23 disk system. Reading alpha in the free fundamental group of that handlebody now gives a word in the single remaining letter x_r: intersections with t are not recorded, and alpha misses all the other disks. Its exponent sum is a=+1 or -1. The word therefore reduces to x_r or its inverse. It is a primitive element, rather than merely a primitive homology class.

Here the dual disk can also be obtained directly. Cut the opposite handlebody along all disks of this complete system except r. The result is a solid torus with paired disk spots on its boundary, and alpha is disjoint from those spots. On the capped boundary torus alpha has winding number +1 or -1 in the solid torus, so a meridian curve can be chosen to meet it once. Push that meridian curve off the finitely many disk spots in small collars disjoint from alpha; this preserves its single intersection and its meridional slope. Its spanning meridian disk survives when the spots are reglued. It is the required geometric dual disk. This argument gives existence, with no triangulation-cost estimate.

This is consistent with the general equivalence of algebraic and geometric primitivity for a simple handlebody-boundary curve; see [Cho--Koda--Lee, Lemma 3.1, citing Gordon](https://top.jbnu.ac.kr/CrossEditor/binary/files/000007/primitive_revision.pdf#page=4). The special two-cycle argument above does not require that general theorem.

## Every return of length at most three is primitive

Count a 01 cycle of 2ell native vertices as return length ell. A singleton intersection with some 23 cycle already provides a native dual disk.

For ell=1 the two vertices cannot belong to the same opposite cycle, since that would give a zero column. For ell=2, a nonzero column modulo two and a total of four intersections force a singleton row: the only partitions without a singleton are 4 or 2+2, both zero modulo two.

For ell=3, if no row is a singleton, the only possible intersection-count partitions are

    6, 4+2, 3+3, 2+2+2.

The all-even partitions again give a zero column modulo two. The remaining case is 3+3, which meets only two opposite cycles and is primitive by the preceding argument. The genus-zero case k=1 is excluded from these rank assertions and requires no destabilization.

Consequently the obstruction for a length-three return is not existence of a destabilizing disk. It is the cost of realizing that disk, changing the other meridians, and reconstructing the input with controlled ambiguity. In the 3+3 case the dual disk need not be one of the supplied native 23 disks. The three intersections with each of those disks cannot simply be treated as one geometric intersection. Nor does the existence of one primitive curve justify a uniform or linearly priced sequence of disk surgeries.

## Independent review

The upper-bound agent independently checked the cofactor argument and the spotted-solid-torus construction. Removing the omitted meridian from the word presentation is legitimate because the remaining k-1 disks form a complete system. Pushing the meridian off spots does not change its slope or its single intersection with alpha. The conclusion is geometric primitivity, with no bound yet on a native realization or on a sequence of these realizations.
