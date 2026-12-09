# Blue loop shortcuts and promotion at a native payload

In the spherical link of V, suppose the incoming page Vam and a
cyclically adjacent outgoing page Vmb have distinct outer radial
directions Va,Vb. The middle direction Vm is different from both.
The ordinary two-cell transfer uses these two actual faces at Vm.
Their shared new shortcut face is Vab; its blue edge is new, with
degree two. This remains a legitimate face when a and b are the same
true blue vertex. The Va and Vb sides are then two different actual
edges and the new blue edge is a loop. No edge contraction is involved.
The new adjacent faces at each Va or Vb are in the sector of the old
cut page there, irrespective of the equality of the true blue tips.
Old blue-edge occurrences keep their endpoints and face maps along the
boundary of the neighborhood.

The ordinary cyclic fan needs one V corner per cut face, distinct
actual rim directions and distinct face occurrences. It imposes no
distinctness requirement on the two other true vertex names of an
individual face. In particular a shortcut loop is a valid rim side
when the maintained return is simple in the V-link. The next guarded
reset opens the two selected native target tip pages, whose owners are
unspent. A shortcut between spent directions lies outside this native
material. At the actual working rail all designated lookup rays lie
outside the reserved interval of unopened tip apertures. New shortcut
rays adjacent to these old cut rays preserve this property. Splitting
a middle rail by two such cuts sends the entire unopened interval to
one daughter.

A newly issued shortcut has exactly one used Vab face at birth. A
future target path therefore uses its physical blue edge at most once
at that stage. A forward write retains only a subsequence of the old
physical edges along the previous path to the same target. Its added
prefix and chords use new owner or connector edges. A later transfer
also retains a subsequence of old physical blue edges and adds only its
own fresh shortcut. These facts prove the same multiplicity bound for
this newly born loop even though both true tips can be b. This argument
does not give a multiplicity bound for arbitrary blue loops already
present on several unrelated pages in a different initializer.

## A stationary native interval can become a leaf

Let a nonroot radial station carry a nonempty interval of unconsumed
native targets. Treat its native target-page germs as one slot in the
cyclic order from the incoming tree page. The required condition is
that they constitute one consecutive block after restricting this order
to the incoming page, the structural child pages and its native
targets. Other unused facet germs between those targets are allowed.
This condition follows from the ordered interval representation and
must be checked if another routing scheme has broken its order.

Peel a structural child adjacent to the incoming page in this restricted
order. Preserve the incoming-page bank incident to the entire payload
and all structural children other than the one being promoted. A
structural child can always be selected from one of the two ends as
long as one remains. After the last such peel keep the incoming page
leading to the payload, even though there are no structural children
left. This makes the station a genuine leaf supporting exactly its old
unspent native interval. Each peel uses two tetrahedra. The leaf still
admits the next ordinary native query and its protected tips. In
particular this operation never attempts to delete an unspent native
page.

[The occurrence-level verifier](verify_blue_loop_and_payload_suppression.py)
first removes the three middle directions of a four-edge return. The
resulting single Vbb face contains two different Vb radials and a
degree-two loop. The next ordinary query uses this face in its
three-tetrahedron fan. A later nonroot b direction carries both a
native payload and a structural child. The procedure retains its
incoming page on the exact old payload bank, promotes the child and
executes the remaining queries. All eight writes pass the station
matching, lookup and aperture checks; the final sphere construction
has 347 tetrahedra.

These local operations do not bound the number of promoted children.
If a suppressed group is inserted into an already sealed parent, the
parent's protected separator tokens require their own accounting.

Root independently read the two-face pillow proof, the actual payload
bank selection in radial_branch_transfer.py and the occurrence checker.
Its replay completed all eight writes at 347 cells, including the next
three-sector meridian using the same physical blue loop, the retained
payload leaf and full marked matching. The move is a 0-to-2 insertion;
the restriction against collapsing a true loop edge is irrelevant to
this operation. Actual distinct radial sides, simple return and protected
aperture conditions remain necessary.
