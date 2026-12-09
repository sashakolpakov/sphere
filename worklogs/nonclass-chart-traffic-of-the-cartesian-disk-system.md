# Nonclass boundary traffic of the Cartesian disk system

This separates the unresolved class-interval term from the other
boundary-chart costs of the actual disks constructed in
cartesian-disk-slides-through-nested-prefix-caps.md. It is a count
in the original support and class boundary charts. It is not a
complete private-spine cuff estimate or a final mesh bound.

Use a bounded-degree planar support tree of depth O(log(g+1)),
the compatible support polygon fans, and the notch-strip charts
on the class disks. Merge repeated consecutive requests into
runs, but retain original source-position units for temporal
lengths. Choose leftmost-minimum Cartesian tie breaking.

Each final nonroot disk consists of two horizontal residuals and
one connector rectangle. The horizontal residuals occur at the
parallel copies prescribed by the construction; an old horizontal
disk supplies at most three such copies altogether. Deleting its
common cap cannot add a new boundary arc on the ambient boundary:
the new lambda arc is glued to the connector and becomes interior
to the final disk. Thus, aside from the unmatched class-bank
interval, a residual inherits only the selected support side and
the fixed endpoint collars.

In the chart of one request slab, that support side has
O(log(g+1)) stations. A horizontal trace crosses O(log(g+1))
triangles of its polygon fans: each radial fan edge is met at
most once, and there are only a bounded number of coarse pieces
in a slab. The sloping cut and constant end pads add the same
order. Summed over the bounded number of copies, the support-side
contribution is O(m log(g+1)).

The connector's two boundary rails lie in fixed product collars:
one at the rear/root end, the other on the unchanged outer bank
of its parent class a. Its interior bending along lambda_a does
not create additional arcs on the ambient boundary. A rear rail
over a temporal span L meets O(L+1) original request-row chart
pieces, since that root-pad strip has a bounded chart per row.
The distinct fixed lambda guides are not premeshed as g vertical
lanes; their positions are only guides for these actual disjoint
arcs. In particular this count does not overlay a g-by-m grid.

There is no other request for a between a Cartesian parent p
of label a and its child t. For a higher-label child this follows
because every intervening site lies in its subtree and has label
at least the child's label. For an equal-label child, leftmost
tie breaking makes the edge join consecutive a sites of the
corresponding tied-minimum visit. The class-a boundary rail
therefore crosses O(1) cells of the notch-strip chart, including
the endpoint-notch collars. Subdivisions caused by requests for
other classes are not propagated onto this class strip.

Let S be the sum of the parent-edge temporal spans. The total
nonclass-interval boundary traffic in these original charts is
consequently

    O(m log(g+1) + S).

The temporal-span lemma gives S<=2Q_0+O(m). On the balanced
half-family with Q_0=O(m log(g+1)), this contribution is
O(m log(g+1)). The retained root horizontal disk contributes
an additional O(g) class term and O(log(g+1)) support term.

The remaining direct class-bank contribution is still

    O(g + b + sum_(p->t) (j_t-j_p)).

These class intervals have not been replaced by logarithmic
paths. Nor does the displayed count identify a compatible
bounded-degree physical spine, prove bounded single-disk cuff
multiplicity, or price later historical boundary refinements.
Its purpose is to isolate exactly which boundary traffic has
and has not been reduced in this disk system.

## Independent routing review

Routing checked these counts against the support-box and class-strip
charts. The three copies at a run can all lie inside one chosen
request slab, so each support trace sees only its bounded collection
of polygon fans and O(log(g+1)) chain stations. The root endpoint
lies in the fixed root-pad collar, whose row subdivisions are
bounded per original request. The nested connector arcs may be
chosen monotone in time (with different inward depths for nesting),
so they cross that collar's row pieces only O(L+1) times. No guide
lane is required to be inserted throughout the whole chart.

The no-intermediate-parent-label assertion also checks: a strict
child has larger label throughout the intervening child subtree,
and an equal child is the next tied minimum under leftmost tie
breaking. Thus the selected class rail sees no intervening notch
of its own class. It crosses a bounded part of that class's sparse
strip chart. These are original-chart intersection counts only;
the physical cuff, multiplicity and later refinement qualifications
remain necessary.
