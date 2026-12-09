# Weighted unit certificates at unbounded valence

The descending-degree argument extends beyond fixed full-rank modules.
It needs only individual rational certificates for the next generator.
This is an unbounded-valence extension of
[adaptive support counting](../adaptive-peripheral-support-count.md),
with a prescribed, decoder-visible elimination order.

Start with a finite-role geometric Whitehead chart of total size L.
Its paired spots encode generators x, of raw occurrence degrees d_x>=1.
The original plane chart, including auxiliary connectors if needed,
has exp(O(L)) possibilities. Auxiliary edges are excluded from all
Whitehead degrees, splices and distances.

Repeatedly choose the first remaining spot of maximum ORIGINAL degree,
using a canonical numbering of the original rooted chart. At its stage,
let r_x be the sum of the residual raw lengths of distinct relators
whose exponent vectors rationally span the unit vector of x. Previously
decoded letters have been erased; no free reductions are made. Set

    E = sum_x r_x log(1+d_x).

**Theorem.** The number of fully registered geometric charts satisfying
E<=B is at most exp(O(L+B)). The rational witnesses, their coefficients,
and a module decomposition need not be encoded. One may allow s flagged
exceptional stages without a certificate at the extra cost
exp(O(s log(L+1))).

**Proof.** The known mate correspondences splice the known raw turns
exactly, so the residual Whitehead graph is determined before the next
mate is named. Every surviving occurrence persists, even if inverse
letters become adjacent or a word has only one remaining letter.
Consequently surviving spot degrees remain their original degrees, and
the residual maximum degree at this stage is at most d_x.

In the turn subgraph of the supporting relators, give each connected
component an arbitrary real potential. The character assigning to a
generator the difference of the potentials of its two spots vanishes
on each supporting word by telescoping. It therefore vanishes on x.
The two spots of x must belong to the same component. They have residual
graph distance at most r_x.

Order all candidate mates by residual graph distance, then by original
spot number. The true mate's rank is at most (d_x+1)^(r_x+1). A
self-delimiting integer code for that rank, followed by its reversing
cyclic phase, costs O((r_x+1) log(1+d_x)) bits. Degrees and the list of
candidates are known to the decoder. The coefficient values and the
relators supporting the certificate are never sent. Record a flag and
an unrestricted spot number at an exceptional stage.

The additional sum of log(1+d_x) is at most sum d_x=O(L). Thus the total
description length is O(L+B+s log(L+1)), including the initial plane
chart and flags. The deterministic ordering avoids a factorial list of
elimination instructions. Standard prefix coding bounds the number of
records by the stated exponential. QED.

## Initial local certificates persist

Suppose each x has an INITIAL certificate of total raw support length
ell_x. Erasing any subset of the other letters projects its same
linear combination to a certificate for x, with no greater raw length.
Therefore

    E <= sum_x ell_x log(1+d_x).

In particular a uniform bound ell_x<=ell gives exp(O_ell(L)) records
at arbitrary generator valence. This requires only a unit-vector
certificate for the distinguished generator. Its supporting relators
need not have full column rank on all names which they use.

For example, suppose a generator x has a designated relator with
exponent vector c_x e_x, c_x a nonzero integer, and raw length at most
ell. A single rational multiple of this relator supplies its certificate.
If this holds for every generator, the geometric records have an
exponential bound with no restrictions on the occurrence multiplicities
or on the noncommutative words of exponent zero inserted in those
relators. Bounded-length systems r_x=x W_x, where every W_x has zero
exponent vector, belong to this sector. Individual such rows need not
form full-rank local modules.

The subfamily r_x=w_x x w_x^(-1) has automatic normal generation.
Every actual simultaneous disjoint geometric realization is therefore
a sphere after all 2-handles are attached and spherical boundaries are
capped. Bounded conjugator length makes the preceding exponential
registration bound apply even with arbitrary high-degree shared letters.
This is a proved sphere sector, not an assertion that all algebraic
assignments have cheap simultaneous realizations. A general r_x=x W_x
system has only the homology certificate without a further group test.

## Comparison with resistance and existing sphere examples

The [resistance theorem](../resistance-in-native-mate-counts.md) already
proves sum log(1+R_x)=O(g) for EVERY native rational homology sphere and
EVERY elimination order, including the version using series resistances.
It does not bound the size of the set of possible mates at those
resistances. A small rational certificate here instead gives a short
actual turn path. Descending degree bounds the number of its possible
endpoints, even though the residual graph need not remain planar.

No estimate E=O(L) is inferred from the resistance product. Low resistance
can come from many parallel routes in a large graph; a path-radius
candidate count is a separate requirement. Likewise integral
unimodularity or normal generation alone does not supply the support
lengths ell_x or r_x.

At bounded valence the initial-certificate corollary is already covered
by the earlier adaptive theorem, which also allows a more flexible
unrecorded witness order. Its layered-sphere and local-replacement
families therefore are not new applications. The new gain here is
removing the degree bound for the weighted, decoder-visible order and
for uniformly short initial unit certificates. No new unrestricted
sphere family with a proved linear E budget is claimed.
