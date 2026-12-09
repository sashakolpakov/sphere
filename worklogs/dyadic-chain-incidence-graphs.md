# An intrinsic dyadic description of the counted incidence graphs

The [base–time readout](base-time-incidence-readout.md) admits a direct characterization without the original four-point data leaves. This describes the counted graphs, not a sphere realization.

Put B=2^h. Name the base vertices 0,…,B−1 and the time vertices by the integer cuts 1,…,B−1 between consecutive final runs. A time prefix u of length j specifies a dyadic interval I_u=[a,a+B/2^j] of final-run boundaries. At the same level let X be an aligned spatial block of 2^j consecutive bases. Regard an incidence (s,t) as a point of X×(a,a+B/2^j), excluding the temporal endpoints.

Call this rectangle a chain of load r if it has exactly r incidences, their time coordinates are all distinct, and listing them in increasing time order gives a nondecreasing sequence of base coordinates. Repeated base coordinates are allowed.

**Characterization.** The named bipartite graphs from all unrestricted complementary packet programs are exactly the simple graphs for which every level-j rectangle just defined is a chain of load h−j, for j=0,…,h. Their number is therefore exactly (h!)^(B/2).

## Necessity

At height j a spatial node X has one current run at each temporal prefix u of length j. It contains h−j uncut middle gaps. These are precisely the incidences in X whose eventual time cut lies strictly inside I_u: earlier cut times lie on the boundary of this interval or outside it.

The projection of the final chronology to this current increasing run preserves its order. The open intervals between the two data sides of its still-uncut gaps are pairwise disjoint and occur in spatial rank order. Each contains its assigned time cut. Those cuts are therefore distinct and increase with their base coordinates. This proves both assertions. At j=h there are no internal integer cuts and the load is zero.

## Sufficiency and boundary incidences

At j=0 each base has h distinct time neighbours. Sort them to obtain its initial list of h slots. Assume the children of a height-j spatial node have already been reconstructed. Fix a common time prefix v of length j−1, put r=h−j+1, and let t be the midpoint of I_v. Each child list is the chain in its rectangle and has r entries.

The two child rectangles together contain 2r incidences. Their parts strictly before and after t are the two parent rectangles at prefixes v0 and v1, each with r−1 incidences. Exactly two incidences therefore lie at t. Each child chain has distinct time coordinates and can contain at most one; hence each contains exactly one.

Let k and ell be their positions in the two old lists. The number of incidences before t is (k−1)+(ell−1)=r−1, so ell=r+1−k. These are complementary pivots. Delete the selected entries. The first output concatenates the two surviving prefixes and the second concatenates the suffixes. The parent chain condition makes each concatenation agree with time order: all bases in the left child precede those in the right child. Thus the outputs are exactly the prescribed parent chains. Induction reconstructs a unique valid program.

This also derives the column property: a time vertex at depth j−1 has one neighbour in every spatial block of size 2^(j−1), and degree B/2^(j−1). It is not an extra assumption.

## A common geometric target

There are B rectangles at each level, all of area B in the base–time grid. Each transition replaces two adjacent child rectangles by two stacked parent rectangles and consumes the two incidences on their common time cut. There are Bh/2 transitions in total. Within each live rectangle the remaining incidences already share an increasing order; independent arbitrary permutations within the rectangles are not part of the task.

A sphere construction must still perform these transitions with actual compatible rear interfaces. The chain property does not identify physical backing corners, provide a separating disk, or price simultaneous gluings. It replaces the old chronology by an exact spatial–temporal invariant for that construction. Complementary choices at spatial siblings, when needed for cyclic registration, remain an additional condition on the reconstructed pivots.

## Interior pivots retain the full asymptotic entropy

At every width r≥3 restrict the pivot to 2≤k≤r−1. The complementary right pivot r+1−k obeys the same restriction. Thus all four surviving old half-lists are nonempty. At widths two and one use a fixed legal choice (and its complementary spatial mate when required). There are still exactly

    ((h−2)!)^(B/2)

unrestricted programs, or ((h−2)!)^(B/4) with the complementary-spatial-sibling convention. Both retain logarithmic count Ω(Bh log h), also after the B!(B−1)! incidence-name loss.

In the rectangle characterization this simply says that, before each nonfinal cut, each child rectangle has at least one incidence on either side of its midpoint. It prevents the last candidate on a left old half-column or the first candidate on a right one from being a dummy outer guard. The two candidates belong to disjoint spatial base sets. This can remove empty-interval degeneracies from a proposed spatial coarsening move. It does not by itself prove that old archived cells avoid both boundary guards, or that later selective edge-collapse buffers leave future guard stars unchanged; those are additional geometric invariants to check.
