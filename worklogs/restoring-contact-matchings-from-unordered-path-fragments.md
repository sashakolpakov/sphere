# Restoring contacts when each bank survives in unordered pieces

Start with any matching \(\pi\) of two ordered banks of \(j\) sites. Forget \(s<j\) pairs and close the gaps in both orders. Break the remaining source order into \(u\) nonempty consecutive paths and the target order into \(v\) such paths. Forget the order of the paths and their orientations. Retain the two shore roles, all matching incidences and the internal edges of the paths. The result \(H\) is an abstract graph of maximum degree three. Singletons count as paths. Both the forgotten pairs and the path breaks can depend on the matching.

Suppose a triangulated **closed sphere** of size \(T\) contains a minor model of this graph. For every original \(\pi\) consistent with that model there is a triangulated two-bank ball with disjoint strands realizing \(\pi\), of size
\[
                  O\big(T+j+u\log(2+u)+v\log(2+v)+s\log(2+s)\big).
\]
The repaired ball can be closed to a sphere carrying the entire matching. In particular at \(h=\log^*j\) the cost of repairing up to \(O(j/h)\) missing pairs and \(O(j/h)\) unordered paths on each side fits the budget \(O(j\log j/h)\). There is no term charging each surviving endpoint for its original numerical address.

## Opening the sphere and reusing the path orders

Choose a witnessing correspondence between the abstract record and the desired \(\pi\). For each minor branch set keep a minimal tree through its (at most three) incident edge feet. In an internal path branch set the median joins the two through directions to its matching foot. This gives one comb per path with the matching ends along it in the path order. Short arms at coincident feet can be separated inside the relevant vertex ball. The same construction at path tips and singletons requires only one or two feet. Derived neighbourhoods of all the disjoint combs and the tubes of the selected matching edges have total boundary size \(O(T+j)\), by charging cell flags in a fixed subdivision. The minor may be in the one-skeleton, or in the dual drawn in a fixed subdivision. A bare topological drawing without a size estimate does not provide this bound. [Extraction of ordered combs from a minor](unstable-bucket-hosts-compile-to-physical-matchings.md)

Thicken the combs to disjoint balls. In the exterior of these balls and the open matching tubes, choose **one** dual tree reaching a reserved patch near one end of each comb. Such an exterior is connected by general position for the original graph and retraction off its regular neighbourhood. Extend the dual tree to the patches by distinct short tips, each attached to its comb ball in one disk, and restore the matching tubes. On adjoining the comb balls to a neighbourhood of the tree one obtains a ball. Its exterior in the given sphere is a ball. On its frontier the contour of a ribbon neighbourhood of the tree visits each comb ball once. Replace the visit at each comb by its frontier track through all the teeth, following the comb from its reserved end and returning along an empty side. Give each through segment its own longitudinal strip and do the turns in the vertex link disks. This retains the path order or its chosen reverse and costs \(O(T+j)\) in total. One now has a single ordered rim with the matching as proper strands and one contiguous packet per path. [Exterior tree, frontier charts and rim extraction](unordered-contact-blocks-to-a-physical-permutation-tangle.md)

A stable binary separation puts the two shores on two intervals at cost \(O(j)\). Open these intervals into standard end disks and prepare the resulting port once at total cost \(O(T+j)\). On each bank a coarse permutation puts its packets in their original order. Cable the coarse port to the actual packet widths, reversing the sites of any oppositely oriented packet by a disk half-turn. This costs the prepared size of **one** coarse port on that shore plus \(O(j)\). The order within each path is already available. In a separate interval put a port for the permutation of the \(s\) deleted pairs in their two induced orders. A stable two-class interleaving at each end inserts them into the prescribed gaps for \(O(j)\). The resulting strands are disjoint and join the original partners. [Prepared ports, unequal cabling and composition](prepared-strands-for-composition-and-cabling.md) · [Disk charts, restriction and stable separation](matching-conjugator-cost.md)

More precisely let \(W(a)\) be the largest *prepared* port size needed by an \(a\)-permutation, with \(W(0)=0\). The cost above is at most
\[
                           C(T+j)+W(u)+W(v)+W(s).                 \tag{1}
\]
Each coarse port is prepared before cabling. Each prepared attachment uses the coefficient-one composition bound. The separate \(s\)-port sits beside the prepared surviving port in a common disk cylinder. Use consecutive intervals on each end, retain both original cylinders, and mesh the bounded outer side frames and the complementary end strips at \(O(j)\) cost. The terminal stars and short strands of the two prepared interiors stay local. A standard end collar or the local terminal preparation at this seam costs \(O(j)\) and leaves the interiors in place. Thus no recursive child volume is multiplied. Binary routing gives the first displayed bound.

## A closed sphere already carries every matching edge at linear cost

For even \(j\), split each bank into \(j/2\) consecutive pairs and retain all \(j\) mating edges. Every site now has degree two. The entire record is a disjoint union of alternating cycles. Put their vertices around an equator, cycle by cycle in traversal order. Join successive vertices of each cycle along its interval and close that cycle by an arc in the southern hemisphere. These last arcs are disjoint. The southern ball can be triangulated by coning its boundary at linear cost, preserving every edge and its role.

Now restore \(d\) of the missing adjacencies on **each** shore, \(0\le d<j/2\). The set of \(2d\) new edges is itself a matching. The two positions of any initial pair can each meet at most one new edge. Realize these edges in the northern ball with their \(4d\) ends at the prescribed spots on the equator. Stably separate initial from terminal ends, route the resulting \(2d\)-permutation with a binary port, and use the collar back to the original positions. Unused equatorial sites only add \(O(j)\) boundary cost. This is an actual sphere carrying all \(j\) selected partners, with the two banks each fragmented into precisely \(j/2-d\) paths, for
\[
                             O(j+d\log(2+d))
\]
tetrahedra. Independent orientations of the cycles in the construction and chosen original numerical names are dispensable once the three graph-edge roles are read from the finished mesh. For odd \(j\) one fixed dummy matched pair permits the same even construction, and deleting it costs a linear collar at most.

In particular \(d=\lfloor j/\log j\rfloor\) costs \(O(j)\). The per-bank count in the recursive sufficient condition below would be attained for \(d\) of order \(j\log^*j/\log j\) at **the same linear cost**. The generic northern port at that larger \(d\) costs \(O(j\log^*j)\). This leaves a factor of \(\log^*j\) in the additional routing estimate. The pair of original bank orders is the information still to be restored, even though every mating edge is present.

### A factorial-sized family reaches the larger number of adjacencies in one sphere

Let \(j=2p\) and suppose the alternating cycle system above has \(c\) components. Contract those components temporarily. The unused consecutive adjacencies on the source bank form a connected graph on the \(c\) vertices, since the full source bank visits every component. The same holds independently on the target bank. Choose \(d=\lfloor(c-1)/2\rfloor\) edges of a source spanning tree, contract them, and choose \(d\) edges of a target spanning tree of the resulting connected quotient. Their union before contraction is a forest on the original \(c\) vertices. Restoring these adjacencies gives a cactus made of cycles joined by bridges. Draw it with every site on an equator and its edges in one hemisphere. For example, attach each child cycle in a contiguous interval next to its bridge foot on its parent; recursively insert its descendants in their own intervals. Triangulating the outerplane drawing and coning the two sides costs \(O(j)\). Thus **each shore** retains \(d\) extra adjacencies at linear cost. Optional further adjacencies can go in the other hemisphere by the preceding northern-ball construction.

The input count can be computed before forgetting the fragment names. If \(a_\ell\) cycles each use \(\ell\) initial pairs from each bank, \(\sum \ell a_\ell=p\), the exact number of original permutations is
\[
                          \frac{4^p(p!)^2}{\prod_\ell(2\ell)^{a_\ell}a_\ell!}.
\]
Pull the fixed target pairing back by the input permutation to a matching on the source sites. Partition the \(p\) source pairs into the specified groups in \(p!/\prod_\ell(\ell!)^{a_\ell}a_\ell!\) ways. On a group, \(2^{\ell-1}(\ell-1)!\) choices make one alternating circuit: put its pairs in cyclic order and orient each, identifying simultaneous reversal of the traversal. This also gives one choice at \(\ell=1\). Each pullback comes from \(2^p p!\) input permutations by ordering and orienting the target pairs. Multiplication gives the formula.

For all sufficiently large even \(j\), take \(c=\lfloor j\log^*j/\log j\rfloor\) and let every cycle length in pairs be \(\lfloor p/c\rfloor\) or \(\lceil p/c\rceil\), with the multiplicities summing to \(c\) and weighted sum \(p\). There are at least \(j!\exp[-O(j\log^*j)]\) inputs. Indeed \(4^p(p!)^2\ge j!\), and the denominator is at most \((2\lceil p/c\rceil)^c c!\le (4p)^c\). Both banks range over their original labelled positions; the choice imposes no fixed set of partners. The resulting linear-size spheres realize all \(j\) matching edges and \(\Theta(j\log^*j/\log j)\) extra adjacencies on each shore. This meets the recursive margin at the **first stage** for a family having \((1-o(1))\log(j!)\) input entropy. The numerical bank orders are lost in the planar cactus. The count is of inputs admitted by this construction. To use (1) recursively at that price one must control the actual smaller permutations of its fragments.

The [cycle-profile verifier](verify_fragmented_contact_cycle_profiles.py) constructs the two actual bank paths and the matching for every permutation at even widths through eight. It checks the entire distribution above and restores the promised number of forest edges on each bank.

## A single inscription before the damage locations are known

There is also an exact decoder that uses only a combinatorial reading of \(H\) and an inscription chosen **before** surgery. Fix \(j,s\) and bounds \(u,v\le r\). Write \(n=j-s\) and
\[
 B(n,r)=\sum_{\ell=0}^{\min(r-1,n-1)}\binom{n-1}{\ell}.
\]
Order all \(j!\) permutations lexicographically. Join two if they admit a common abstract record of this kind. For any input, choose the deleted source positions (this determines the deleted targets) and both sets of breaks. It has at most \(\binom js B(n,r)^2\) different records. For one record, choose both deleted supports in the original orders, order and orient the fragments on each shore and match the deleted positions. This gives at most \(\binom js^2(2^r r!)^2s!\) preimages. All statements are upper bounds even for symmetric records. Thus greedy colouring in the fixed order takes at most
\[
                \binom js^3 B(n,r)^2 (2^r r!)^2 s!
\]
colours. For a given input, print its colour. Whatever permitted record is later produced, its different preimages have distinct colours. The decoder enumerates those preimages and recovers the unique original matching with the given colour. No removal positions, fragment labels or external input-specific tables are needed. When \(s\) is allowed to range up to a limit, the same proof sums the number of potential conflicts over the possible values. The number of remaining sites reveals the actual \(s\).

At \(s,r=O(j/h)\), \(h=\log^*j\), the logarithm of this colour count is \(O(j\log j/h)\). The [fixed-knot slot and graft inscriptions](burst-marks-on-fixed-knot-contact-banks.md) physically store any digit string of that size in the same order of tetrahedra. If the repair could disturb those slots, use a separate sphere letter. One flag plus its image in a fixed base chart specifies the projection of the inscription letter. The image costs a fixed number of bits. A recoverable word combines the two letters, and finite-role subdivision can make the final flag intrinsic at constant-factor volume cost. This version permits records decoded by an algorithm on a sphere even when there is no graph minor to extract. [Flagged sphere word](two-pillows-for-flagged-sphere-words.md) · [Encoding finite simplex roles](expanding-matchings-and-recoverable-sphere-surgery.md)

## Reusing the repair at smaller widths

At a single stage (1) is useful even when \(s,u,v\) are much larger than \(j/\log^*j\), **if the same geometric reduction remains available on the children**. For example, suppose every sufficiently large \(j\)-permutation has some such minor in \(T\le C_0j\) tetrahedra and
\[
                         s+u+v\le j-cj\,\frac{\log^*j}{\log j}
\]
for a constant \(c>0\). This would give \(W(j)=O(j\log j/\log^*j)\) and hence the iterated-log sphere lower bound. The critical quantity is the number of surviving pairs minus the combined number of source and target paths. This recursive version allows almost the entire original width to be passed on to the three child problems.

For a proof and a more general criterion, write \(h(x)=\max(1,\log^*x)\) for \(x\ge1\) and \(g(x)=\int_1^x dt/(t h(t))\). Then \(g(x)\ge\log(x)/h(x)\) by monotonicity of \(h\). Splitting the integral at \(\log x\) shows \(g(x)=O(\log(x)/h(x))\) since \(h(\log x)\ge h(x)-1\) for large \(x\). A coefficient-one repair charging \(O(j)\) and producing children of positive widths \(a_i<j\) with \(\sum a_i\le j\) satisfies
\[
 j g(j)-\sum_i a_i g(a_i)
 \ \ge\ \frac{j\log j-\sum_i a_i\log a_i}{h(j)} .
\]
Indeed separate \((j-\sum a_i)g(j)\) and use \(g(j)-g(a_i)\ge\log(j/a_i)/h(j)\) on the rest. Whenever the numerator is at least \(c j h(j)\), induction pays the whole repair, giving \(W(j)\le C_1j(1+g(j))\). The stated three-child condition guarantees this numerator even from the missing width alone. A many-child construction with the same coefficient-one property can also gain from the different sizes through \(\sum_i a_i\log(j/a_i)\). The growth conclusion follows by closing the ports for \(j!\) inputs, then using the [exact-size sphere-word padding argument](marking-budget-for-iterated-log-sphere-growth.md).

The input still needed is a closed sphere carrying a sufficiently large part of the matching within the stated cost. The [one-torus model](one-solid-torus-for-nearly-all-knot-matching-entropy.md) locates the two contact readings on one unknot but still requires an exterior chart for the numerical order. The repair above specifies how much of that order the exterior can lose.
