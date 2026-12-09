# A permanent sweep away from the highest pending key

In the [forward owner tree](forward_tree_model.py), let the smaller bank continue at the root. Reserve the largest of the \(k\) right keys, \(Y\), for the last write. Every ordering of the other \(k-1\) keys remains available and yields its own matching record.

For an ordinary write at \(x<Y\), the new far owner and centre contain all pending keys greater than \(x\). The new near owner also contains them, through the centre. The near pieces hanging from successive stations along the route to \(x\) occur in increasing key order. At a station an earlier sibling lies below the selected child's entire interval, and the later stations are in that selected interval. The same argument includes a local payload lying below the selected child, or the smaller terminal fragment. The continuing root keeps the near chunk starting at depth zero, which is an initial segment of the smaller keys. All remaining near chunks attach to the near owner. Thus each new nonempty connector has a suffix of the then-pending keys as its entire descendant set. The smallest key in the near owner's suffix depends on the end of the root chunk.

In particular, all three new connectors lie on the current root-to-\(Y\) path, called its spine. An old nonroot off-spine copy never acquires \(Y\) or a fresh connector. Every query consists of an initial common spine segment followed by a possibly empty off-spine suffix. At each ordinary query anchor the last common station at depth \(j\), the first station outside the spine if there is one, and every branching or payload station in that suffix. Include the two native endpoints. The final write at \(Y\) needs only the endpoints.

Write \(D\) for the depth of \(Y\) before an ordinary query. After the query the path to \(Y\) has four edges from the continuing root through the new owner, centre and far owner to the far copy of the last common station. That station is an anchor even when it is the old root or native terminal. The old \(D-j\) edges of its suffix to \(Y\) remain intact, since the query did not enter that suffix. If the old terminal was shared, the greater residual payload stays at its far copy. Thus \(D'=D-j+4\). The final \(Y\) query has common depth \(D\); since the initial depth was zero, total common depth over all \(k\) writes is exactly \(4(k-1)\).

## The unresolved slot count is an exact edge flow

Immediately before a write let \(E\) count edges with both endpoints outside the spine. Let \(U\) count traversed edges of this kind. The suffix rule deletes every such traversed edge. Between consecutive old marks, the intermediate stations have one child and no payload, and both copies prune before the next mark. Any off-path child edge of an off-spine station survives in exactly one copy. Old off-spine copies acquire no new children. Let \(I\) count the child edges in the new state of **copies that just moved from the old spine to outside the new spine**. All their children are now off-spine. Every other new off-spine parent is a copy of a previously off-spine parent, since all new connectors are on the spine. Hence

\[
E'=E-U+I.
\]

The initial and final off-spine forests have zero edges. If \(A\le k-1\) is the number of writes with a nonempty off-spine suffix, the total ordinary fan length is therefore exactly

\[
Q=2k+4(k-1)+A+\sum I.
\]

This accounts for the old edge work even if one high-degree spine station puts many occupied child slots into its off-spine daughter. Bounding the number of departing spine stations would miss those slots. A frozen branching mark can create two fresh spine-to-forest attachments; a later departure can make those attachments internal to the forest again. The formula does not bound their repeated transfers or the number of frozen branching marks.

[`sentinel_owner_routes.py`](sentinel_owner_routes.py) audits the suffixes, spine recurrence, identities of surviving off-spine edges, full edge-flow equality, and matching policy. It records the branching visits, new connector degrees and slot inflow separately. Its `--material` mode executes the same explicit targets and anchors in the native tetrahedral construction, comparing every nonfinal routing tree by a vertex bijection fixing all remaining targets. These checks address the transitions, not the growth rate of the slot inflow.

The native 20-write replay with seed 23 used 155 ordinary fan tetrahedral stations and 15 internal chords. Its common depths summed to 76. Ten writes entered the forest and traversed a total of 29 internal forest edges, equal to the measured 29 units of slot inflow. The two frozen branching visits exercised the suffix rule; the largest observed physical blue-edge multiplicity was two. The reference matching, native spheres and all intermediate tree identifications passed. The 12-write replay with seed 1729 independently gave common depth 44, three forest entries and one internal forest edge, for ordinary fan length 72.

## An entropy obstruction specific to the full suffix sweep

For this precise policy, the number of permutations with at most \(s\) internal chords is at most \(\exp(O(k+s))\). The argument allows two surviving daughters at arbitrarily many frozen stations.

Start a lineage each time a copy of an old spine station first lands outside the new spine. Its continuing copies never return. There are \(O(k)\) births, since only the \(j+1\) old common stations can have newly off-spine copies at a write, and each has at most two. At birth take each of the lineage's \(d\) structural children as one opaque item. If it has a native gap payload, count its individual keys as additional items in their spatial positions. The sum of structural item counts over births is exactly \(\sum I\). At most \(k\) native items are added in total. A key's terminal station can leave the spine only once. Afterwards its unspent native key, including after a gap split, stays at a descendant copy of that off-spine terminal.

A lineage copy carries a contiguous list of its remaining birth items. An access outside the copy does not affect them. On its first access through a structural item, that child edge disappears by the full suffix sweep. Every other structural item stays intact on the bank containing its keys. In particular there is no way to bypass an unaccessed item while taking some of its targets. A local native-key visit consumes that one key and splits the original payload between the banks. In either case the daughters receive exactly the items strictly before and strictly after the consumed item. A daughter with no items prunes. Ultimately every item is consumed, since the run queries every key. Consequently the sequence of choices for this lineage is specified by a single ordered binary tree on its birth items. At any visit, the root of the copy's remaining subtree specifies the chosen item by its inorder index. Interleavings of visits to different copies need no separate code.

Let \(n\) count items at a lineage birth. Its tree has at least \((n-1)/2\) nonleaves. A nonleaf choosing a structural item has another child or a local native payload at its station. It is a mandatory interior suffix anchor on this access, strictly before the chosen child's terminal. A nonleaf choosing a native key is charged to that query. Different structural charges at one query use distinct anchor depths. Summing the bound for all lineages gives

\[
\sum I\le 2(S+k)+O(k),\qquad Q=O(k+S).
\]

To encode the run, first give the Cartesian tree shape of all \(k\) native key queries. This takes \(O(k)\) bits and determines which key is next whenever a native gap is selected. At each write encode \(j\) in unary, then say whether the divergence station supplies a local payload or a side child. For a side child at a nonroot divergence encode its index from the left among structural children. Every earlier child lies below \(x\) and attaches to the divergence station's near copy, which is off the new spine. Each such skipped child therefore contributes one to \(I\) at this write. For divergence at the working root, encode the index from the right instead. Every skipped greater child leaves the continuing root and moves to the far bank. The root gains at most one new owner attachment and at most one forward attachment per write, while its other retained slots are old off-path slots. Thus the total number of skipped greater slots over root divergences is \(O(k)\). These unary codes cost \(O(k+\sum I)\) bits altogether.

Once the decoder enters the off-spine suffix, the stored lineage shapes determine each successive item until a native key is reached. Immediately after each tree update supply the shapes for the newly frozen lineages in a fixed traversal order. Their item counts are known from the new state; ordered binary tree shapes on \(n\) items take \(O(n)\) bits. Induction reconstructs the whole permutation from \(O(k+\sum I)=O(k+S)\) bits. In particular the uniform \((k-1)!\) family requires expected \(S=\Omega(k\log k)\): the number of schedules below a sufficiently small constant multiple of \(k\log k\) is less than half the family for all large \(k\).

The available archive budget includes a linear charge for these internal chords. This fully swept policy, even restricted to any low-cost subfamily, cannot produce more than exponential input entropy in that budget. The result neither lower-bounds the minimum triangulation size of a given record nor applies to policies that retain selected old edges in the off-spine suffix. Such policies do not have the same ordered binary lineage decoder.
