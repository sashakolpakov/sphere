# Separate closure in the six crossing equations

Take the [six-crossing comparison](two-permutation-pairs-and-the-six-crossing-equations.md)
in the cubic mother with rightmost-first composition,
\[
 K^2=YKZ,\qquad C=Y^{-1}K,\quad A=K^{-1}Z,\quad D=Y^{-1},
 \qquad W=CA=DZ .
\]
The red bank has \((C,A)\), the blue bank has \((D,Z)\). On
each orbit of either pair require the plane cycle equality for the
two permutations and their product. Match names by a bijection
intertwining the products. In the formulas, both banks are written
in the true common names. We will recover that bijection when they
are given in separate names.

For each \(i\) use positions numbered from zero in the list
\[
                 i,\quad Ci,\quad Ki,\quad CKi,\quad CZi,\quad Zi .
                                                               \tag{1}
\]
Let \(e_j\) join position \(j\) to \(j+1\) cyclically.
The six steps are
\[
                   C,\ Y,\ C,\ Y^{-1},\ C^{-1},\ Z^{-1}.
\]
An even edge is red, an odd edge blue.

## A closure with no round limit

Start from the cycles of \(W\). Keep **separate** partitions
\(P_R,P_B\) of these cycles.

* If two red edges in (1) are internal to \(P_R\), join the two
  ends of the third red edge in \(P_R\). Continue to closure.
* Apply the corresponding rule independently to blue in \(P_B\).

Now take the union of these equivalences. Also, whenever a red
edge internal to \(P_R\) and the opposite blue edge internal to
\(P_B\) occur in (1), join the two remaining positions. Let
\(q\) be the number of resulting components, including singletons.

**Bound.** For fixed banks the number of bijections having at most
\(q\) resulting components is at most
\[
                          \exp(O(n))\,q! .
\]
The same bound holds up to simultaneous renaming with both banks
variable, by the permutation-pair count on each orbit. In the
latter version one may start both partitions with the union of
the [independent forests](independent-forests-for-the-six-crossing-equations.md).
Thus \(q=O(n/\log(2+n))\) suffices for an exponential bound
on this family. The proof uses no rank test beyond any needed
to obtain the two plane banks.

The two rules can grow for arbitrarily many steps. A later red
test uses the red partition only, and likewise for blue. We do
not feed the final mixed joins back into the two partitions.

## Common slots and the two rotations

At each position \(j\) in (1) put a slot \(j_t\) at its name
\(t\). Each of the six roles runs through all names exactly
once. Within a product cycle expand every name \(t\) into the
following ordered list.
\[
             1_t,\ 4_t,\ 3_t,\ 2_t,\ 5_t,\ 0_t .                \tag{2}
\]
Every slot has one red and one blue incident edge. A red edge
goes from one of the slots \(2_t,5_t,0_t\) respectively to
\(3_{Ct},4_{Ct},1_{Ct}\). A blue edge goes from one of
\(3_t,2_t,5_t\) respectively to
\(4_{Dt},1_{Dt},0_{W^{-1}Dt}\). In particular the last of
these uses \(Z^{-1}=W^{-1}D\). Both matchings can be built
on their own banks without knowing the alignment.

For a first factor \(S\) in either bank start with one incoming
and one outgoing slot at each name in that order, joining the
outgoing at \(t\) to the incoming at \(St\). With rotation
\(\rho\) along the expanded product cycles and edge reversal
\(j\), the two restrictions of \(\rho j\) are \(S\) and
\(WS^{-1}\), so the plane cycle equality holds. The red
matching in (2) replaces each arrow by three parallel edges in
opposite orders at the two ends. The blue one does too, with
incoming slots at \(t\) in the order
\(0_{W^{-1}t},1_t,4_t\). Each extra parallel edge contributes
one extra cycle to \(\rho j\) and preserves equality.

For the optional initial forests, enlarge (2) to
\[
 R^-_t,1_t,4_t,3_t,2_t,5_t,B^+_t,B^-_{Wt},0_t,R^+_t .
\]
Represent selected native arrows by extra parallel edges
\(R^+_tR^-_{Ct}\) or \(B^+_tB^-_{Dt}\). Copy each to
the opposite bank as a bridge between its orbits. The independent
forest record supplies these edges in both copies and the
union is a forest on product cycles. The extra slots have the
opposite orders just checked, and the bridges preserve equality.
Unused slots may stay as local marks. This option uses the
freedom to name whole orbits in the unlabelled bound.

## Recording all the red internal arrows once

Choose a sequential list of successful red merges that gives the
red closure, keeping only those that join different components.
The least closed equivalence is independent of the order, by
monotonicity of eligibility. Call the chosen third red edges
the red forest edges. Together with the optional initial
forest these form a forest \(T_R\) on the product cycles. Its
components are \(P_R\). The two other red edges in each chosen
row have both ends in an **earlier** component of that forest.
They are never chosen as forest edges. The analogous blue
construction can be made independently, even using some of the
same rows.

On the red bank mark every red forest edge by its two slots,
and on the blue bank mark the corresponding slots without
giving their pairing. Mark also the slots of every remaining
red edge internal to \(P_R\) in both banks. These remaining
edges pair their slots without interlacing in each tree contour
of \(T_R\), using (2). Indeed retain the forest and those
edges in the red rotation, then contract the forest. Each
contraction splices different vertex cycles and preserves plane
equality, giving one contour per component. Any two interlaced
loops there would violate the equality on deleting the other
edges. The same contour statement therefore holds on the blue
copy of \(T_R\), with the same local orders even while its
forest links are hidden.

Use the [partly visible forest decoder](reading-cancellations-in-a-partly-visible-schreier-forest.md#a-decoding-lemma-for-trees)
on that blue copy. The local cyclic lists may have high degree.
At each product cycle replace its list of slots by a path with
one attachment per slot, all on one side in the listed order
after a local cut. Attach each nonforest terminal by a short
leaf edge. Forest edges use their two designated attachments.
This is a forest of maximum degree three with the same terminal
order and \(O(n)\) vertices in total. All new local path and
leaf edges are visible from the beginning. The decoder costs
\(O(n)\) bits. From any marked nonforest terminal it gives
the true partner if the tree path to that partner has become
visible, and otherwise waits. In particular it does not need
the name of the component or the order of the additions.

## Reading a hidden forest edge

On the blue bank start at a marked red forest slot of even
role \(j\). This is the initial position of \(e_j\) in
(1), even for \(j=4\) where the step is \(C^{-1}\).
Walk the **other five edges backwards** from that slot. Their
indices in order are \(j-1,j-2,j-3,j-4,j-5\) modulo six.
Use the actual blue matching on the first, third and fifth steps.
On the second and fourth steps use the preceding red terminal
query at the slot just reached. If either query waits, leave the
forest edge hidden for now. If both succeed, the resulting slot
of role \(j+1\) is its exact other end. Make this edge readable
in both directions.

For example a hidden \(0_i\) starts by going to \(5_{Zi}\),
then queries the red mate \(4_{CZi}\). The next blue step leads
to \(3_{CKi}\), since \(Y C Zi=KZi=CKi\). The second red
query gives \(2_{Ki}\) and the final blue step gives
\(1_{Ci}\).

Every successful installation is correct by the two matchings
and the exact terminal queries. For progress take the first
edge of the construction list still hidden. Its two queries
lie entirely in earlier components and their tree paths are
already readable. Thus repeated scans suffice. No row index,
address of the other end, or installation schedule is sent.
Once the forest is visible all remaining red terminal queries
succeed. Interchange the banks and start at odd roles for the
blue forest, with the identical five-step procedure.

## Finishing

Both copies now know the two forests and every internal arrow
of each colour in its own partition. For the mixed joins mark
the two remaining slots of a chosen row. Starting at either,
in one direction around (1) there are three steps of the form
red, blue, red and in the other direction blue, red, blue.
Use the route with native steps at its two ends and the
internal query in the middle. Thus the same two slots are
linked in each copy. A mark on each of the two slots suffices. The starting role
determines which direction takes the native step first. There
are at most three choices of opposite slots per row.

The directed product cycles, all forest edges and the mixed links
define the same marked components in both banks. From a single
corresponding name pair one can follow the product cycles and
all marked links, since each slot role is fixed by the true
correspondence and each kind of link has a specified opposite
end. Mark roots in both banks and give the bijection of roots
in at most \(q!\) ways. This reconstructs the full matching,
and in particular the root \(K=YC\) on the original names.

[Slot orders, hidden-edge scans and closure checks](verify_separate_crossing_closure.py)
