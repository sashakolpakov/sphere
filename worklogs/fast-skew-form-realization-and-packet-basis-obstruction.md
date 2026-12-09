# Where the fast one-sided-prefix form can be realized

Let U_ij=1_(i<j), P a permutation matrix, and

    T=PU,       K_fast=PU-U^t P^t.

This is an integral O(g)-addition correction for g! distinct skew forms:
if (PU)_ij=1_(sigma(i)<j), then

    sigma(i)=g+1-i-row_sum_i(K_fast).

The issue is realizing these matrices by recoverable material curves at
the same cost. The natural two-disk packet model does not automatically
do so.

## Fundamental edge cycles have a decisive restriction

Take any orientable ribbon graph, contract a chosen spanning tree, and use
the remaining edge loops as the fundamental cycle basis. Every principal
submatrix of its intersection matrix is the intersection form of the disk
with just that subset of bands. If this submatrix is nonsingular, that
subsurface has one boundary component; its integral intersection form is
unimodular. Consequently every principal determinant is zero or one.

K_fast need not satisfy this restriction. For sigma=(1,3,4,2),

    K_fast = [ 0  1  1  1 ]
             [-1  0  0  1 ]
             [-1  0  0 -1 ]
             [-1 -1  1  0 ].

Its Pfaffian is -2 and its determinant is 4. Thus the entire fast family
cannot be obtained just by selecting a different endpoint order for
ordinary fundamental band cycles. This is an exact integral obstruction,
not a bound on more general short curve bases.

## The natural two-disk packet calculation

Join two vertex disks by one distinguished band c and by 2g further bands
a_i,b_i. At the left disk the cyclic order after c is

    a_1,b_1,a_2,b_2,...,a_g,b_g,

and at the right disk the same two-band packets occur in an arbitrary
order pi, with a_i before b_i within every packet. Orient all bands from
left to right. Contract c to describe the homology basis. The resulting
vertex disk has all the left ends followed by all the right ends, in their
respective packet orders. It is a genus-g one-boundary ribbon surface,
by the consecutive double-band argument.

Put x_i=a_i-b_i and y_i=a_i-c. The x_i have disjoint representatives
turning between the adjacent bands of their packets at each disk. They
are a primitive Lagrangian. With one global sign convention,

    x_i dot y_j=delta_ij,
    y_i dot y_j=(V-U^t)_ij,

where V_ij=1 if packet i precedes packet j at the right disk. This is
exactly the conjugated-order/dominance form from
[the integral-correction reduction](integral-skew-corrections-and-permutation-prefixes.md),
not PU-U^tP^t. Contracting c gives a direct parameter-disk verification:
two y bands cross precisely when their packet orders agree, with the
corresponding sign. All four cross-pairings of an a/b packet with another
packet agree, so their differences cancel in the x rows.

Permuting the right packets therefore keeps the factorial source but
does not supply the fast one-sided-prefix correction in this natural
basis. Treating it as a row permutation of U would miss the other
endpoint registration.

## An algebraic primitive realization exists, but is not yet cheap material

On an ordinary genus-g surface choose a symplectic basis alpha_i,beta_i,
with alpha_i dot beta_j=delta_ij. Define

    x_i=alpha_i,
    y_i=beta_i+sum_j T_ij alpha_j.

Then {x_i,y_i} is an integral basis, since its change-of-basis matrix is
unitriangular, and its y intersection matrix is exactly T-T^t=K_fast.
Each y_i is primitive and can individually be represented by a simple
curve: start with beta_i and band-sum it with the selected disjoint
alpha_j along a tree of joining arcs. Simultaneous low-cost realization
is an additional requirement; individual simplicity does not provide it.

For T=PU, the selected alpha set is one suffix, starting at sigma(i)+1.
The formal suffix registers r_j=alpha_j+...+alpha_g use O(g) additions.
Each y_i then makes one registered access to r_(sigma(i)+1), with the
empty suffix interpreted as zero. But the row permutation has not
disappeared: it is precisely the bijection between the ordered beta
sources and the ordered suffix-register ports.

In a proposed MATERIAL implementation using disjoint access bands, cut
the fixed source and register collars at those bands. Their remaining
cores give the prescribed ordered matching tangle. This extraction has
linear cost in the implementation, and records sigma literally. Hence
this common-register implementation cannot treat the access permutation
as a free wire renaming. It requires the same marked port realization
being sought elsewhere. This conclusion is scoped to that implementation,
not to every possible surface realization of the algebraic basis.

## The immediate mirror-double shortcut has an integral index

In V direct-sum V with the second intersection form reversed, the
diagonal D={(v,v)} and antidiagonal A={(v,-v)} are both Lagrangian.
Their mutual form is 2 times the original unimodular form. Moreover
D+A consists exactly of pairs (u,v) satisfying u=v modulo two, so

    [V direct-sum V : D+A]=2^(rank V).

They are therefore not complementary integral disk bases. Cancelling
their intersection matrices over the rationals or modulo an odd prime
does not give a sphere diagram. This rules out only the immediate
diagonal/antidiagonal construction; a different stabilized construction
would still need an explicit primitive complementary basis and its
material registration.

The fast algebraic family is valid and factorial. The ordinary packet
fundamental basis gives the dominance form instead; the graph-of-T
realization exposes a port permutation; and the naive mirror double
leaves the displayed power-of-two index. None currently gives a cheaper
marked sphere lift, so this route is stopped at these precise gaps.
