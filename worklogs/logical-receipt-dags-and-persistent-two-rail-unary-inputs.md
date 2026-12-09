# Logical receipt DAGs and persistent two-rail unary inputs

Old receipt vertices can be logical inputs to later writes. There is an
all-size DAG compiler with a finite-role inverse, and a constant-cost
unary operation that keeps every output available on two fixed physical
lookup rails. Neither result yet supplies a sublogarithmic-cost join of
two independently chosen inputs. That is the necessary additional step
for the entropy source below.

## A layered DAG is a finite-role sphere record

Fix width w>=5, depth L, and a fixed arity 2<=k<=w. There are w logical
inputs in layer zero and w new gates in every later layer. Each gate has
k distinct, unordered parents in the preceding layer. Multiple gates may
have the same parent set; their later uses can distinguish them.

Start from C4*C_w, with working pole U, opposite index pole V, and the
ordered input cycle. Keep U nonlogical. For a gate with parent set S,
choose any actual nonempty s-edge tree in the current U-link meeting
each parent name. It may contain other old logical vertices. Slit the
tree, mark its first receipt auxiliary, and slit the resulting lookup
star on exactly the k parents. Mark this second receipt as the logical
gate. The [two-slit exactifier](antichains-from-unrestricted-trees-in-a-sphere-link.md)
gives exact cost

    2s + 2k.

The new logical gate is adjacent to precisely S among all older logical
vertices. Its other old neighbours are U and the first auxiliary receipt.
All old logical-to-logical adjacencies stay unchanged. Every gate is
adjacent to U, so later gate inputs always have actual directions in the
working link. There is no assertion that their connecting trees are cheap.

Use five vertex roles: initial input, logical phase zero, one or two, and
nonlogical. A layer-j gate gets phase j modulo three. Ignore the edges
within the initial input cycle. Orient every other logical edge from
phase j to phase j+1 modulo three, with initial inputs preceding phase
one. The oriented graph is exactly the requested DAG. Its levels are
recovered from directed distance to the inputs; no numerical layer name
or birth-order list is stored. The unchanged input cycle names the inputs
up to dihedral order. Auxiliary receipts can have arbitrary logical
neighbours, but their role excludes them from this DAG.

For G=Lw gates and chosen current-link tree sizes s_g, the actual sphere
cost is

    N = 4w + sum_g (2s_g + 2k).                             (1)

Only a fixed palette is used, so at size at most N it has at most
5^(4N) vertex-role assignments. Allowing the 2w input-cycle origins and
orientations, X different input-indexed DAGs realized within this bound
give at least X/(2w 5^(4N)) unmarked native sphere types. This is a
counting lower bound for the specified construction, not an assertion
that X grows faster than the cost already proved.

## The DAG source retains logarithmic entropy per gate

Temporarily label the w gates in each layer. There are exactly

    binom(w,k)^(wL)

parent tables. Isomorphisms fixing the input order can permute at most
w! vertices in each later layer. The layers themselves are intrinsic.
Thus at least

    [ binom(w,k)^w / w! ]^L

different DAGs remain after all later gate names are forgotten. For fixed
k>=2, their logarithmic count is

    (k-1)Lw log w - O_k(Lw).

Accordingly a subfamily with exp(Omega(Lw log w)) distinct DAGs and
sum_g s_g=o(Lw log w), including any startup cost, would yield the desired
superexponential sphere lower bound. This needs two independently variable
parent choices. With only one variable parent in the preceding layer,
the logical graph is a forest rooted at the ordered initial inputs. A
plane forest code has only exponential size; fixed anchor edges determined
by the layer do not change that conclusion. Reusing such unary outputs
does not alone provide the displayed two-parent entropy.

This source differs from a list of separately named permutation rows: the
older logical vertices themselves carry the identities needed by later
gates, and the inverse already divides out all within-layer name gauges.
It does not make a grammar pointer into an unpriced geometric connection.

## A unary output remains on two fixed physical rails

Take three distinct nonlogical helpers u,v,x. Maintain physical edges uv
and ux. For every available logical vertex a, require actual lookup faces
uva and uxa using those global edges and one common physical u-a radial.
There may be several lookup occurrences; every retained uv-a occurrence
has a compatible x contact on its own u-a radial.

A tetrahedron u v x a_0 in a fixed seed sphere supplies the initial
condition. For example the boundary of a four-simplex has five tetrahedra
and can designate a_0 as its sole logical vertex.

For any available parent a, perform the following two operations.

1. At vertex u, slit the one link edge v-a using a chosen uv-a lookup.
   This costs two tetrahedra and makes a fresh logical vertex g. The two
   path endpoints are leaves, so neither the physical uv nor the chosen
   u-a radial splits. There are new faces uvg and uag, with one fresh u-g
   radial shared between them. The true logical edge a-g is the data edge.
2. On that same u-a edge, insert a 0-to-2 pillow between its uax and uag
   faces. This costs two more tetrahedra. It creates x-g and a face uxg
   using the unchanged global ux and unchanged u-g edges.

For the second step use the exact
[contact transport lemma](propagating-bin-contacts-across-lookup-edges.md).
Its two new tetrahedra have corners u,a,x,g. They share the faces uxg
and axg. Their four exterior faces replace the two copies of uax and
the two copies of uag. The edge u-a splits into its two complementary-arc
daughters; ux and ug keep their physical identities. Both daughters have
an x contact. Every old uv-a face goes to one of those daughters and
therefore still has the needed x contact. All other old logical inputs
are unaffected. New g has compatible uv and ux contacts on its single
u-g edge.

This proves the induction with exact cost four tetrahedra per unary birth.
The operations create no logical-to-logical edge other than a-g: x,u,v
are helpers. Arbitrary unary parent forests can therefore be grown while
all vertices remain globally available on both rails. Taking the previous
vertex as the parent gives an intrinsically ordered logical chain of q
vertices at size 4q+1 in the five-tetrahedron seed. A root and logical/helper
roles read the chain order, without numerical labels on its vertices.

The routing agent independently checked the physical incidence invariant,
including reuse of a parent after its u-a radial has split. This is an
actual output-registration improvement. Unary forests still have only
exponential unlabelled entropy.

## A third rail, with an important incidence distinction

If the seed also provides vxa on the same v-a radial as uva, after the
preceding two operations apply the analogous transport at v-a between
vax and vag. This costs two tetrahedra and puts g on the unchanged vx
rail. All three global rails uv,ux,vx survive. The uv/ux contacts of g
share ug, and its uv/vx contacts share vg. Repeating with any old parent
maintains those two compatibility conditions at cost six per birth.

The two transports create DIFFERENT physical x-g edges. The ux and vx
contacts therefore need not share one x-g radial. One cannot compose a
further transport using them merely because their true endpoint names
agree. Likewise a multi-input star read can split a global rail; the unary
argument does not restore that rail after such a read. A coupled two-input
protocol must account for precisely those physical daughter incidences.

## A six-cell binary handoff spends one rail and preserves the other

There is a useful exact binary operation once preparations within one
logical layer may be ignored. Let a,b be distinct logical vertices in that
layer. Let u,v,x be distinct nonlogical helpers, disjoint from a,b. Suppose
one physical uv edge has faces uva and uvb, and the u-a radial of the
chosen uva has a compatible uax face on a second physical lookup edge ux.
The second lookup edge may carry arbitrary further inputs.

1. Insert the ordinary two-cell pillow at uv between uva and uvb. It
   creates a new physical a-b edge and the two new faces uab and vab.
   The u-a edge in uab is the unchanged one from the selected uva.
2. Perform the singleton tree slit on the new uab face, using pole u
   and link edge a-b. Its fresh logical vertex g has exactly a,b among
   its old logical neighbours. This step costs two cells and leaves
   u-a unchanged.
3. Insert the contact-transport pillow on that u-a between uax and
   uag. It creates uxg using the unchanged physical ux and ug, for two
   more cells.

The total increment is six tetrahedra. All six cells have four distinct
true corners. Each operation is the stated native sphere-preserving
insertion. The edge ux is never split, and every earlier lookup on it
survives; the new gate g is now available there too. Opening uax at the
last step replaces it by two bank faces with the same physical ux, so
even the selected old a remains available. The only new old-logical to
old-logical adjacency is a-b, within their common layer. It can be ignored
using the three phase roles in the DAG decoder. The new logical gate has
exactly the required two parent edges.

If such preparations join initial inputs, their induced graph is no
longer just the original cycle. Retain the opposite index pole V and
require u,v,x to differ from it. Every opened face then omits V, so its
entire link and the original input order remain literal. Guessing V
costs at most 4N in the inverse; equivalently it can receive one additional
finite role. No assumption that the original cycle remains induced is
needed. Preparations in later layers require no extra ordering data.

The first rail uv has been split into two physical daughters. The final
step does not merge them or place g on every old lookup rail. Thus this
is a proved binary handoff onto a preserved full register, not a repeated
two-register protocol. It isolates the needed additional operation:
replenish the spent register, or otherwise supply another eligible
physical input pair, at sublogarithmic amortized cost.
