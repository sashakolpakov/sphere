# Retire both sides of a source, keeping wall tips disposable

In the no-export extraction initializer, give every source s distinct left and right disposable fine guards a_s,b_s. Retire the two-edge path a_s--s--b_s as TWO consecutive class-one coarse edges. Use one class-zero coarse edge per maximal surviving interval, with its inherited fine subdivision. Both permanent outer ends are guards.

The open-strip construction allows adjacent equal coarse classes. Its coarse 2-to-3 replacements occur on different coarse-edge interiors and remain disjoint; their common exterior coarse faces keep the original maps. The subsequent subdivision of the one UV edge is valid for the resulting whole edge link, even when consecutive augmented stations have the same true A or B name. These are distinct physical directions. Alternation of TRUE pole names around that link is not required in a generalized triangulation.

At the middle source s of two consecutive retired edges, T--s is an actual physical edge. Its degree is four; the two adjacent A directions in its link are physically distinct. Neither surviving fine interval contains s, even as an endpoint. All endpoints of surviving intervals are a_s,b_s or permanent end guards. Induction therefore makes every later working-edge wall tip l,r a disposable guard, with no distinguished source among them.

The native [fixed packet audit](verify_guard_bounded_retiring_packets.py) uses class word 0,1,1,0 and fine lengths 3,1,1,4. It closes the parameter ball by the untouched passive AB interval and original end caps. The 53-tetrahedron result is a sphere; the interior source has its single degree-four T spoke; both surviving strips have only guard ends; and the working parent-child edge retains its clean four-cell star and is collapsible.

A visit retiring c sources has q=(c+1)+2c=3c+1 coarse edges. Its surplus is 4q+8=12c+12, and there are at most m visits. Thus total extraction surplus is at most 24m. The same source-minimum tree is obtained: there are still c+1 maximal surviving intervals. The actual completed radial degree becomes

    degree(AU_v) = I_v + 4c_v + 2 + 2d_v,
    d_v <= c_v+1.

Bounded original padding gives I_v<=L(c_v+1), so degree(AU_v)<= (L+6)(c_v+1). The original harmonic connector estimate therefore applies unchanged up to an absolute constant. The original root still has degree four.

There is one row bookkeeping adjustment. At the interior coarse source s, the two A-U-T-s cap occurrences use the same physical red source spoke Ts. They can generate two opposite history arcs around that edge. Keep a bounded first sector and the usual last two sectors fixed to separate these arcs into two edge-simple interval rows. There are only O(m) such splits, and each remaining blue cohort word has multiplicity one. The full-length bank pairing between the two arcs is an ordinary compatible match, not a one-port fold inside one row.

This changes the initializer only. It does not authorize contracting the guard-to-guard wall graph without checking the literal passive source inverse and the actual exterior face maps of that later operation.

Root proposed the two-edge packet and independently checked the
coarse templates: adjacent class-one flips use different pivot
tetrahedra and preserve their common exterior maps; their new
parallel A-V directions are allowed and are not assumed equal.
The middle source remains a coarse station in the UV link, so
subdivision supplies its actual T spoke. Removing both adjacent
fine edges leaves only guards as survivor endpoints. The c+1
survivor count, 3c+1 coarse-edge count and new radial formula
follow from that literal inventory. The tied-minimum source tree
is unchanged. Root read and replayed the fixed packet verifier
to the 53-cell sphere with degree-four source spoke and clean
working edge. The wall-tip freedom is therefore available; a
later guard contraction still needs its own inverse audit.
