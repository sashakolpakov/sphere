# Ordering the face orbits in the flag mother

In the [mother](mother-group-permutation-coordinates.md)
$\Gamma=A_4*_{C_3}S_3$ take any transitive action on $12N$ flags
free on both factors. Put $u=ab$, $v=at$. Call the $N$ regular
$A_4$ orbits packets and the $2N$ regular $S_3$ orbits faces.
Keep the $E$ alternating circuits of $u,v$ as cyclic lists of
visits ($u$ pairs) with transitions ($v$ pairs). Each face occurs
on three transitions in total. Repetitions and lists of length
one are allowed.

Order the faces and choose one trigger transition per face.
Cut the cyclic lists at the triggers. Each resulting path of
visits has a trigger at either end, possibly the same trigger.
Count a path as bad if some internal transition is at least
as late as **both** bounding triggers. Let $B$ count bad paths
plus lists having no trigger.

**Bound.** The number of conjugacy classes of stabilizers admitting
choices with
$$
                         N+B-E+1\le d
$$
is at most $C^N d!$. In the normal-generation sector $E=N+V$
for $V$ vertex residues, giving cost $B-V+1$.

**Proof.** A registration identifies a packet's local $u$ pair
with one visit, including which flag points forward. Number the
flags within each regular packet in fixed local coordinates.
On knowing the two registrations at a transition we know the
face pairing in full. Indeed the two flags there are mates under
$v$, and $v$ inverts $a$, determining all mates on their two
$a$ triples. Conversely, given this pairing, a registration at
any transition of the face propagates to the other side of that
transition along its list.

Place a seed registration at the end of each path incident to
the earlier trigger, either end for a tie. Add one at the other
end of each bad path, and one anywhere on every uncut list.
There are $2N+B$ seeds. In face order, both registrations of
each trigger are available when needed. At the later end of a
good path the seed reaches that end using only faces strictly
earlier than that trigger. This includes the case of equal times.
After all pairings follow, so do all registrations. Repeated
scans for the two available deductions suffice without the order
or the trigger marks.

The seeds connect the bipartite graph on packets and lists.
Indeed a newly determined face pairs packets already connected
through a list. Propagation across such a pairing never merges
components either. The full incidence graph is connected by
transitivity, since the two packets of any face share a list.
Encode a rooted spanning tree of seeds in preorder, ordering
children by their positions at the parent. Give list lengths in
unary with arbitrary starts and orientations, and mark the local
parent, child and other seed positions and the direction bits.
All of this costs $O(N)$ bits as there are $6N$ visits. The
remaining $N+B-E+1$ seed positions on each side are matched by
one permutation. This recovers the action up to simultaneous
naming and proves the bound.

## Using just the order

Let $m_F$ count transitions of face $F$ weakly later than both
cyclic neighbours. Then triggers can be chosen with
$$
                         B\le \sum_F (m_F-1)_+ .
$$
Cut at every such maximum and once at each face having none.
Every list is cut. A bad path would contain an internal maximum
weakly later than both neighbours, impossible. Retain just one
cut per face. Each bad path or uncut list now contains at least
one of the restored transitions, proving the estimate.

## Comparison with triangle orders

In the distinct-residue setting of the
[triangle order bound](ordering-vertex-residues-and-splitting-their-links.md#processing-each-adjacency-once),
that bound is at least as strong. Let $a_F$ count lists whose
latest face is $F$, counted once per list. If the latest face
does not trigger on that list, the list is uncut or a latest
transition lies in a bad path. Thus
$$
                    B\ge E-\#\{F:a_F>0\}.
$$
In reverse order every face with $a_F>0$ introduces a previously
unseen edge. Its end at either corner is isolated among earlier
angles and distinct from the other end at that corner. So the
triangle scores one. The resulting triangle cost is at most
$N+1-\#\{F:a_F>0\}\le N+B-E+1$. The direct registration proof
works also with repeated residues and without any rank or plane
hypothesis.

[Checks of the cuts and reconstruction](verify_ordering_the_faces.py)
