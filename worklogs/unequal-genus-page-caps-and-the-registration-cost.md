# Unequal-genus page caps with a paid tube chart

The cyclic fan construction does not require equal page genera merely to
admit a sphere completion. Equal genus is required for the particular
completion by products. A different completion uses standard local tubes
in a disk book. This separates the genus issue from the remaining cost of
putting the marked matching surfaces into the cap charts.

## Product closure and its slope

Let F_i be connected oriented surfaces with one boundary, with their
boundary circles identified in the specified cyclic order. After the tips
of the cyclic suspensions are removed, a row has a product F_i times an
interval. The link of the intervening tip is the double-ended surface
F_(i-1) union_boundary F_i, of genus g_(i-1)+g_i.

If all g_i are equal, actual boundary-parametrized products between the
successive pages give a mapping torus. Its open-book filling kills the
TIME circle on the boundary torus; the page-boundary circle runs along
the binding. All boundary twists in the registered products enter the
total monodromy. A known S3 open-book monodromy therefore certifies this
completion. Identifying only the abstract page genera does not specify
these products or their cost.

If g_(i-1) differs from g_i, the two pages cannot be the ends of a
product. A Hopf stabilization changes the page AND composes the
monodromy with a twist through the new band. Applied to an entire open
book this preserves the ambient manifold. It does not, by itself,
certify inserting a genus-changing interface at one angular time.
[Etnyre, Definition 2.19 and Corollary 2.21](https://etnyre.math.gatech.edu/preprints/papers/oblec.pdf#page=8).

For abstract page normalization, put G=max_i g_i and replace small disk
patches disjoint from the matching by G-g_i standard punctured tori in
F_i. The extra surface cost is O(sum_i(G-g_i)); the old matching and
the entire original boundary remain literal. Equivalently, as an
abstract one-boundary surface this is a boundary sum with that many
punctured tori. Two ordinary Hopf stabilizations give
one genus increment while returning to one boundary component: the
first splits the boundary and the second joins the two new components.
The interior patch replacement by itself makes no open-book claim.
Using Hopf stabilization as a sphere certificate still requires the
corresponding global monodromy changes. Neither operation removes the
registered-product obligation.

## A sphere closure for every genus profile

Fix r>=3 disk pages D_i about one unknot K in S3. Their interiors are
disjoint and each consecutive gap is a ball. In the interior of each
D_i choose g_i disjoint small disks, with pairwise disjoint ball
neighbourhoods over all pages. Replace each such disk by the standard
once-punctured-torus stabilization of a properly embedded disk in a
ball, fixing its boundary.

Here the local model is explicit. Start with an equatorial disk in a
ball. Add a surface tube along a boundary-parallel arc in one half-ball.
One complementary half gains a 1-handle; the other is a ball with a
boundary-parallel arc drilled out. Both are solid tori. The new surface
is a punctured torus with the old boundary, and the ambient ball has not
changed. Distinct replacements have disjoint supports.

The resulting surfaces F_i^std have genus g_i, common boundary K and
disjoint interiors. The gap between F_i^std and F_(i+1)^std is a
handlebody of genus g_i+g_(i+1): its original ball has acquired one
standard handle at each tube on either boundary page. The supports are
disjoint boundary patches, so these are boundary connected sums of the
local solid-torus models. This supplies exactly a handlebody filling of
each link F_i union_boundary F_(i+1).

This is an ambient construction in the original S3. It needs no claim
about a varying-genus fibration and no total monodromy calculation.
Fixed local templates give O(r+sum_i g_i) cells when the unmarked pages
and their boundaries have constant-size standard charts. With a common
boundary divided into b intervals, the book collar costs O(rb), which
is charged to the actual page boundaries.

## Relative marked version

A sufficient, fully geometric input for a linear marked cap is the
following tube chart on each actual F_i.

* Disjoint once-punctured-torus subsurfaces T_ij, one for each genus.
* Their complement P_i is planar and contains the original boundary.
* In each T_ij, an actual oriented pair alpha_ij,beta_ij meets once.
  The pair, a collar of its union, and an annular seam to the boundary
  give the usual finite genus-one cut chart.

All these curves, collars and seams must be drawn in the supplied page
mesh. Let s_i be the size of their actual overlay with that mesh and
with all source markings. In particular, crossings of a cut curve with
a marked matching edge are counted; an abstract homology basis is not
this input.

There is a sphere completion of the cyclic thickened pages with

    O(r + sum_i s_i)

tetrahedra, retaining the full marked F_i and their common boundary
parameterizations. If the prescribed outside is the ordinary binding
solid torus, its unchanged time-meridian chart can be retained too.

To construct it, cap every inner boundary of P_i by a disk. The result
is a disk D_i. Use the exact planar mesh of P_i; cone each added cap
circle, so its total size is O(s_i). Consecutive D_i bound a ball whose
boundary mesh has the sum of the two disk sizes; coning this sphere
builds the disk book at O(sum_i s_i) cost. This does not overlay two
independent page interiors.

Replace each added cap disk by the local punctured-torus ball model.
The supplied alpha/beta cut chart fixes the meridian and dual direction
in that model. Its vertex disk, band strips and annular complement are
disk or rectangle charts. On each such chart a relative product
transition is obtained by triangulating its complete boundary and
coning; the side maps are the fixed maps of this one genus-one model.
Thus the actual subdivided T_ij mesh is installed at cost linear in its
cut-chart size. There is no permutation of different torus patches:
each patch replaces its own actual cap disk in P_i. Summing boundary
incidences counts every chart only boundedly many times.

Small product neighbourhoods of the installed pages retain the desired
row products. Their complements are the handlebodies just constructed.
If the cyclic suspension was supplied first, truncate its tips and use
the same page products; the cap boundary maps are the ones supplied by
the tube charts. Existing source edges may be subdivided at the charged
overlay crossings and are retained with finite roles. Reading the
marked pages recovers the original matching data with the same boundary
order. This is a relative cap construction, not preservation of an
unpriced previous embedding of the cap interiors.

## What this improves, and what remains

The cap theorem removes equal-genus and open-book-holonomy requirements
when standard tube charts are available. It also avoids padding every
row to the maximum genus. It does not assert that arbitrary matching
surfaces have linear-size tube charts. A symplectic basis supplied only
as vectors, or a homeomorphism obtained from surface classification,
does not pay for its intersections with the retained matching.

The positive remaining target is a rich family whose actual page tube
charts, or a genuinely joint alternative to these separate charts, are
cheaper than its matching information. The standard-tube construction
alone supplies no superexponential count. It is distinct from the
[disk-book direct-sum theorem](disk-books-and-the-direct-sum-cost-of-row-matchings.md):
these pages have handles, and the gap regions are handlebodies rather
than balls.

Independent audit by the words agent: the local disk stabilization has
solid-torus complements, and disjoint supports give the stated gap
genera by boundary connected sum. The alpha/beta pair together with the
annular seam fixes the genus-one chart including its boundary twist.
Cutting into vertex disk, bands and annular rectangle gives the claimed
linear relative transitions. Each torus patch has its own actual cap
disk and ball neighbourhood, so no permutation of patches is implicit.
The audit retains the actual-overlay and seam hypotheses; it does not
assert a short chart for an arbitrary matching surface.
