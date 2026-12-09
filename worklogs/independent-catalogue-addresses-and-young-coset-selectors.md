# Independent catalogue lookup only needs a Young-coset representative

The completed-library cabling argument has an additional freedom: the
lookup port need not sort occurrences **stably**. Occurrences of one
dictionary value may arrive in any order, provided the reflected lookup
uses that same physical registration. This removes an unnecessary order
constraint from the geometric problem, but no subentropy construction
for these weaker selectors is proved here.

## Reusing the complete library

Let D consist of all P=d! permutations of d sites in the fixed order of
the [linear complete catalogue](product-star-matching-spheres.md#routing-the-complete-symmetric-group).
Its joint relative port costs O(dP), rather than the sum O(dP log d) of
separate generic ports. Give each of s source rows a value w_i in D.

An admissible selector is any permutation q of these s rows whose
output list consists of the P consecutive value blocks in dictionary
order. The order within each block is unrestricted. Let A(w) be the
least relative disk-port size over all such selectors, with the actual
two end charts included. There is a port applying the chosen d-site
permutation independently in every original row at total cost

    O(sd + A(w) + dP).

Cable the completed selector with width d. In each output value block,
transpose occurrence and site indices, then cable the completed whole
catalogue with that value's occurrence count. Empty values use one
temporary dummy occurrence and are discarded afterwards. Transpose
back and use the reflected selector, again cabled with width d.
Each physical occurrence keeps its packet index through the catalogue;
reflection therefore restores its original row exactly. This argument
uses the same [additive tube and aperture collars](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order)
as the previous stable-lookup proof. The costs of the two selectors,
all cables, transposes, empty-value slots and end collars are included.

For balanced words with s=Pr and exactly r copies of each value, the
admissible selectors form one left coset of

    H=(S_r)^P <= S_s,

where H permutes positions inside the consecutive target blocks. The
word is recovered from ANY representative q by reading the target
block of q(i). Thus the relevant cost is the minimum geometric cost
in a Young-subgroup coset, not the cost of its distinguished stable
representative. There are exactly s!/(r!)^P different cosets.

For r sufficiently large this logarithmic count is

    s log P - O(P log(s+1)).

If a family of exp(c s log P) such cosets has A(w)<=s a(P)+B(P),
where a(P)=o(log P), then the selectors THEMSELVES already give the
superexponential sphere lower bound, using the ordered-port/dipole
transfer. Fixed target block sizes decode the words without marks
for the individual values. Choose s large enough to amortize B(P).
For the library application, its cost/count ratio is bounded by a
constant times

    [d + a(P) + dP/s + B(P)/s] / log P.

Since log(d!) is asymptotic to d log d, the same criterion gives a
gain there. The dictionary is useful for supplying a requested action,
but is unnecessary for the counting inverse once its addresses are
materially grouped. This extraction applies to an architecture with
an actual ordered grouping interface; it does not posit such an
interface inside an arbitrary joint tangle.

## A full-entropy sector with involutive representatives

There is a concrete reciprocal version of these selectors. Split
n=P^2 t source positions into P consecutive blocks of Pt positions,
where t is even. In each block a independently choose a word w_a
containing exactly t copies of each symbol b in {0,...,P-1}.

For a!=b, pair the kth b occurrence in block a to the kth a occurrence
in block b. Pair consecutive a occurrences inside block a. This defines
a fixed-point-free involution rho. The destination block of each source
position recovers its word symbol, so all choices remain distinct.
Their number is

    [(Pt)! / (t!)^P]^P,

with logarithm n log P - O(P^2 log(Pt+1)). Taking, for example, t=2P
retains (1-o(1)) n log P entropy.

Let L independently stably group every source block by its symbols.
In the resulting coordinates (a,b,k), put

    D(a,b,k)=(b,a,k)       if a!=b,
    D(a,a,k)=(a,a,k xor 1).

Then rho=L^{-1} D L. The fixed D has an O(n) relative port: transpose
the complete P-by-P grid, cable each cell with width t, and make the
consecutive swaps in the diagonal packets. Thus all transport outside
the independent local registrations is linear, including exact end
maps, and b(rho)<=2 b(L)+O(n). This gives a symmetric, fixed-point-free
test family for a new local grouping construction. It supplies no
bound smaller than O(n log P) for the registrations themselves.

## What repeated dictionaries do not yet improve

The existing binary selector proof costs O(s log P). Replacing b
successive independent addresses by one macro-address produces an
alphabet of P^b and s/b macro-addresses. Applying the SAME binary
selector proof charges (s/b) log(P^b)=s log P. Its template preparation
can be amortized, but this displayed addressing charge does not change.
This is a limitation of that construction and accounting, not a lower
bound for geometric selector cost. A useful new geometric move must
improve the Young-coset selector, or avoid that grouping architecture
with a different recoverable interface.

The exact reciprocal formula and its word inverse are checked in
[verify_reciprocal_catalogue_selectors.py](verify_reciprocal_catalogue_selectors.py).

Independent words-agent audit confirms the left-coset convention,
physical occurrence custody through q and q^{-1}, both counts, and
the involution/conjugation formula. For t=2P its entropy loss is
O(1/P) relative to n log P. The audit likewise leaves A(w) unbounded
below the existing generic selector estimate.
