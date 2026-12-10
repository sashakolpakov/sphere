# Private sector owners can merge across a common physical edge

There is an exact relative ball operation behind the proposed sparse-run
reset. It tolerates an opaque red child and imports a blue child whose
upper boundary is an arbitrary disk. The complete construction below still
has a long exterior collar. Its tetrahedron count does **not** establish a
run-only recursive bound.

The native regression is
[verify_sparse_run_owner_merge.py](verify_sparse_run_owner_merge.py). It
uses the actual Regina face maps for every pillow, collapse and Pachner
move. The owner collapse is the same local operation as in
[row-pair-permutations-and-column-rail-contraction.md](row-pair-permutations-and-column-rail-contraction.md),
but here its private-star hypotheses are explicit.

## The initial relative ball and the two different poles

Let \(C\) be a simple \(n\)-edge polygon. Choose \(r\ge1\) blue paths

\[
 B_i=(a_i,\ldots,b_i)
\]

on its rim, with mutually disjoint vertex sets, separated by red
paths of at least two edges. Require at least three blue rim vertices
in total. These guards avoid two-sided polygon cells in the displayed
simplicial charts; a bounded refinement per run supplies them. Write
\(L=\sum_i |E(B_i)|\). Introduce a private vertex \(k_i\) and
replace \(B_i\) by \(a_i k_i b_i\) to obtain a central polygon \(C_R\).
Its length is \(c_R=n-L+2r\). The disk

\[
 D_0=H_R*C_R\ \cup\ \bigcup_i H_i*(B_i\cup b_i k_i a_i)
\]

has \(n+4r\) triangles. All hubs are private. Start with the actual ball

\[
             W*(O*C\cup D_0),                                      \tag{1}
\]

which has \(2n+4r\) tetrahedra. The lower disk \(O*C\) is a literal part
of its boundary. Its edges, affine face maps and any marks there are
protected.

The red subball is \([W,H_R]*C_R\), of size \(c_R\). Replace it by any
ball \(R\) with boundary \(W*C_R\cup U_R\), where \(U_R\) is a disk on
the same rim, omitting \(W,O\), and all additional red vertices are
private. The new outer upper disk is \(U_R\) together with the blue
shield disks. The replacement costs exactly \(T_R-c_R\).

Thus **red uses the pole \(W\), and blue will use the pole \(O\)**.
The two alternating child boundary fans do not both occur at \(O\).
No assumption that \(U_R\) is a fan is needed. Every red tetrahedron
is outside all subsequent operations.

## Isolating the sectors

In the actual link of \(W\), the blue disk

\[
 S_i=H_i*(B_i\cup b_i k_i a_i)\ \cup\ O*B_i
\]

has boundary the four-edge cycle \(O,a_i,k_i,b_i\). Split \(W\) along
this disk: change its corner to a fresh \(X_i\) in \(W*S_i\), and
insert \([W,X_i]*\partial S_i\). This is the standard vertex splitting
relative to the outside of the disk and adds four tetrahedra. All faces
of \(S_i\), including the old \(O*B_i\) faces, retain their exact maps.
The red child is untouched, even if its triangulation is arbitrary.

Each \(X_i\) is an interior vertex. Its whole star is an embedded ball.
Distinct such stars meet only in the single physical edge \(WO\) and its
endpoints. Disjoint blue vertex sets and private \(H_i,k_i\) are part of
this assertion; true equality of backing names alone would not suffice.

## Merging owners and removing the separators

At a common physical \(WO\) edge, make a \(0\to2\) pillow between the
\(X_i\) and \(X_j\) pages. The new \(X_iX_j\) edge has degree two and
can be collapsed. Indeed, after the pillow the intersection of the two
full vertex links is exactly its two-edge link circle on \(W,O\).
There are no further common cells. The link condition therefore holds.
The collapse removes just the two inserted tetrahedra and retargets the
old owner corners. It has zero net cost. The \(WO\) edge can split;
the remaining isolated sectors still share one of its physical
daughters with the merged owner. Merging in cyclic sector order gives
one owner \(X\).

The link of \(OX\) reads

\[
                B_1,W,B_2,W,\ldots,B_r,W.
\]

At each \(W\) separator, the two tetrahedra are

\[
 OXWb_i,\qquad OXWa_{i+1}.
\]

A \(2\to3\) move across their actual common \(OXW\) triangle replaces
them by

\[
 OXb_i a_{i+1},\qquad OWb_i a_{i+1},\qquad XWb_i a_{i+1}.
\]

All five vertices are distinct. The new edge is allowed to be parallel
to an old edge elsewhere; it is a new physical edge. These moves add
\(r\) tetrahedra and preserve the full outer boundary. The resulting
\(OX\) link is the simple polygon \(C_B\) obtained by concatenating
the blue paths with one new connecting edge per gap.

The complete \(X\)-star is

\[
              X*(O*C_B\cup D_B),                                  \tag{2}
\]

where \(D_B\) is a disk omitting \(O,X\). Its exact sizes are

\[
 |C_B|=L+r,\qquad f_2(D_B)=L+5r,\qquad |\operatorname{st}(X)|=2L+6r.
\]

The total isolation, merger and separator cost is \(5r\). No old red
cell, outer face, or old lower spoke is removed. The result is relative
to those cells, so it remains valid when they are glued to a fixed
exterior in a sphere.

## Importing a child with an arbitrary upper disk

Let the blue child be any ball \(B\) with boundary \(O*C_B\cup U_B\).
All its other vertices are private; \(U_B\) is any triangulated disk
with rim \(C_B\), not necessarily a fan. Replace \(2\) by

\[
                   B\ \cup_{U_B}\ z*(U_B\cup D_B),                 \tag{3}
\]

with a fresh \(z\). The cone is a ball, and the union of the two balls
along \(U_B\) is a ball. Its remaining boundary is exactly
\(O*C_B\cup D_B\), with the old occurrence maps. This establishes the
relative replacement without exposing \(D_B\) on the outer boundary.

If \(i(U_B)\) is the number of interior vertices of \(U_B\), its cost
relative to \(2\) is exactly

\[
 T_B+f_2(U_B)-|C_B|=T_B-2+2i(U_B).                                 \tag{4}
\]

Both child interiors survive. The parent's upper disk contains \(U_R\)
and the \(r\) blue shields; it does not contain \(U_B\). In particular
its number of upper interior vertices is \(i(U_R)+2r\), under the stated
private-vertex convention. Each shield contributes its hub \(H_i\);
also \(k_i\), a boundary vertex of \(U_R\), becomes an interior vertex
when the shield is attached. Equivalently,
\[
 f_2(U_{\mathrm{parent}})=f_2(U_R)+L+2r,\qquad
 |\partial U_{\mathrm{parent}}|=n.
\]
This asymmetric inheritance is real, but it
does not by itself remove the remaining collar cost.

## The exact recursive accounting and its scope

Starting from \(1\), the complete count with both opaque children is

\[
\begin{aligned}
T_{\mathrm{parent}}
 &=2n+4r+(T_R-c_R)+5r+(T_B-2+2i(U_B))\\
 &=T_R+T_B+n+L+7r-2+2i(U_B).                                    \tag{5}
\end{aligned}
\]

The upper-disk surcharge in \(4\) can be accounted for exactly throughout any binary tree of compatible replacements. At an internal node \(v\) let \(R(v),B(v)\) be its red and blue children, and let \(i_v\) be the upper disk's interior vertex count. Summing \(i_v-i_{R(v)}=2r_v\) gives
\[
    i_{\rm root}+\sum_{v\ {\rm internal}}i_{B(v)}
           =\sum_{\ell\ {\rm leaf}}i_\ell+2\sum_{v\ {\rm internal}}r_v.
\]
In particular, an interior vertex carried through many successive red children is charged only once, when its upper disk becomes a blue input or reaches the root. With \(n_v,L_v\) the actual rim and blue-path lengths used at each node, the full count telescopes to
\[
 T_{\rm root}=\sum_{\ell\ {\rm leaf}}(T_\ell+2i_\ell)-2i_{\rm root}
          +\sum_{v\ {\rm internal}}(n_v+L_v+11r_v-2).
\]
This identity isolates the per-level cost of retaining the literal rim faces even after all upper-disk surcharges are paid.

The \(n+L\) term is present. It is not part of the upper-interior-vertex
charge in \(4\). Even after both children are installed, each lower
boundary triangle \(Oab\) on a red run is outside both children:
the red child has no \(O\), while the blue child has no interior red
rim vertices. Thus a construction retaining these two child supports
and this literal parent lower fan requires at least
\((n-L)/4\) exterior tetrahedra, since one tetrahedron has at most four
boundary facets. For balanced long runs this is already linear in
the rim length. This is a limitation of the displayed relative
interface, not a claim about general sphere hosts.

The long collars retain two different kinds of local support. For each red
gap from \(b_i\) to \(a_{i+1}\), the old lower tetrahedra plus the new
\(OWb_i a_{i+1}\) tetrahedron form the whole star of one physical
\(OW\) edge. This is \([O,W]*Q_i\), where \(Q_i\) is that gap closed
by its new chord. The different gaps use different physical \(OW\)
edges. This is **protected lower red edge-star stock**, not an exposed
ready tile with a disposable private hub. Its \(W*Q_i\) side is part
of the retained red/bridge interface; \(O\) is shared, and the triangle
from \(O\) to the closing chord abuts the opaque blue child. A relative
change on the exposed \(O*\mathrm{gap}\) sector must also fix that
lateral triangle and all other child interfaces, or explicitly account
for modifying the child. The native red check establishes the full
edge star, its degree and its ball topology; it does not establish
an unrestricted ready-tile operation there.

For each upper blue shield, the whole \(zH_i\) star in \(3\) is
\([z,H_i]*(B_i\cup b_i k_i a_i)\), a genuine ready tile with backing
\(z\) and private visible hub \(H_i\). Thus there are \(r\) protected
lower red edge stars and \(r\) upper blue ready tiles. Neither union
is a single ready fan. Their different interface obligations must
be retained in any future multilevel invariant.

Identifying \(W\) and \(O\) would change these hypotheses. It cannot
simply retain both disjoint opaque children at alternating rim
intervals: their connected link disks would then give disjoint paths
joining alternating boundary intervals in the disk \(\operatorname{lk}(O)\).
This is the ordinary alternating-arcs obstruction. A different
distributed-pole interface or a paid modification of child boundary
charts is required for that route.

## Reproducible verification

Run

```sh
PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=/tmp/tetra-regina-runtime:worklogs \
 /opt/homebrew/bin/python3.14 worklogs/verify_sparse_run_owner_merge.py
```

The default fixtures include one, two and three blue runs, unequal lengths,
stellar subdivisions throughout the red child, and a changed nonfan
red upper disk. They check every native move, the two physical edge
words, the exact \(5r\) count, the full \(X\)-star, its named affine
face maps, and \(3\) with a nonfan blue upper disk. The same unchanged
outside cone closes each final ball to a Regina-recognized sphere.
These finite checks support the relative statement; they do not test
or assert a cheaper recursive construction.
