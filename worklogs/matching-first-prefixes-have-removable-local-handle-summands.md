# Matching-first prefixes have removable local handle summands

There is a geometric partial repair of the commuting-bank construction.
It uses a different transposition word from the shortest word used in
[the deck quotient](deck-quotients-of-the-paired-bank-closed-family.md).
Put the disjoint transpositions of the desired partial matching first.
After the incoming planar caps, each of these first events is contained
in a separate bounded-size punctured S¹×S². It can be replaced by a ball
with the same boundary ports before constructing the rest of the word.
Thus these are actual removable connected-sum factors, with a linear
total replacement cost. The companion
[common-wall and sphere-cobordism proof](nonminimal-cheap-halves-have-a-linear-common-wall-chart.md)
now prices the full construction and identifies its residual as
#^(2g)(S¹×S²), with g given below.

## The word and its excess

Work downstairs, with n sites, stationary permutations α=id and β an
involution with m transpositions. The desired final permutation Y is a
full n-cycle. Adopt the multiplication convention

    Y = β T.

Start with the m mutually disjoint transpositions making β. Follow them
by a shortest transposition factorization of T=βY. If c is the number
of cycles of βY, including fixed points, the total length is

    L = m+n-c = n-1+2g,       2g = m+1-c.                 (1)

Here g is the genus of the one-boundary ribbon surface represented by
the cyclic n-site order Y and the partial matching β. Equivalently, the
n-sheet simple branched wall for the complete word is connected, has
Euler characteristic n-L, and has one boundary component because its
boundary monodromy is the full cycle Y. Formula (1) follows from its
Euler characteristic. In particular the right side defining 2g is a
nonnegative even integer. Reversing all cyclic conventions replaces
the displayed permutations by inverse/conjugate forms without changing
these cycle counts.

The two wall surfaces of the complete cheap-half construction therefore
have genus g. They are disks only when g=0. This distinction is essential
below.

## The bounded two-site prefix piece

Consider one transposition (u v) before either site has participated in
another event. Restrict to those two sites. On the A bank the two
stationary end disks are separate, and its one bridge joins their two
cut balls. This half is a ball. On the B bank the two sites already
belong to one stationary disk, and the bridge adds a handle to that
ball. This half is a solid torus. The two lifted walls are disks. Their
literal union is consequently a genus-two handlebody W_uv.

The incoming end page has two A vertex disks, one B vertex disk, and
the four f/g bands. It is a pair of pants. The outgoing page is also a
pair of pants: on this two-site component the event permutation and β
are the same transposition and commute. The remaining boundary consists
of the three annular cuff collars. All these are fixed finite charts;
no distance in the eventual Y order occurs in this local piece.

Attach the incoming cap exactly as in the paired-bank construction:
fill its three cuffs, cone the resulting sphere, and glue its
pair-of-pants portion to W_uv using the existing maps. Its boundary is
now the outgoing pair of pants completed by the three cap disks through
the annular collars. In particular it is ONE actual triangulated sphere.

The groupoid calculation in the deck-quotient note specializes to
π₁=Z: the f bands identify the two A spokes with the B spokes; the g
bands kill the common wall letter; the difference of the two B spokes
remains free. Capping the boundary sphere gives a closed orientable
3-manifold with group Z, hence S¹×S² by prime decomposition and the
Poincaré theorem. The capped prefix piece H_uv is therefore

    H_uv ≅ (S¹×S²) minus an open ball.                    (2)

This use of the closed group is limited to the Z classification. It
does not assert that an arbitrary short generator loop is a standard
core knot or that an arbitrary handlebody complement is a handlebody.

## Relative retirement and continuation

The m prefix transpositions are disjoint. Before the tail, their
pieces H_uv are disjoint; the n-2m unused sites give bounded ball
pieces. Each H_uv has boundedly many boundary triangles and a fixed
finite list of marked outgoing strip and wall ports.

Replace H_uv by the cone on its WHOLE boundary sphere. This is a ball
with the same boundary triangulation and every boundary identification
unchanged. If the continuation is attached only along its outgoing
page and some collars, attach it using exactly the former maps; the
unattached cap disks remain available with their former charts.

This replacement removes an actual connected-sum factor in any eventual
closed connected continuation. Indeed, a copy of ∂H_uv pushed slightly
into its interior is an embedded separating sphere. It separates the
punctured S¹×S² from all later material, regardless of how complicated
that material becomes. The m pushed-in spheres are disjoint. Thus if
the original completed manifold is M and the retired completion is
M_ret, then

    M ≅ M_ret # (#^m(S¹×S²)).                            (3)

There is no surgery-link positioning premise in (3). The separating
spheres come from the bounded prefix pieces themselves. The total
change in triangulation size is O(m); an already supplied continuation
of size C remains of size O(n+C).

## Retaining the matching record

Only finite local data must be transferred inside each replaced piece:
its two tagged outgoing sites, their association to one matched pair,
and the two-site transport from the beginning to the end of the prefix.
Keep the literal boundary ports and install a fixed graph template
joining the two appropriate port collars through a private centre in
the replacement ball. Distinct pieces have disjoint templates. A fixed
subdivision gives this graph and all its port roles as subcomplex data
at constant cost per pair. The template records the transposition, not
an arbitrary permutation of a growing set of ports.

If the decoder uses the final wall's boundary circle, include its
segments through the prefix piece in this template. A two-site event
has only boundedly many such segments and boundary endpoints. Draw the
same finite graph with the same named boundary endpoints in the new
ball; choose its incident-edge roles to distinguish clock segments
from the matching connector. There are only finitely many local port
patterns. Fixed three-dimensional ball charts realize all of them,
including any crossings required by that bounded pattern. The global
clock then has exactly its former abstract continuation and cyclic
order. This does not claim to preserve the original wall surface.

Consequently a supplied continuation which previously recovered the
original site registration still recovers β and the complete word's
first return after retirement. The old interior wall or cap complex
is not asserted to survive literally; the bounded replacement graph
records its needed two-site transport. Forgetting these finite roles
costs at most exp(O(total mesh size)), as usual. No numerical name or
growing colour palette is required.

## The remaining defect

This local factor-removal theorem is not by itself a sphere theorem
for all partial matchings. A nonminimal word has positive-genus walls;
their gluing cannot be inferred from their boundary order. The companion
proof supplies the actual common chart and, independently, fills the
vertical cuff cylinders and cuts at event levels. All resulting time
frontiers are spheres. Its bounded event calculation gives

    M ≅ #^(m+2g)(S¹×S²),       M_ret ≅ #^(2g)(S¹×S²),

with O(n) total cells and the registered matching retained. Equation
(3) continues to hold for arbitrary other continuations, independently
of their topology and cost. For this particular continuation the
remaining task is now explicit: remove the 2g residual free handles
without losing the matching or paying its full registration entropy.
The case g=0 already gives spheres; it alone supplies no claimed
superexponential family.
