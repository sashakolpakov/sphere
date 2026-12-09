# Signed row conservation supplies disjoint duals for length six

Use [the sphere matching setup](odd-pivot-matching-with-long-opposite-returns.md)
with k>=2 alpha meridians and any number of beta vertex balls. Suppose
every alpha has at most six flags. A simultaneous genuine destabilization
has at least max(0,ceil((k/7-1)/11)) disjoint pivot pairs, regardless of
the opposite widths. All relative reconstruction and native-core costs
are exponential in the original number N of flags. This extends the
prescribed-row matching beyond simply finding a primitive disk for each
bounded return separately.

Call the following incidence of alpha A with beta B available.

* A meets B exactly once.
* A meets B three times and has consecutive slots of B along its native
  circle. The actual subarc between them returns to the same foot of B.
  Surgery on this wave, retaining the subarc of B containing its third
  slot, gives a dual disk as in the matching theorem.
* A meets B five times and the sole other slot is on U. The signed
  coefficients on B,U are opposite units. These beta edges are parallel
  in the beta spine, since their difference is a cycle. After cutting
  off other disks their component is a solid torus, and the two disjoint
  meridian curves B,U divide its filled boundary into two annuli. In
  either annulus the one U endpoint is joined to a B endpoint. Every
  other arc returns to B and cuts a disk off the annulus. Remove the
  union of these disk sides, retaining the annular component adjacent
  to U. Its other boundary follows subarcs of B and of the outermost
  returns. A slight push into this annulus meets the spanning arc
  exactly once, misses all the returns and is isotopic to B on the
  filled torus. This meridian disk also survives regluing the spots.
  The pushed boundary avoids all old beta curves. Its intersections
  with other alphas occur only along the retained portions of B, so
  its width is at most deg(B)+O(1).

Take a maximum matching in this availability graph, of size m. By the
bipartite vertex-cover theorem choose a cover consisting of beta rows
W and alpha columns Z, with |W|+|Z|=m. Delete Z and project the integral
opposite incidence matrix D to rows outside W, reducing modulo two.
Its rank is at least k-1-m: the original k columns have rank k-1.
Every nonzero projected column is a single coordinate vector e_t.
Indeed all native singleton contacts in a surviving column are in W.
An odd outside contact can only be an unavailable triple. It has no
two consecutive slots. Among at most six cyclic places this requires
length six with the triple at alternate places, so the three visits
have the same sign. All remaining slots have the opposite sign.
They cannot be a triple on one other name: that gives a column
divisible by three in the integral graph cycle lattice, whereas a
single alpha belongs to a basis of sphere homology coordinates.
There is at least one singleton among these other slots; all such
singletons lie in W. All their entries in rows outside W are even.
This proves the coordinate assertion, with signed magnitude exactly
three at t.

Choose one such column for each of its b distinct t, so b>=k-1-m.
On these b distinguished rows the diagonal occurrences have total
absolute signed weight 3b. In each chosen column its remaining
occurrences on these rows have total absolute weight at most two,
because a singleton is in W. By the triangle inequality, the vector
sum of the b chosen columns has absolute weight at least b on the
distinguished rows. Use the *native* signs for every column (the
white-minus-black flag count). Every beta circle has an equal number
of black and white flags; the sum of ALL columns is exactly zero in
these coordinates. The other k-b columns can offset at most 6(k-b)
units of absolute weight. Therefore b<=6(k-b) and m>=k/7-1.

Each matched alpha issues at most five conflicts to other assigned
beta names. The induced graph is 10-degenerate, hence an independent
set of at least ceil(m/11) gives disjoint dual disks, exactly as for
length four. Widths are charged to distinct native beta names once.
A cap torus meets at most six outside blue strands, and the total
opposite strand inventory stays O(N). The marked torus inverse and
[the actual cellular core](cellular-sphere-core-after-odd-pivot-matching.md)
therefore apply with six in place of four. The one-step count is
C^N times (k-1-r)! with r the stated number of disjoint pairs.

More generally if only u alphas are short and the other columns have
total flag mass F, apply the matching to those u columns. At most
one dependence can occur before deleting Z,W, so b>=u-1-m. The row
conservation bound becomes b<=6(u-b)+F. In particular m>=(u-F)/7-1.
This last estimate is useful only when the long exceptional flag
mass is sufficiently small. The proof gives no control of that mass
after arbitrarily many destabilizations.

## Independent review

Root checked the three available geometric cases and the signed-matrix
argument. In the five-plus-one case the annular boundary construction
can be realised as disk surgery at the noncrossing returning arcs in
the cut vertex ball; the retained disk has exactly one alpha crossing
and is therefore essential. Its portions away from the chosen beta
follow the selected alpha, so the same conflict graph suffices.

After deleting the vertex cover, an unavailable odd triple must occupy
one parity of a six-cycle. Integral primitivity excludes its alternating
three-plus-three alternative. Thus the remaining mod-two columns are
single-coordinate columns with signed diagonal magnitude three, and
at most two other distinguished-row occurrences each. The native
all-column zero sum then pays their uncancelled mass from the remaining
flag inventory, giving the stated matching and exceptional-mass bounds.
The distinct donor rows justify the linear geometric cost without a
degree bound. This is an audited one-step statement; it does not bound
the later mass in long alpha curves.
