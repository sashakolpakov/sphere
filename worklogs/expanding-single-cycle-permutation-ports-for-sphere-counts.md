# Expanding ports in a single permutation conjugacy class

Write c=(1,...,g). Number 2g stations in the cyclic order

    A_1,B_1,A_2,B_2,...,A_g,B_g.

Given any permutation sigma on g stations, define rho by

    rho(A_i)=B_{sigma(i)},     rho(B_j)=A_{c(sigma^{-1}(j))}.

Then rho is a single 2g-cycle, since rho^2(A_i)=A_{c(i)} and each
first step exchanges shores. The A-to-B restriction recovers sigma
uniquely. For the ordered ball tangle cost b, including the ambient
triangulation and the boundary terminal charts,

    g+b(rho) is comparable to g+b(sigma)

with absolute constants. Moreover, if the three-matching theta graph
of (1,c,sigma) has uniform edge expansion, the theta graph with fixed
2g-cycle successor and new transport rho also has uniform edge expansion.

## Tangle and expansion proofs

Use separate copies of the port for sigma and its reverse. On the second
copy shift the output indices by one to realize c sigma^{-1}. The two
copies are placed in disjoint disk cylinders. At each outer end, collect
the alternating A and B packets into two blocks (or undo this), and
exchange the two output blocks as required. These changes have O(g)
cost: a stable binary partition is a pair of monotone submatchings
on two sides of a rim, each realized in a linear-size disk chart.
The same applies to a cyclic shift and to exchanging two intervals.
Rim and end charts, the surrounding disk-with-two-holes product, and
their gluings have linear total size. The [disk port constructions](expanding-theta-port-reduction.md)
use these same registrations. Thus the forward bound charges each
original tangle only once per copy. In reverse forget the strands
starting at B, coarsen the two terminal lists, and recover a tangle
for sigma. The fixed interleaved station order is what makes this
inverse independent of extra permutation names.

For a three-matching theta graph, contract every identity edge. Its
quotient on stations has the undirected successor and transport edges
with their multiplicities. The operation changes expansion by at most
absolute factors for these graphs: every contracted part is connected
with bounded size and all degrees are bounded. For a union of parts
the crossing edges agree; for any other cut, every partially occupied
part contributes an internal crossing, and rounding the partial parts
changes the boundary and volumes by at most a constant times their
number. This proves the needed comparison in either direction.

In the quotient for rho contract the adjacent pair A_i,B_i for every i.
The successor edges B_i--A_{i+1} form the old cyclic successor. The
transport edges A_i--B_{sigma(i)} give all old sigma edges, with their
original multiplicities. The other transport edges provide additional
quotient edges. Thus every cut of the resulting graph has at least the
boundary it had in the contracted old theta graph. Applying the same
bounded-part comparison twice gives the expansion assertion.

## Consequence for the sphere count

The [native expander-port reduction](expanding-theta-port-reduction.md)
gives at least S_N/C^N numbered expanding sigma on a common g=Theta(N)
with linear port size. Its cylindrical axial port opens to an ordered
ball by drilling the axis. Conversely an ordered ball port turns into
an axial cylinder at linear cost by capping its terminal sphere by the
edge-join with the terminal rim, routing the two terminal lists to the
opposite poles, and truncating the pole balls; the edge joining the poles
is the axial arc. All end orders survive in the two pole links. Thus
the theorem gives at least S_N/C^N *single cycles* rho on a common
2g with both linear relative port size and uniform expansion. They
also have linear sphere-extension cost in the [original paired-dipole
charts](hamiltonian-dipole-surfaces-as-boundaries-of-theta-neighbourhoods.md).

Conversely an unbounded exponential rate of such linear-size expanding
single-cycle inputs supplies an unbounded exponential rate of sphere
triangulations, by the rooted dipole inverse (or by intrinsic finite
mark encoding). In particular this quite specific class already detects
the unrestricted growth question. The theorem itself does not give
a superexponential count of cheap single cycles.

All rho above are conjugate as individual permutations. The fixed
successor and the ordered ports are part of the data: isomorphism of
the labelled generator action requires simultaneous conjugacy. The
centralizer of the fixed successor has order 2g, and prescribing a
root fixes it pointwise. Thus passing from numbered theta actions
to subgroup conjugacy classes loses at most a factor of 2g.

## An unconditional factorial source of two-Hamiltonian-cycle expanders

Uniform sigma on g slots has an expanding successor-plus-transport
multigraph with probability tending to one. For a set S of s<=g/2
stations let r be its number of cyclic runs and k the number of members
of sigma(S) outside S. The edge boundary has 2r+2k edges, counting
multiplicities. Put delta=1/1000. It suffices to exclude sets with both
r and k at most d=floor(delta s). If d=0 this is impossible.

There are (g/r) binomial(s-1,r-1) binomial(g-s-1,r-1) sets with r
runs: distinguish a run start and specify the positive run and gap
lengths in cyclic order. This is at most twice binomial(s,r)
binomial(g-s,r), since gr/(s(g-s))<=2. For fixed S, its image is a
uniform s-subset. The probability k<=d equals H/binomial(g,s), where
H is the sum of binomial(s,j) binomial(g-s,j) for 0<=j<=d. Thus a
union bound at size s is 2H^2/binomial(g,s).

For d<=m/2, inserting (d/m)^j in (1+d/m)^m gives
sum_{j<=d} binomial(m,j) <= (em/d)^d. Bound H by the product of the
two partial sums to get H<=(e^2 g/(delta^2 s))^(delta s).
For the rounding use monotonicity of z log(e^2 s(g-s)/z^2) up to
delta s. Since binomial(g,s)>=(g/s)^s, the union bound is at most
2(s/g)^(s/2): for this delta, (e^2/delta^2)^(2 delta) is smaller
than 2^(1/2-2 delta). For 1000<=s<=sqrt(g) sum 2g^(-s/4), and
for sqrt(g)<s<=g/2 sum 2 times 2^(-s/2). Both sums tend to zero.

At least (1-o(1))g! distinct numbered rho in the displayed construction
therefore give expanders. Their contracted graph is the union of TWO
Hamiltonian cycles on the same 2g stations. There are at least
(1-o(1))g!/(2g) distinct simultaneous-conjugacy classes. Every such
input has a sphere extension of size O(g log(g+1)) by general ordered
routing and the dipole construction. The [intrinsic finite marking](equal-size-uncoloured-spheres-from-certified-dipoles.md)
makes distinct rooted inputs into distinct honest uncoloured spheres
with a constant size factor. This gives a factorial-size family of
actual spheres carrying the expanding actions at that budget. Some
single tetrahedron count N_g<=K g log(g+1) already contains at
least (1-o(1))g!/[K g log(g+1)] nonisomorphic spheres, by sorting
the injectively encoded rooted inputs by size. If one representative
of each subgroup conjugacy class is required, divide again by at
most 2g. The
log-count and the guaranteed budget are both of order g log g. An
o(g log g) budget on a factorial-size subfamily would give the missing
superexponential lower bound per tetrahedron.
