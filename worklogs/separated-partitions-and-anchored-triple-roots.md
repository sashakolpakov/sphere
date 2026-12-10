# Sphere lifts with long monodromy cycles and grouped cube roots

On the four-cube rank-two Johansson base, every noncrossing partition
supported on separated cyclic sites gives a sphere cover, with no
restriction on its block sizes. If \(A_d\) counts the resulting degree-\(d\)
actions on cyclically numbered sheets, then
\[
                  \lim_{d\to\infty} A_d^{1/d}=(1+\sqrt{13})/2.
\]
They give at least \((A_d-1)/(576d)\) unlabelled generalized
triangulations of \(S^3\) on \(24d\) tetrahedra with noncyclic
restricted monodromy. A second construction below has an arbitrary
number of genuine three-cycle root groupings joined in one chain.

## The stabilizer calculation for general permutations

Use \(F=\langle x,y\rangle\), \(u=xy\), \(C=x^{-1}yx\),
\(D=x^2yx^{-2}\) and \(H=\langle C,u,D\rangle\). Fix the full forward
cycle \(u\) on the \(d\) sheets and put \(z=u^{-1}yu\), \(x=uy^{-1}\).
In the free group we have
\[
                   C=yzy^{-1},\qquad E=u^{-2}Du^2=z^{-1}yz .
\]
In particular \(C,E,u\in H\). Write \(c(P)\) for the number of cycles
of the permutation \(P\), including its fixed points. The normalized
cover is connected since \(u\) is transitive. It is a sphere if
\(c(C)+c(Cu)=d+1\). All extreme links are copies of the base spheres.
For this case the filled group is \(K/\langle\!\langle
K\cap H\rangle\!\rangle_K\) for the one-sheet stabilizer \(K\).
[Base and lift criterion](branched-lifts-of-the-four-proper-johansson-sphere-bases.md#the-rank-two-base)

Label oriented Schreier steps by the corresponding loop in the filled
group, using powers of \(u\) to travel from the chosen base sheet to
each initial and final sheet. Every \(H\)-step has trivial label since
its two connecting paths lie in \(H\). All \(u\)-steps thus have label
one. The formula defining \(z\) identifies labels on each oriented
\(y\)-edge with those on its translated \(z\)-edge. If \(y\) fixes a
site, \(E=z^{-1}yz\) transports that loop by conjugation and has label
one, so the fixed \(y\)-loop has label one. The same argument with
\(C\) kills every fixed \(z\)-loop.

If the supports of \(y\) and \(z\) are disjoint, consider any moving
\(y\)-edge. At each endpoint \(z\) fixes the site. The relation
\(E=z^{-1}yz\) kills its label because the two accompanying
\(z\)-loops are already trivial. This kills all \(y\)-steps. Together
with \(u\) they generate \(F\), so the filled group is trivial.
This argument allows all finite permutation orders.

## Exact separated-support count

Select a subset \(S\) of the cyclic sheet set in which no two sites
are consecutive. On \(S\) take a noncrossing partition without singleton
blocks. Let \(y\) cycle the sites in each block in the order opposite to
\(u\), fixing the complement. Then \(y,z\) have disjoint supports
and \(C=z\). The cycles of \(z\) are the same kind of noncrossing
partition, shifted one site. To check the needed Euler identity, put
the \(d\) original sites in order on the boundary of a disk. Connect
the sites of each block by a tree of chords lying in its convex hull. The resulting trees have disjoint interiors. There are \(d-c(z)\) chords, and
each cuts one disk region into two. Thickening each block tree slightly
shows that the boundary intervals of each complementary region form one
cycle of \(zu\): after the forward move, take the preceding member of
its block in cyclic order. Thus \(c(zu)=1+d-c(z)\). The stabilizer
argument proves that the filled triangulation is \(S^3\).

For \(d\ge2\) the numbered action count is
\[
 A_d=\sum_{m=0}^{\lfloor d/2\rfloor}
        \frac{d}{d-m}\binom{d-m}{m} R_m ,
\]
where \(R_0=1,\ R_1=0\) and \(R_m\) counts noncrossing partitions of
\(m\) sites without singleton blocks. For nonempty supports, mark one of
the \(m\) selected sites and count the ordered positive gaps of unused
sites following them. This gives
\((d/m)\binom{d-m-1}{m-1}\), the support coefficient above. The support
and its cyclic blocks are recovered from \(y\).

Opening each block at its least site, continuing it at its intermediate
sites, and closing it at its last site gives a Motzkin word without a
horizontal step at height zero. The stack of open blocks recovers the
partition. In particular \(R_m\le3^m\). For \(m\ge2\), wrapping an
arbitrary length-\(m-2\) Motzkin word between one opening and one closing
gives \(R_m\ge M_{m-2}\). For \(n\ge1\),
\(M_n\ge(3^n-1)/(2(n+1)^2)\), by choosing the non-horizontal sites and
using the central binomial estimate for the Catalan factor. Thus \(R_m\)
has upper and lower bounds \(3^m\) up to a polynomial factor for all
\(m\ge2\). Replacing \(R_m\) by \(3^m\) gives the independence polynomial
of the \(d\)-cycle at activity three. Its value is
\(\lambda_+^d+\lambda_-^d\), the trace of the \(d\)-th power of the
two-state transfer matrix with rows \((1,3),(1,0)\), where
\(\lambda_\pm=(1\pm\sqrt{13})/2\). Omitting \(m=1\) changes this by
only \(3d\), proving the claimed exponential rate.

Each \(y\ne1\) gives \(C\ne1\) fixing at least half the sites, so \(C\)
cannot commute with \(u\). At most \(d\) numberings of the same action
keep \(u\) fixed. An unlabelled triangulation has at most \(24\cdot24\)
cover maps of the construction to the fixed 24-tetrahedron base because the
image and vertex bijection of one source tetrahedron propagate across
every face. Restriction of the map to the long diagonals recovers the
sheet action. [Forgetting the cover marking](noncyclic-sphere-lifts-from-disjoint-partial-matchings.md#forgetting-the-names-and-the-map)

## A chain of genuine triple groupings

Let \(k\ge2,\ d\ge3k+2\), number the sites from zero, and write
\(a_i=i,\ b_i=k+2i\) for \(1\le i\le k\). Take the involution
\[
                    y=\prod_{i=1}^k(a_i\ b_i),\qquad
                    z=\prod_{i=1}^k(a_i-1\ b_i-1).
\]
Call the transpositions \(e_i\) and \(f_i\), respectively. The chords
of \(y\) cross pairwise in the original cyclic order. In \(C=yzy\) the
first chord is \((0,b_1-1)\), and the other chords are
\((b_{i-1},b_i-1)\) for \(2\le i\le k\). Their intervals are disjoint,
so the normalized cover is a sphere.

For the filling, the graph of \(y,z\) consists of the isolated chord
\(f_1\), the two-edge paths \(e_i,f_{i+1}\) for \(1\le i<k\), the
isolated chord \(e_k\), and singleton sites. All fixed loops have
trivial label by the first section. On the isolated chord \(f_1\), both
endpoints are fixed by \(y\), and \(C=yzy^{-1}\) kills the label of
\(f_1\) in both directions. Its translated \(y\)-edge \(e_1\) then has
trivial labels. On the next path the only moving \(y\)-edge is \(e_1\).
Every \(y\)-step there now has trivial label, so \(C\) kills the
\(z\)-steps on \(f_2\) in both directions. Moving to its translate
\(e_2\) and repeating kills all \(e_i\). The group test again gives
\(S^3\).

On each two-edge path \(R=yz\) is a three-cycle. Cubing \(R\) separates
this cycle into three singleton cycles of \(R^3\). Thus \(k-1\) actual
triple groupings survive even though their step-label identifications
are linked in one chain.

In fact a single *prescribed* permutation has exponentially many
such sphere-producing roots. Take \(d=4k+3\), keep \(a_i=i\), and put
\(b_i=k+3i+\epsilon_i\), with \(\epsilon_1=\epsilon_k=0\) and
\(\epsilon_i\in\{0,1\}\) otherwise. The gaps between the \(b_i\) are at
least two, so the same path decomposition and the same noncrossing
argument apply. In all \(2^{k-2}\) cases,
\[
                       R^3=(0,b_1-1)(k,b_k).
\]
Every other nontrivial cycle of \(R\) has length three. In particular
its cycle through \(a_i\) has support
\(\{a_i,b_i,b_{i+1}-1\}\) for \(i<k\). The smaller of its two sites
outside the consecutive \(a\)-run recovers \(b_i\), so all these cube
roots are distinct. Each \(C\) is nonidentity with a fixed site and
therefore has noncyclic joint image with \(u\). The same map recovery
gives at least \(2^{k-2}/(576d)\) unmarked sphere outputs in this
fixed-cube family. The individual noncrossing permutation \(C\) still
varies.

The same proof permits arbitrary distinct
\(b_i\) outside the initial consecutive sites whenever the indicated
chords and their shifts meet only as described and the displayed
\(C\)-chords form a noncrossing matching.
[Native lift checks and count](verify_johansson_separated_partition_lifts.py)
