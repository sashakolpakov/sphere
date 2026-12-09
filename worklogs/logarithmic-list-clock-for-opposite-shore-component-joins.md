# A logarithmic list clock for opposite-shore component joins

This verifies the endpoint grammar and cost accounting for the proposed opposite-shore separator reconstruction. It assumes its geometric cap lemma: the two released components, closed by the specified colour pairings, are native spheres, and each pair of cap edges lies on one alternating cycle. The proof below does not establish that cap lemma.

Suppose a binary reconstruction joins two disjoint native tables of chamber sizes a,b as follows. In each child, insert a proper two-dipole on two differently coloured edges lying on one alternating cycle. Then take a colour-preserving vertex connected sum at one fresh chamber of each expansion, with the deleted chambers on opposite shores. The resulting size is a+b+2. All port choices refer to actual edge and chamber occurrences, including parallel edges.

## The six cycle changes

For an insertion on colours c,d, let e,f be the complementary colours. The cd cycle splits into two; each receives one new chamber. Each of ce,cf,de,df has one old edge replaced by a three-edge path and therefore gains two chamber slots in one cycle. The ef family gains one fresh two-cycle. No other alternating cycle changes.

A vertex sum between distinct components merges, for each of the six colour pairs, the one cycle incident to the chosen chamber in the first child with the incident cycle in the second. If their lengths before deleting the chambers are l_1,l_2, the new length is l_1+l_2-2. This remains a positive even length when one or both old cycles are digons. Thus this operation has precisely six cross-component merges, not a mixture of unpriced same-component joins and splits.

Let

    Phi = sum over all six alternating-cycle families of log(1+length).

It is nonnegative and at most a constant times the current number of chambers. At a dipole insertion, if s,t are the inherited slot counts of the two cd intervals, its change is at least

    log(1+min(s,t)) - O(1).

The fresh slots and other five families only add nonnegative terms. At a pure vertex sum, each cycle term loses at most log(1+min(l_1,l_2))+O(1). The two expanded children have a+2,b+2 chambers, so the total loss is O(1+log(1+min(a,b))).

Over a binary reconstruction tree, these losses sum to O(n), where n is the final chamber size. Indeed a node has size a+b+2. For the component potential Psi=sum log(1+size), that join has

    -Delta Psi = log((1+a)(1+b)/(a+b+3))
               >= log(1+min(a,b)) - log(3).

The leaf sizes and number of internal nodes sum to O(n). Telescoping Psi bounds all merge charges, and telescoping Phi then bounds all shorter-interval split charges by O(n). Extra bounded insertions or deletions per reconstruction node do not change this conclusion.

## The existing grammar exposes the required ports

Use the random-height cyclic-list representation in [the mixed-square count](../even-cubic-sphere-subgroups.md#exponential-bound-on-all-descendants-under-mixed-square-insertions). Fix the physical reconstruction before assigning independent geometric heights to its slot occurrences. Reaching the second chosen gap from the first along their common alternating cycle, and then splitting it, costs O(1+log(1+min(s,t))) expected connected local rewrites. Once both insertion edges are held, the other affected list gaps are within bounded physical distance. Creating or removing a bounded number of slot towers costs O(1) in expectation; the total number of slot births is O(n).

At a vertex sum the two specified chambers and all eight physical neighbours must be held simultaneously. This is supplied by the [connected-component assembly lemma](../pentagon-generated-cubic-count.md#an-inverse-grammar-for-joining-connected-components), rather than by assuming a free long-range pointer. Build the first child with its external tether ending at the required output vertex. At its attachment chamber graft the second child through a new temporary tether and build that child with this tether ending at its required attachment chamber. The two bounded chamber stars are now connected through the tether. Delete the chosen chambers and splice the four colours in one bounded connected rewrite. A fixed number of working pointers retains all affected cycle gaps while their six tower-list joins are updated.

Pulling a prescribed output vertex backwards through a local rewrite is valid even if that vertex is fresh: choose any predecessor in the connected bounded support and reroute the tether within the rewrite. If the prescribed vertex lies outside the support, leave its tether untouched. Each active child has only its own tether to the frozen exterior; a frozen vertex carries at most two such tethers. Hence intermediate degree and the local role alphabet remain bounded. There is no additional logarithmic address cost for an arbitrary chosen chamber in a child.

Consequently some tower assignment has O(n) initial augmented size and O(n) connected grammar work for the entire reconstruction. The standard endpoint count already used in the cited notes applies. This is a counting grammar on auxiliary records; it is not a claim that every tower rewrite is a triangulation move.

For a fixed inventory of variable-size terminal pieces, retain the inventory-order factor k!/product m_T! from the existing component assembly argument. It cannot simply be dropped. If the terminal stock has at most C^s rooted types of size s, summing over ordered inventories and size compositions of total size O(n) is still exponential. Thus the grammar is sufficient for an exponential-versus-superexponential reduction to the terminal stock, conditional on the actual cap/decomposition theorem. It is not by itself an upper bound on that stock.
