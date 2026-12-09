# Integer enrichment can be priced by bits, without materializing every arc

The lower-bound inverse need not use only a fixed finite palette. It may
also use integer coordinates, provided their TOTAL description cost is
subentropy. This counting observation does not supply those coordinates,
their geometric meaning, or a small transport cost.

## A general forgetful bound

Suppose each ordinary uncoloured triangulation with at most N tetrahedra
has at most cN designated coordinate slots, selected by a fixed finite
mark palette and a bounded local rule. Give slot i a nonnegative integer
w_i. Assume

    sum_i log_2(1+w_i) <= K.

Encode w_i+1 by its standard self-delimiting binary code: write its binary
length in unary and then its remaining binary digits. The code length is
at most 1+2 log_2(1+w_i). Thus all coordinates have total length at most
cN+2K. Parsing uses the fixed slots of the marked triangulation; it does
not require unpriced pointers or an arbitrary ordering of extra objects.

There are at most exp(O(N+K)) such integer decorations. This includes
the fixed finite palette, its finitely many local orientation choices,
and a bounded number of local coordinate types per tetrahedron. Fixing
a representative and its finite flag order for each uncoloured complex
is enough for the bound; no N! simplex-labelling loss is needed.

Consequently an inverse-bearing family with H distinct inputs, outputs
of size <=N and this integer budget gives

    number of uncoloured spheres of size <=N
        >= H exp(-O(N+K)).

The inverse must genuinely recover each input from the triangulation and
the counted data. An unrecorded pairing, permutation, reference graph or
ambient isotopy class invalidates this use of the formula.

## The allowance at the present entropy scale

The balanced source gives log H = Theta(m log g), with the usual fixed-g
lower-order and bin-renaming losses. It would therefore suffice to obtain

    N = a_g m + B_g,
    K = b_g m + D_g,
    a_g = o(log g), b_g = o(log g),

with the constants in the forgetful estimate uniform in g. In particular
N=O(m log log(g+4))+B_g and K=O(m (log log(g+4))^2)+D_g are affordable.
The integers need not be turned into separate geometric gadgets to use
this conclusion.

If a stronger total-weight bound sum_i w_i<=W is available, concavity gives

    K <= cN log_2(1+W/(cN))

(with unused slots padded by zeros). Thus W=O(m polylog(g+1)) together
with the stated N would be sufficient. This stronger total-weight bound
is convenient but not necessary: a direct bit bound can be much smaller
than a bound inferred from a few very large weights.

## Candidate application: carried identity arcs

After splitting and freely fusing all wall axes, the deleted identity
bridges can be represented by noncrossing chords of the wall's equatorial
disk. Receipts supplied an actual relative disk construction for these
chords. Materializing every complementary region costs too many red cores.
An alternative is to retain an explicitly specified normal-arc system
on a two-dimensional carrier and recover source components from its arcs.

For this proposal, all of the following still require proofs:

* A bounded set of local types and integer coordinates determines the
  carried arc system and its connectivity, including gluing at physical
  blue edges with many incident row pages. Counts alone do not determine
  an arbitrary three-dimensional tangle or an unspecified page permutation.
* The carrier and every needed junction/ordering rule have at most O(N)
  bounded local slots, or another explicitly counted description. The
  uncompressed history is not a free supplementary input.
* Shared-turn exchanges carry the system with a suitable TOTAL BIT budget.
  Preserving topology by an unspecified isotopy does not bound coordinate
  growth. A fan can intersect nested chords quadratically, so even initial
  total normal weight is not automatically proportional to chord count.
* Source and branching identity vertices survive. After pruning the
  identity trees, all ports at their essential vertices have total O(m)
  incidence, so fixing those occurrences is a plausible linear allowance;
  the corresponding actual tetrahedron locations still must be supplied.

At a path-stack exchange P*(a,v,c), the three helper tetrahedra retain
the old edges av,vc and relate them to the new ac edge. This is a concrete
possible carrier for order-preserving interval concatenation. Unprotected
identity vertices have degree at most two globally. Those facts motivate
the investigation; they do not establish the required page matching or
the logarithmic coordinate bound.

Root derived the forgetful estimate and recorded the geometric obligations.

## Independent word-agent review of the counting lemma

The self-delimiting estimate is correct. For n=w+1 with binary
length ell, the code consisting of ell-1 unary length bits, one
separator and ell-1 remaining binary digits has length 2ell-1,
at most 1+2 log_2(n). Concatenating in the predetermined slot order
is injective and uses at most cN+2K bits. The number of binary
strings of length at most that bound is exponential in N+K.
Choosing a fixed representative for each uncoloured triangulation
and counting its finite marks introduces only the stated
exponential factor, not a factorial labelling factor.

The total-weight corollary follows by padding to cN slots and
applying concavity. At fixed g, the additive B_g,D_g and the
balanced-word polynomial and g! losses vanish after division
by m. Since both a_g and b_g are o(log g), the retained source
entropy divided by the output size is unbounded as g increases.
Thus the displayed sufficient scales would prove superexponential
cumulative sphere growth if the inverse and geometric budgets
were supplied with uniform constants.

This audit covers the forgetful count and its asymptotic use.
It does not validate a normal-arc carrier, local connectivity
coordinates or transport through the shared-turn exchanges.
