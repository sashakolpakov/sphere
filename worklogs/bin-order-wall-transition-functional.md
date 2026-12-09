# The wall cost as variation of child-membership signatures

The [arbitrary bin-order theorem](arbitrary-bin-order-in-clone-first-pooling.md)
separates extraction priority from subsequent pooling order. This note
expresses the number of nontrivial closed wall rows as an exact functional
of the latter order. No subentropy bound on that functional is asserted.

## Rooted connectors and the two kinds of visit

Fix the completed no-export extraction tree. Choose S_b as the union of
root paths to all working parents of archives in bin b. Let C_v be the
set of bin labels represented in the working subtree rooted at v,
including its own archives. A node v is cloned exactly for bins in C_v.

For a working edge e=(p,v), restrict the processing permutation pi to C_p.
The events in this restricted order are exactly:

* F, a full visit, when b belongs to C_v;
* P, a parent-only visit, when b belongs to C_p minus C_v.

There is no child-only visit because the connectors are rooted subtrees.
The preconverted wall updates fuse every P into the active physical axis.
An F closes a nontrivial row precisely when a P has occurred since the
previous F, or since the initial wall if there was no previous F.
Consecutive F events produce trivial closed rows, deleted immediately.
The final unfinished P run remains active; it creates no closed row.

## Exact count

Write pi restricted to C_p as (a_1,...,a_s). The number of nontrivial
closed rows born at e is

    B_e(pi) = sum_(i=1)^(s-1)
                 1[a_i not in C_v and a_(i+1) in C_v].

Every P run ending in F contributes once, at its last adjacent P,F pair.
If such a run has k partial visits, its closed row has exactly k+2 sectors.
This includes a P prefix before the first F. A trailing P run contributes
nothing to B_e because it belongs to the final active row.

The initial archive pole may later acquire the name of an own-bin station
in one closed component. The formula counts physical components at birth;
it does not assert distinct true corners in every eventual closed row.

Let J_p(b) be the set of children v of p for which b belongs to C_v. Summing
the preceding identity over edges and regrouping at their parents yields

    B(pi) = sum_p sum_(a,b consecutive in pi restricted to C_p)
                         |J_p(b) minus J_p(a)|.

This variation is one-sided. Replacing it silently by symmetric difference
would change endpoint terms. If desired, the exact identity for each parent
is

    sum_i |J_p(a_(i+1)) minus J_p(a_i)|
      = (sum_i |J_p(a_(i+1)) symmetric_difference J_p(a_i)|
          + |J_p(a_s)| - |J_p(a_1)|) / 2.

For |C_p|<=1 the sums are empty and zero. The parent endpoint correction
is thus explicit rather than an unspecified per-transition charge.

## What can be optimized independently

Changing pi does not change the original connector sets S_b, the initial
A-radial degrees or the unconverted clone-first cost. It preserves O(m)
non-wall row pieces and compatible non-wall bank runs by fixing the two
sectors incident to each row's own-bin station, wherever that station lies.
The harmonic low-traffic extraction family therefore remains available.

A deterministic favourable choice of pi for each input costs no additional
input entropy: the recovered source order and partition do not require pi.
Its existence and geometric usefulness must still be proved. In particular,
the exact B(pi) identity supplies neither an actual wall bank-run count nor
a bound for all final closed-row lengths.

One sufficient target would be an entropy-rich family with original traffic
O(m polylog(g+1)) and a choice B(pi)=O(m), together with compatible physical
wall interfaces. This is a new independent optimization variable, not an
established estimate. The active guard-forest deletion removes the final
unfinished rows under its separate geometric hypotheses; it does not delete
the B(pi) persistent components counted here.

Root derived the event correspondence and transition identity. The word
agent's independent review follows.

## Independent word-agent review

The rooted-connector correspondence is exact: v is cloned for b
if and only if an archive of b occurs in its working subtree.
Thus C_v is contained in C_p and there is no child-only event.
Deleting bins outside C_p removes events that do not alter this
wall, so the restricted word is the correct clock for its updates.

The preconverted update table increases the active degree from
three by one per P. An F removes its live-XY sector, leaving a
closed row of degree k+2 after k consecutive P events since the
previous F or the initialization. For k=0 that degree-two row is
deleted before any own-archive alias is made. For k>=1 it is a
nontrivial physical component at birth, and the fresh active row
resets the same count. This proves that every maximal P run
followed by F contributes exactly once. Its last P and first F
are adjacent in the restricted word, including an initial P run.
A final P run has no closing event and contributes zero.

For each adjacent pair a,b, the children counted by that P-to-F
transition are exactly J_p(b) minus J_p(a). Regrouping the edge
counts therefore gives the displayed B(pi) identity. The pointwise
set identity

    2 |B minus A| = |A symmetric_difference B| + |B| - |A|

telescopes to the stated endpoint correction, with no missing
initial or final transition. These are birth counts. A later
own-archive alias can change true names on a retained closed row
without changing this combinatorial count; no additional native
deletion or bank-interface estimate follows from the identity.
