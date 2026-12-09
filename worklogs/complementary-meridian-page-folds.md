# Complementary folds on two quadrangular meridian pages

This is an explicit ten-tetrahedron version of the simultaneous two-pole fold. It is a local sphere operation under its actual disk hypotheses. It does not identify the two copies of an interior station after the initial slit, and hence does not by itself supply the lower-bound readout.

## The input disk

Let U,V,A₀,C₀,A₁,C₁,x,y be eight distinct true vertices. Suppose the following eight actual triangles form an embedded disk D, with all their indicated shared edges being the same physical edge occurrences:

    xUA₀, xA₀C₀, xC₀V,
    Uxy, Vxy,
    yUA₁, yA₁C₁, yC₁V.

Its boundary consists of the two paths

    π₀ = U–A₀–C₀–V,     π₁ = U–A₁–C₁–V.

The stations x,y are interior vertices of D. The boundary has six edges. A planar picture of D is obtained by putting x near the first boundary path, y near the second, and using the middle quadrilateral U–x–V–y. In particular there is no assumption that distinct edges with equal endpoint names are the same.

## The exact ball inserted into the slit

Cut along D, distinguishing its banks by s∈{L,R}. Their station copies are x_s,y_s, while the boundary vertices retain their names. Insert the following five tetrahedra on each bank:

    x_s U A₀ C₀,
    x_s U C₀ V,
    U V x_s y_s,
    y_s U A₁ C₁,
    y_s U C₁ V.

Match the two banks along the pages

    F₀ = UA₀C₀ ∪ UC₀V,
    F₁ = UA₁C₁ ∪ UC₁V.

All other internal facets are determined by the displayed tetrahedra. The outside boundary is exactly double(D), including the bank-specific copies of x,y and all original corner maps.

To verify ballhood without inferring it from a diagram, begin with the six-tetrahedron ball

    [U,V] * (C₀,x_L,y_L,C₁,y_R,x_R).

On its U-side boundary, cone the two-triangle disk UC₀x_L ∪ UC₀x_R from the new boundary vertex A₀. Attaching this two-tetrahedron cone along that disk keeps a ball. Do the same at C₁ with A₁. The two attaching disks have disjoint interiors. This produces exactly the ten tetrahedra above and the required sixteen boundary triangles. The UV axis has degree six; the other four tetrahedra are the two attached ears.

Inserting this ball between the slit banks preserves the ambient sphere. Equivalently, cutting S³ along an embedded disk gives a ball whose boundary is double(D), and gluing the supplied ball to it gives S³. The cost is exactly ten added tetrahedra, independently of all adjacent fine interval lengths.

## The alternative fold

The actual pages F₀,F₁ meet precisely along the new physical UV axis. Their union is an embedded disk. Cut the sphere along this second disk. In the resulting boundary sphere, the two copies of F₀ join along π₀ to form a disk H₀; the two copies of F₁ similarly form H₁. Their common boundary is the two distinct copies of the UV edge. The two disks have identical triangulations under

    U↦U, V↦V, A₀↦A₁, C₀↦C₁.

Identify H₀ and H₁ by this map, fixing their common boundary pointwise. A ball with its two boundary hemispheres identified in this way is again S³. This is the same complementary-disk argument as for the single-triangle pages, now with two triangles per page.

The operation merges A₀ with A₁ and C₀ with C₁, along with the corresponding actual U–A, A–C and C–V edges on the pages. It also identifies the page diagonals UC₀,UC₁. The common UV axis separates into two physical axes. It adds no further tetrahedra. All other old facet maps are retained through the cut-and-fold procedure. Since x_L,x_R,y_L,y_R lie on neither folding page, this fold does not rejoin the station copies created by the first slit.

For a chain of spatial mergers, the two pole pairs must still be distinct at the moment their pages are used. Equality of old true pole names cannot substitute for this condition. A usable successor register also needs its complete face and radial order checked; the topological fold alone only supplies the stated identifications. In the marked lower construction, preserving the old station identities or their base-owner incidences remains an additional requirement.

The independent [native checker](verify_quadrangular_page_fold.py) builds the ten-cell ball, checks its complete sixteen-face labelled boundary and degree-six axis, and closes it with a separate cone ball. Cutting the two meridian pages gives a ball. The actual alternative pairings return a sphere, merge exactly the two named pole pairs, join the required physical rails, and leave the four station banks distinct. Both daughter axes have degree three and admit native Pachner flattenings; these flattenings are not needed for the stated ten-cell fold. This verifies the local incidence template, not its availability in every future state of the lower construction.
