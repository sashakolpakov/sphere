# Fresh disjoint-home handoffs follow one chain of shelf fragments

This concerns a restricted chronological protocol, not arbitrary multi-shelf
routing. It gives a repeatable four-cell handoff and identifies precisely why
that particular protocol does not retain a growing choice rate.

## Physical hypotheses and the handoff

Fix distinct true vertices `p,H,K`, two disjoint sets of sites `X,Y`, and an
initial marker `t` outside these sets. Initially one physical `pH` shelf contains
one occurrence of each member of `X`, and one physical `pK` shelf contains one
occurrence of each member of `Y`. The marker has faces `pHt,pKt` using the same
physical `pt`. Each unused `x in X` has one physical `px` and exactly one
`pHx` lookup among all permitted H shelves; it has no K lookup. Impose the
symmetric condition on unused `y in Y`. Other incident cells are allowed, but
they supply no additional permitted shelf contacts. Their maps are fixed.

The protocol alternates fresh, previously unused outputs from `X` and `Y`.
At an H visit, the incoming `t` and chosen fresh `x` occur on one actual `pH`.

1. Pillow at `pH` between `pHt,pHx`. This adds `tx`, splits the selected shelf
   into two daughters, and supplies `ptx`. Both daughters have an H lookup for
   `x`, using the same unchanged physical `px`.
2. Pillow at `pt` between that `ptx` and a compatible `pKt`. This adds `Kx`
   and supplies `pKx` on the selected actual K shelf, still using the unchanged
   `px`.

The next visit reverses H and K. Each step has four distinct true corners and
adds four tetrahedra. The two-pillow table is the one proved in
[contact propagation](propagating-bin-contacts-across-lookup-edges.md).
Consequently every legal finite history is an actual sphere history, subject
to its stated starting sphere. A final unnecessary export can be omitted.

No additional transports, fresh shelf registrations, or reuse of an output
as a later fresh site are included in this protocol.

## An output reaches both new daughters, but no abandoned daughter

Immediately before a fresh `x` is selected, no earlier operation has split
`px`: central edges have been shelf edges or radials to previously selected
outputs. No earlier operation has created an additional H lookup for `x`.
Its one original H lookup has merely followed one daughter at every earlier
shelf cut.

The selection therefore creates exactly two H contacts for this `x`, one on
each new daughter of the shelf just cut. The export to K does not cut `px`
or add an H contact. When the next fresh `y` is selected on K, its return
export is centred at this `px`. It can use either of these two H contacts.
It cannot use an older abandoned H shelf: no face to `x` exists there on
`px`. Opening one chosen `pHx` at the return leaves the other H daughter
intact; it does not deposit `y` on both daughters.

Inductively, the successive active H shelves form one descending chain in
their binary cut tree. The same holds for K. Choosing either *new* daughter
is genuine freedom. Returning to an older off-chain daughter requires an
additional contact not provided by this protocol.

This proof is about physical edges and actual face occurrences. Agreement
of the true names `p,H` does not identify two shelf fragments.

## The fresh-choice count is exponential

Use the initial marker to cut each home circle into a linear order of its
original sites. At a visit, the unused home sites on the active shelf occupy
one interval of that order. After selecting `x`, the two daughter choices
retain its two complementary subintervals. On the return export the next
foreign marker is inserted at the selected `x` corner. In the shelf word
this is the local substitution `x -> x,y,x`; it puts the foreign marker
at the end gap of the surviving home interval, without reordering it.

Fix the eventual set of `r` selected X sites. At every visit the selected
site must be the leftmost or rightmost of the still-unselected members of
this set. Otherwise selected members would remain in both daughters, and
one would be permanently abandoned. For `r>=1`, the number of possible
X orders is therefore at most

    binom(|X|,r) 2^(r-1).

The symmetric bound holds for `s` selected Y sites. Choices of face banks
and of which empty-side daughter to retain contribute only a fixed factor
per visit: there are at most the two newly created home contacts at the
relevant fresh radial. A variable initial circle origin contributes at most
a polynomial factor in the initial number of sites. Thus the number of
these histories, even if their entire chronology were retained, is at most

    exp O(|X|+|Y|+r+s).

In particular complete fresh traversals do not supply a superexponential
source at their linear geometric cost. This is a count of the stated
protocol's choices, not an upper bound on arbitrary sphere triangulations.

## Exact escape from the hypotheses

If an unused site already has contacts on both original shelves, it may
retain an opposite-shelf contact on an older fragment in addition to the
newly exported contact. The descending-chain proof then does not apply.
The same is true after deliberately adding extra registrations, using
several compatible physical radials, revisiting an old site, or routing
through a multi-shelf network. Those are distinct constructive targets.
The all-grid initializer `C_q*C_q`, in particular, has extensive initial
cross-incidence and is outside this result.

Independent review by the words agent checked the physical return
substitution and the endpoint-elimination count under these hypotheses.
