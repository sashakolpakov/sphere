# Counting paired bank records by planar band groups

This is a consequence of the [vertex-link seam code](vertex-link-seam-code-for-handlebody-completions.md). It weakens the geometric target for the lower inverse: actual facet pairings of a recovered 3-manifold are sufficient, but not necessary. The following two-dimensional data suffice.

## The fixed source and the grouping condition

Supply a finite disjoint union of orientable planar surfaces with named, disjoint boundary intervals. Some boundary intervals are partitioned into known half-records. Each half-record has between one and b ports, for a fixed constant b. Pairing two compatible half-records, together with one of finitely many local types, specifies a bijection of their ports and a ribbon band at every paired port interval. A port is used once. The local type determines all attachment orientations. The number of half-records and ports is O(m); the source and its boundary orders are already known to the decoder.

Consider only record pairings for which the completed band surfaces are planar. Call a group local at a stage if at least one of its bands has both ends on the SAME CONNECTED SURFACE COMPONENT before that group is installed. Sharing a vertex name in some ambient complex is not a substitute for this condition.

**Claim.** The number of such record pairings admitting an order with at most j nonlocal groups is at most

    exp(O_b(m)) j!.

Unmarked boundary intervals and final empty boundary contours are harmless. The statement permits multiple boundary contours on each initial connected planar surface. No triangulated 3-manifold filling of this source is assumed.

## Proof from the seam code

First suppose j=0. For each paired half-record choose the corresponding two ports of a witness band in its local order. Mark that port on each half-record; this costs at most b choices per half-record. These are the active ports. Revealing their matching reveals the two entire half-records and a finite local type, hence all the other bands in that group.

Initialize the decoder on EVERY contour of every source component. All true witness pairs already internal to one source component lie on one contour and form a noncrossing partial matching there. Indeed the current surface embeds in the completed planar surface, which can be capped to a sphere; every complementary component of a connected planar subsurface of that sphere is a disk. An uninstalled band with both ends on that subsurface must therefore attach on one boundary contour. Encode the initial partial matchings and queue the other bands of their revealed groups.

Thereafter use exactly the asynchronous corner-band decoder. A queued band consumes no active port. A same-component band splits a contour and creates no new internal witness pair. A band between components joins two contours; exhaust all newly internal true witness pairs, which cross the two old port lists in noncrossing order, and queue the remaining bands of those groups. All actual port identities are known. The Motzkin probability code and the two contour potentials apply unchanged. Each revealed group creates at most b−1 queued bands, so the total number of operations and the sum of all cross-pair counts are O_b(m). The union-mass potential has one mass per initial component meeting a port. Thus the total description has O_b(m) bits.

When the queue is empty all bands of every discovered group have been installed. If a group were missing, the earliest missing group in the original local order would have its witness ports in one component. This contradicts exhaustive decoding. No chronological list was sent.

For general j mark the 2j exceptional half-records and specify their unordered pairing and local types. This costs exp(O_b(m)) j!: selecting the records is exponential and (2j−1)!!≤2^j j!. Install all their bands first. Band attachments at disjoint named intervals specify a fixed surface independent of their execution order, and every partial band surface embeds in the planar final surface. Hence the new source is still planar. Each old local witness remains in one component, since all earlier old bands are present when that group's turn arrives, together with possibly extra exceptional bands. Apply the local code to the remaining groups. The source now has only O_b(m) added bands. Summing over fewer than j exceptional groups is absorbed into the exponential factor.

## Few initial components remove the chronological hypothesis

Suppose the fixed source has k connected components incident with ports. Consider ANY order of the groups in a planar completion. A nonlocal group has no band whose two ends are already in one component at the start of its step. Its first band therefore joins two different components. No band attachment increases the number of connected components. Consequently the number of nonlocal groups is at most k−1 when at least one group exists, and in all cases at most k.

The theorem therefore gives the unconditional fixed-source bound

    number of planar record pairings ≤ exp(O_b(m)) k!.

No original chronological order or locality certificate needs to be supplied for this corollary. It is enough to have the fixed port partition, the specified band groups, planar completed surfaces, and few initial components. Source components with no ports can be omitted.

For the clock scales B=2^h and n=Bh, k=O(B) is affordable: log(k!)=O(B log B)=O(n). An O(n)-size fixed source with O(B) components would therefore give exponential ambiguity even if the individual record ages were entirely unknown. This counts components of the EXTRACTED source after all necessary pre-cuts and template attachments, not the number of true vertex names before that extraction.

## Conditional application to the sphere lower bound

Given a final N-tetrahedron sphere and exp(O(N)) choices of finite markings and allowed frames, suppose one can EXTRACT the preceding fixed source and its O(N) half-record ports from actual final material. Suppose each compatible clock history supplies a planar completion with at most j exceptional groups. Finally suppose the pairing and finite local types determine that history with exp(O(N)) further ambiguity, for example through the [bounded-port reference smoothing](bounded-port-reference-network-inverse.md) and a proved clock readout. Then a final sphere has at most

    exp(O(N)) j!

compatible input histories. This can replace unique recovery of every bank pair or an explicit short path joining every pair of cores.

For a sparse clock family with h^q exp(-O(n)) inputs, q≥c n, and N=O(n a(h)), the resulting logarithmic lower count is at least

    q log h - O(n a(h)) - log(j!).

It is superlinear in N if a(h)=o(log h) and, for example, log(j!)=o(n log h). More generally the displayed difference itself must dominate N. This is a conditional reduction, not a constructed sphere family.

The total size of all actual final vertex links is only 4N triangle occurrences. This makes them possible source surfaces even when individual rails have high valence. One still has to identify the cut patches, the named ports, the finite group attachments, planar completed surfaces, and chronological witnesses. The grouping of ports into each HALF-record must itself be recovered from actual incidences or the permitted exponential advice; an arbitrary partition of distant ports cannot be supplied for free. Vanished large-K tetrahedra are not available final material. Cutting patches may disconnect a link, so a common true pole does not automatically provide a same-component witness. None of these extraction and custody obligations is supplied by the counting theorem.

The upper-bound agent independently checked the bounded-size half-record formulation. A chosen witness port identifies its whole named half-record, and the finite type determines the other at most b−1 queued bands. Initial witnesses are encoded separately on each contour. Front-loaded exception groups have disjoint attachment intervals and all partial surfaces remain embedded in the capped planar output. Hence the general seam bound and the stated conditional fibre count hold. This review does not establish the final-material extraction or the history readout assumed in the application.

It also independently checked the low-component corollary. A group nonlocal at its start consumes at least one component merger even if its first band immediately makes all its other bands local. Contour splits never increase the number of connected surface components. Thus the k! bound needs no chronological hypothesis, with k counted after all pre-cuts and known template attachments.
