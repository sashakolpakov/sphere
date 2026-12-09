# Two independent residual pages in the fully occupied sentinel source

Let m=2s and let tau be a fixed-point-free involution of the m
sentinels, in their fixed cyclic order. There is one handle x_k,y_k
at each sentinel k. The intended E-shore returns are

    U=(s_0,x_0,y_0,s_1,x_1,y_1,...),
    V has cycles (s_k,y_tau(k),x_tau(k)).

The [automatic O bank](star-sentinel-first-bank-and-reciprocal-two-handle-spheres.md)
uses exactly m=2s cuts and leaves F_m, with words
w_s_k=1, w_x_k=t_k, w_y_k=t_k^{-1}. Q=VU^{-1} is one cycle.

Choose one distinguished endpoint i of each pair {i,j}, j=tau(i).
The choice can be made independently for every pair. Perform the s
joint E cuts J_i=(y_i,x_j,s_i). They are legal in any order. Their U
interval contains every letter of the current large U cycle except
x_i; its word is t_i^{-1}. The V interval is (x_j,s_i), with word
t_j. Their relation sets t_j=t_i^{-1}. In Q the selected interval
is the adjacent pair (x_j,y_i), so the large Q cycle remains one cycle
after each cut. Let z_i denote its auxiliary.

## The complete state after the joint cuts

For every distinguished pair (i,j) the words are

    s_i=t_i, y_i=t_i^{-1}, x_i=t_i,
    s_j=1,   x_j=t_i^{-1}, y_j=t_i, z_i=t_i^{-1}.

The large U cycle follows the original sentinel cyclic order, with
blocks i:(s_i,y_i) and j:(s_j,x_j,y_j). Its private cycle is
(z_i,x_i). The three V cycles for this pair are

    (x_j,s_i),    (z_i,y_j),    (s_j,y_i,x_i).

Different pairs have disjoint V cycles. The private Q cycle is
(x_j,y_i). The large Q cycle follows the REVERSED sentinel order,
with blocks i:(x_i,y_j,s_i) and j:(z_i,s_j).

These are literal cyclic words, not first-return projections. Before
the joint cuts, Q(s_k)=x_(k-1), Q(x_k)=y_tau(k), Q(y_k)=s_tau(k).
The displayed words then follow from the actual interval split at J_i.
Every block of the large U has word 1. The remaining group is F_s.

## The two residual choices

**F page:** F_i=(x_i,s_j,x_i). Its U interval is the singleton x_i,
with word t_i; its V interval is the entire cycle (s_j,y_i,x_i),
with word 1. It kills t_i. In U it only splits the PRIVATE two-cycle
(z_i,x_i), leaving the large U cycle untouched. In V it retains its
old three-cycle and adds a singleton. In Q it splits its actual
cycle along the inclusive interval [s_j,x_i].

**U page:** U_i=(s_i,s_i,x_j). Its U interval [s_i,x_j] has word
t_i^{-1}: the starting block contributes t_i t_i^{-1}, all full
intervening unprocessed blocks contribute 1, and the endpoint is
x_j=t_i^{-1}. Its V interval is the entire private cycle (s_i,x_j),
with word 1. It kills t_i. In U it splits the actual large-cycle
descendant along this interval. In V it retains the private two-cycle
and adds a singleton. In Q its equal starts merely conjugate the
old cycle by the transposition of s_i and the new auxiliary: s_i
becomes a singleton and the auxiliary replaces it in the old cycle.

The U_i interval formula remains valid after earlier legal moves:
unprocessed pair blocks are intact and have word 1; fragments from
already processed pairs, and their new auxiliaries, all have word 1.
The two boundary blocks of the selected pair are untouched by other
pairs. F_i's two private intervals likewise remain untouched.

## No cross-page obstruction

Draw the matching chords {i,j} in the original sentinel circle.
Suppose the F chords are pairwise noncrossing and the U chords are
pairwise noncrossing. Chords of different pages may cross arbitrarily.
Then EVERY ordering of all s residual moves is legal.

For the U page, its endpoint occurrences lie in their distinct
sentinel blocks on the large U cycle, in sentinel order. A cut divides
this cycle into two intervals; noncrossing says every remaining
same-page chord has both endpoints in one daughter. F moves only
alter their private U cycles, so cannot change this condition.

For the F page, endpoints s_j,x_i lie in the corresponding distinct
blocks of the large Q cycle, in reverse sentinel order. The same
noncrossing argument applies. A U move only replaces its own s_i by
an auxiliary and isolates that corner. No endpoint of a different
pair's F chord is this s_i. This substitution therefore preserves
cycle membership and cyclic order of every remaining F endpoint.
Each F move's U condition is private, and each U move's Q condition
has equal starts and is automatic. All V conditions are private to
their own pair. This proves independence using actual substitutions.

Each joint move identifies one independent generator, and each residual
move kills one remaining independent generator. Every cut drops H1
rank once and is nonseparating. Both boundary links end as spheres and
the full group is trivial. The native endpoint is S^3 with

    4(3m) + 2(m+s+s) = 16m = 32s

tetrahedra. Old-slot marks recover tau by separate first returns;
finite intrinsic marking gives distinct honest uncoloured spheres for
different rooted sources. This is a sufficient two-page sector, not a
certificate for arbitrary matchings.

The proof also allows an arbitrary matching on a SUBSET of m sentinel
positions. An unmatched sentinel has no x,y pair, is a V singleton,
and contributes its zero-word corner in the large U and Q cycles.
These corners can occur in any intervening blocks in the preceding
argument. For s matched pairs there are 2s handles and the exact size
is 4m+24s tetrahedra. No occupied endpoint of one matching pair is
shared with another; that disjointness is used in the private-V and
cross-page arguments.

The [verifier](verify_star_sentinel_two_page_schedule.py) checks literal
free words, all three cycle conditions, arbitrary interleavings,
the native O/E table, old-slot first returns and Regina recognition.

All 3,444 small certificates, including every endpoint choice and
residual order, pass, as do 200 further interleavings in a four-pair
crossing-star example. Native crossing pairs in both orders give
64-tetrahedron spheres; the four-pair mixture gives 128 tetrahedra.
A sparse two-pair matching on ten sentinels gives 88 tetrahedra.
Every native fixture is valid, closed, orientable, has trivial H1,
simplifies to one tetrahedron and is recognized by Regina as S^3.
