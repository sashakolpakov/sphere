# A star of sentinel vertices has an automatic first bank

Use U,V for the intended SECOND-bank returns. Initially U is one
cyclic list of m sentinel letters s_i, and V fixes every sentinel.
Insert g disjoint named pairs a_h,b_h into sentinel gaps, as

    U: s_i -> a_h -> b_h -> old U(s_i),
    V: s_j -> b_h -> a_h -> old V(s_j).

Repeated insertions use the current gap after the chosen sentinel.
Every earlier pair stays adjacent in its respective order. U has one
cycle and V has m cycles, each containing one sentinel. Q=VU^{-1}
has one cycle as well: initially Q=U^{-1}, and adding an opposite
pair only inserts two letters into Q. In particular it does not
create or merge Q cycles, even when the two chosen gaps coincide.
There are n=m+2g edge letters, so the surface genus is g.

For the native suspension take u=U^{-1}, v=V^{-1} and the anchor
return delta=v u^{-1}. Its cycle count equals that of Q, hence it
is full. The native three involutions are those of the
[surface-source construction](triple-involution-surface-source-and-compression-threshold.md),
with this cyclic delta as the anchor order. This produces 4n actual
tetrahedra, not just an abstract return pair.

## The first bank is a handlebody, with precisely F_g left

For each pair perform the O-shore native triangle (b_h,b_h,a_h).
The u interval is the adjacent pair b_h,a_h. Since native v has
v(a_h)=b_h, its interval from b_h to a_h is its whole old v cycle.
The cut is cofacial in all three tests, the third because the starts
agree. It adds y_bh y_ah=1 and a trivial auxiliary. It splits the
pair off u, leaves the old v cycle literally unchanged and adds an
auxiliary v singleton. Delta is conjugated by the transposition of
b_h and the auxiliary, with the removed name becoming a singleton.
Thus all g cuts are legal in any order.

After these relations, each original v cycle reduces to its unique
sentinel s_j: all its adjacent pair products cancel. Hence every
s_j=1. The remaining long u relation is then redundant. There are
no further relations on the g pair generators, so the full group is

    F_g,    w_sj=1,    w_ah=t_h,    w_bh=t_h^{-1}

in the transported E-shore names. All first-bank auxiliaries are
trivial and lie on the other shore. Initially H1 has rank 2g and
finally rank g; since each insertion adds one relator, every one of
the g cuts drops rank by one. Its boundary curve is therefore
nonseparating. Cutting and capping this complete disk system turns
the actual suspension product into a genus-g handlebody, just as in
the [one-vertex case](paired-block-dipoles-with-one-explicit-handlebody-bank.md).
The second shore is still the literal U,V pair above.

## A reciprocal two-handle batch really gives a sphere

More generally suppose the current successful second-bank endpoint
has all words trivial, one U cycle containing every retained sentinel,
and a separate V cycle containing each sentinel. Let

    q_i=U(s_i),   q_j=U(s_j),   i!=j.

Require q_i,q_j to lie in the same actual Q cycle. Add a,b at the
U gap s_i and V gap s_j, with words t,t^{-1}; then add a',b' at
U gap s_j and V gap s_i, with words u,u^{-1}. The earlier successful
schedule lifts through these paired additions by the
[opposite-pair first-return rule](paired-block-dipoles-with-one-explicit-handlebody-bank.md#an-exact-reverse-extension-rule).

Perform these TWO second-bank triangles:

    (a,b,b),    (a',b',b').

Each U interval is its two adjacent inverse letters, with product 1.
Each V interval is the endpoint singleton, with product t^{-1} or
u^{-1}. The two relations kill t and u separately; all new words
are again trivial. The U and V cycle tests are immediate. The Q
test has the following complete arbitrary-block verification.

Write the old relevant Q cycle as (q_i,X,q_j,Y), where either
intervening word may be empty. After the two paired additions it is

    (q_i,a,b',X,q_j,a',b,Y).

The first triangle cuts out [b,a], giving

    (b,Y,q_i,a),      (z,b',X,q_j,a').

The second cuts out [b',a'], leaving the three cycles

    (b,Y,q_i,a),      (b',X,q_j,a'),      (z',z).          (1)

Thus the second triangle is still cofacial, including adjacent old
gaps. No unmentioned auxiliary or cap projection is used.

If the old U cycle is (s_i,P,s_j,R), its surviving large daughter is

    (s_i,z,P,s_j,z',R),

alongside the two small cycles (a,b) and (a',b'). All old sentinels
remain together in their original U order. A V cycle (s_j,W_j)
becomes (s_j,z,a,W_j) plus singleton b; the other becomes
(s_i,z',a',W_i) plus singleton b'. All other old V cycles are
unchanged. Hence the stated sentinel invariant persists.

The two new free generators are killed by two legal nonseparating
compressions. The endpoint is an actual S^3. For a source with m
sentinels and g total paired handles, g first-bank cuts followed by
g certified second-bank cuts give exactly 4m+12g tetrahedra.

## The access restriction is in Q, despite the surviving full U

Formula (1) gives the exact next socket directions:

    U_new(s_i)=z,     U_new(s_j)=z'.

They belong to the new Q TWO-CYCLE (z',z). Every other sentinel's
U-successor remains its old direction and lies outside this two-cycle,
in an old unchanged face or one of the first two cycles in (1).
Thus the batch preserves the full U sentinel cycle but does not
preserve a common Q face for arbitrary later queries. Its two selected
sockets can be used together again; a third socket is not automatically
eligible. Within either remaining daughter Q face, any two currently
eligible sentinel directions can instead support a new batch.

This is a complete local extension theorem with an explicit all-stage
eligibility condition. It does not assert unrestricted repeated access
or a superexponential family. Marked old slots and separate first
returns recover the original star-sentinel source; a fixed root and
finite sentinel/pair roles recover its source and target gap incidences.
Distinct such rooted source data therefore give distinct marked spheres
whenever the certificate exists, and the intrinsic finite-palette
encoding converts these to distinct honest uncoloured spheres.

The [native verifier](verify_star_sentinel_reciprocal_handles.py) checks
the arbitrary-block formulas, the inherited E return table after the
automatic first bank, every native cofacial test, the old-slot inverse,
and Regina sphere recognition on representative cases.

Verification result: all 168 ordered distinct-gap cases with 2 through
8 sentinels pass the exact recurrence. The native cases with sentinel
counts 2,4,6 have respectively 32,40,48 tetrahedra, are valid closed
orientable homology spheres, simplify to one tetrahedron, and are
recognized by Regina as S^3. This checks the O/E naming convention in
addition to the parameter proof above.
