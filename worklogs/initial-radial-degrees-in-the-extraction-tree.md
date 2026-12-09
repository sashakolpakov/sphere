# Actual initial radial degrees of the one-sided extraction tree

This concerns the completed [one-sided extraction and export](one-sided-subregister-extraction-and-late-bin-pooling.md), BEFORE contracting its working tree. It bounds actual physical AU directions, not just abstract tree degrees. The original A pole remains distinct from all working, archive and fine-station vertices, with one A corner in each parameter cell.

Use fixed bounded source padding. Each distinguished source has a short retiring fine edge immediately to its right; the retiring edges are disjoint, and consecutive sources and the two permanent end guards are separated by uniformly bounded fine lengths. A visit v retires c_v>=1 edges. Both ends of its interval survive, giving c_v retired coarse intervals and c_v+1 surviving coarse intervals. Write U_v for its fresh surviving hub, T_v for its archive, and d_v for its direct working-child visits. Each surviving interval with a future source is visited once with old hub U_v; its descendants thereafter use newer hubs. Therefore d_v<=c_v+1.

## Exact tetrahedron inventory

In the [open-strip replacement](open-strip-alternating-hub-split.md), set A=P, B=M, U=W0 and V=W1 in the native names. The cells on the new physical AU_v are exactly:

* one AU_v xy cell on each fine edge of a surviving interval;
* two AU_v T_v endpoint cells per retired coarse interval;
* the two W_old A U_v endpoint caps of the whole visited interval.

If F_v is the surviving fine length at birth, this gives

    degree_birth(AU_v) = F_v + 2c_v + 2.

The extraction-tree incidence proof shows that these are all occurrences of one physical AU_v. The other template cells have no A-U_v edge.

A direct child visit w on ell_w fine edges removes exactly ell_w literal AU_v xy cells. Its replacement has exactly TWO A-corner cells containing the old U_v: the endpoint caps U_v A U_w l and U_v A U_w r. Its other old-U_v caps have no A. Thus the change in the parent's radial degree is exactly -ell_w+2.

The direct child supports have disjoint fine interiors. Let I_v be the total fine length of final inert intervals left with U_v, containing no future source and therefore never visited again. Subtracting the child supports gives

    degree(AU_v) = I_v + 2c_v + 2 + 2d_v.             (1)

For the original working root W the analogous expression is

    degree(AW) = I_root + 2d_root + 2.               (2)

In the full-interval initialization its sole first visit removes the entire original fine strip, so I_root=0, d_root=1 and this degree is four: two initial exterior caps and two first-visit caps.

## Inert padding is local

Every final inert interval is created at a visit and discarded from the logical list immediately because it contains no future source. It cannot cross an earlier retiring edge, since that edge is no longer in a current working interval. It cannot contain an unprocessed source either. It therefore lies between consecutive retired source edges, or in a fixed end gap. Its length is bounded by an absolute padding constant L.

At most c_v+1 such intervals can be created by v. Consequently I_v<=L(c_v+1). Along with d_v<=c_v+1, equation (1) gives

    degree(AU_v) <= (L+4)c_v + L+4 = O(c_v+1).       (3)

No parent-shifted child-weight charge is needed for this padded one-sided scheme. If long inert initial gaps are permitted, their lengths must instead remain in I_v; equation (1) is still exact.

## Export preserves the inventory

An export inserts a pillow at T_v x, subdivides its fresh AB core, and performs the two owner mergers along APx and ABx with pole A. Its new cells involve only A,B,T_v, the disposable x, the fresh export centre and private helpers. None contains a working U_w. Its selected A-direction mergers use AP, Ax and AB, not AU_w. Old cells are retained. Hence every physical AU_w and its degree in (1) survive all exports.

The statement stops before working-tree contractions. Those can identify working tips and alter radial degrees; a contracted working root can have multiple corners in an old cell. The original A pole still has one corner.

The proof is read directly from `sector()` in [the sector verifier](verify_alternating_edge_path_split.py) and the eight cap cells in [the open-strip verifier](verify_open_strip_hub_split.py). It uses no census. The original degree-weighted connector estimate therefore applies to the INITIAL physical radial stock with unshifted weights c_v+1. History accumulated during repeated writes and restorations is a separate cost.

## Full-entropy corollary for actual initial radials

For each bin take the union P_b of its root-to-archive paths in the
original tree. Charge only the working nodes of P_b, including the
artificial root, by their actual physical radial degrees just proved.
Let R_initial be the total charge over bins. With the notation of the
[degree-weighted estimate](degree-weighted-volume-of-bin-connector-trees.md),

    R_initial <= 4g + 2(L+4) Z,
    E R_initial <= 4g + 4(L+4)m(1+H_(g-1)).

Here c_v+1<=2c_v because every visit is nonempty. Thus Markov
selection on Q_0+R_initial retains at least half the balanced words
with both total original path length and total INITIAL physical
radial degree cost O(m log(g+1)). The number of selected words is
at least m!/[2(r!)^g], retaining fixed-g entropy rate log g. The
same upper estimate applies to any smaller original Steiner
connector contained in P_b.

Root independently derived the exact degree formula, then checked
the literal sector and endpoint-cap tables in the two verifiers.
The only A-corner old-hub cells of a child replacement are its two
endpoint caps. A final inert interval cannot cross a retired source
edge, so bounded original padding gives its claimed bounded length.
Exports have no new working-hub corner. This audits the physical
inventory and the probabilistic corollary. It does not price the
new cells accumulated by repeated pooling or restoration.

## Pooling needs no export stage

For exact-link pooling, stop at completed extraction BEFORE every export.
The actual working-tree pages AWU and archive-parent pages AUT already
exist there. Cloning a working radial turns AUT into the required
shadow page U_new U_old T. Pooling never needs an exported ABT page.
Thus all eight-cell exports can be omitted, without changing equations
(1)--(3) or the connector estimate.

This also simplifies the source inverse. Every original passive ABuv
cell and its passive neighbors remain literally untouched; no auxiliary
fine station is identified with B. The marked oriented passive interval
therefore reads the original source order directly. Each protected
archive-to-source spoke survives extraction and subsequent pooling,
with only its archive endpoint undergoing the prescribed bin unions.
The fine source names are never identified. The initial two endpoint
caps may participate in radial operations, but the original passive
AB*I interval and its two marked end stations do not. No passive
interface repair witness is needed.
