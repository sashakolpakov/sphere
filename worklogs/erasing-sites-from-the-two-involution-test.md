# First returns after erasing singleton cycles in the matching test

Use rightmost-first multiplication. On \(2r\) sites let \(N,N'\) be
perfect matchings, let \(D N=N'D\), and put
\[
                 G=N K N',\qquad F=G D=N K D N.
\]
Take \(c(K)=c(G)=r+1\), \(c(D)+c(F)=r+1\) and the test
\[
 a_i=a_{K i},\qquad a_{N i}a_i^{-1}=a_{D N i}a_{D i}^{-1},           \tag{1}
\]
pinning one a. The arguments only require that there be **no nonzero
rational additive solution after pinning**. In particular they apply
if the presented group is cyclic of order two.

First, \(\langle K,D\rangle\) is transitive. Otherwise any nonconstant
assignment constant on its orbits, translated to vanish at the pin,
is a forbidden solution. Also
\[
            c(K)+c(D)+c(K D)=2r+2,
\]
so the pair is plane in the product convention.

## Erasing leaves

Let X be a set of singleton K cycles with no N or \(N'\) edge
contained in X. If both matchings give trees on K vertices and
\(r\ge2\), take **all** singleton cycles. Indeed an edge
between leaves would be an isolated component. Their internal neighbours
may differ in the two trees. Write I for the nonempty complement,
and \(D_0\) for first return to I. Write
\[
                      p_v=Nv,\qquad q_v=N'v
                      \quad(v\in X).
\]
Both p and q are injections into I. At fixed \(K,N,N',X,D_0\) the
number of passing D is at most
\[
              \sum_{j=0}^{\min(|I|,|X|)}\binom{|I|}{j}.             \tag{2}
\]
The record just marks the sites \(i\in I\) with \(D i\ne D_0 i\).
Each marked site enters X, so there are at most \(|X|\) marks.

For every unmarked i install the arrow \(i\mapsto D_0 i\) and the
paired arrow \(N i\mapsto N' D_0 i\). Every still unknown pair
of arrows has one end of its source edge and one end of its target
edge in X. Moreover these two X ends cannot be mapped to one another,
as the companion arrow would be internal to I. Thus all remaining
arrows are
\[
         Dp_v=\pi v,\qquad Dv=q_{\pi v}
                       \quad(v\in U),                             \tag{3}
\]
for a bijection \(\pi:U\to V\) between **known** subsets of X.
U is the set of X sites with missing outgoing arrow, and V those with
missing incoming arrow.

All arrows within X have now been installed. There is no cycle wholly
in X, by transitivity and the singleton assumption. The directed
paths in X, including isolated sites, therefore have a known bijection
\(\eta\) from starts to ends. Put \(\tau=\eta\pi\), a partial
bijection from U to \(\eta V\). We have the identities
\[
                 D_0 p_v=D(\tau v),\qquad
                 Dv=q_{\eta^{-1}\tau v}.                         \tag{4}
\]
Every terminal in \(\eta V\setminus U\) has its outgoing arrow
installed. Work backwards along every open path of \(\tau\). If
\(z\in\eta V\) has known \(Dz\), its unique predecessor v
is read from \(p_v=D_0^{-1}(Dz)\). Now install both arrows of
(3) using \(\pi v=\eta^{-1}z\). This leaves just the cycles of
\(\tau\), on a known support. There
\[
                        \tau^2 v=\eta q^{-1}D_0 p_v.              \tag{5}
\]

An even cycle of \(\tau\) is impossible. Assign alternating values
\(+1,-1\) to its ends, and at every such end give that same value to
the whole X path ending there. Set everything else to zero. In
additive (1), the pairs whose two X ends are related by an installed
X-to-X arrow hold by constancy on its path. The pairs of (3) involving
these paths hold by sign change. No other pair sees a nonzero
value. The K condition is automatic, and the solution is nonconstant
since I is nonempty. Subtract its value at the pin to get a contradiction.

On a permutation with only odd cycles the square has exactly the same
cycles as sets, with the original step obtained as the
\((l+1)/2\)-th power on each square cycle of length l. Hence (5)
recovers \(\tau\), and then (3) recovers all of D. This proves (2).

The reduced pair \((K|_I,D_0)\) is still connected plane. A K-fixed
site on a nonsingleton D cycle can be deleted by skipping it in D
and KD, losing just one K cycle. Transitivity persists since a
D cycle meeting I merely loses its singleton K vertices. In particular,
if \(s\) is the number of nonsingleton K cycles and all singleton
sites are eligible for deletion, then the number of possible D in the
given names is at most
\[
                             \exp(O(r))\,s!.
\]
Indeed the anonymous reduced plane pair costs linear bits. Its naming
against \(K|_I\) uses a permutation of the s cycles and one cyclic
offset per cycle, whose logarithms sum to \(O(r)\). Apply (2).

## Erasing larger sets

Let X now be **any set of sites** independent in both matchings.
Use first returns \(K_0,D_0\) on I, and suppose \((K_0,D_0)\)
is transitive. At fixed \(K,N,N',X,D_0\) the number of passing D
is at most \(\exp(O(r))\). No restriction on degrees is needed.
This also holds with a factor \((2r)^{O(b)}\) for b components of
the reduced pair.

Supply an anonymous plane copy of \((K,D)\), mark which sites are
in I, and identify its I sites with the known reduced pair. This
costs linear bits plus at most one named image per reduced component
because an isomorphism of connected permutation pairs is determined
by one image. The usual linear encoding of a connected plane pair
can be seen by taking a rooted ordered spanning tree of the bipartite
cycle incidence graph, marking the extra edge ends in its corners
and pairing them noncrossingly in the tree contour. Equivalently the
noncrossing property follows from the cycle equality after contracting
tree edges, since each remaining pair must split a circuit. Mark the
two vertex colours to preserve the roles.

Use the same mark and first-return algorithm through (5). Cycles
wholly in X are now possible. Every arrow of such a cycle is known
from its companion in I. Write Z for the union of these cycles.
Use \(\eta\) only on the remaining paths. Nothing changes in
(3) through (5), but even cycles in (5) are no longer ruled out
individually.

Let W be the remaining cyclic support of \(\tau\), and let
\(L=\tau^2|_W\), now known. In the anonymous copy the paths between
successive I visits are ordered lists of slots. All paths outside W
are individually named, as are all I sites. For each \(v\in W\)
the path just after \(p_v\) is the path with end \(\tau v\),
in the original order. We know its anonymous positions, and in
the named data we know the ordered list with each possible end.
The placement of the cycles in Z need not be supplied.

Here is a precise propagation on W. Use the graph with links
\(K,K^{-1}\) at every site and \(D,D^{-1}\) only on Z. These
four directions are distinguished. This graph is available both
in named data and in the anonymous copy since Z is recognized in
either by cycles missing I. Every component meets a site outside Z
by transitivity of K,D. Thus the image of any identified site
propagates throughout its component, by following the four directions,
including through Z.

On W form a directed graph \(\mathcal A\) using the named paths.
Whenever a slot on the path ending at v reaches a slot on the path
ending at w by a word of the four directions, add an arrow from v
to w tagged with the starting position, the word and the ending
position. Use words of length at most \(2r\), enough for connectivity.
In the anonymous graph use the identical rule, indexing paths by
the v for which they immediately follow \(p_v\). Call this graph
\(\mathcal A_*\). For a fixed tail and tag there is at most
one head. Both directions are available. These graphs are computed,
not transmitted. Their exact identities are
\[
                \tau\mathcal A_*=\mathcal A,\qquad
                \tau\mathcal A=L\mathcal A_* ,                    \tag{6}
\]
with permutations acting on vertex names. They follow simply by
naming the paths under \(\tau\), then applying \(\tau\) again.
In particular tags require no constancy of path lengths along an
L cycle.

Join the underlying undirected links of the two graphs and the
steps of L. Each component of this union is mapped to a component
by \(\tau\). Indeed (6) and \(\tau L=L\tau\) give preservation
of connectivity, and \(\tau^2=L\) gives the reverse implication.
One value of \(\tau\) determines all others in its component by
(6) and commutation with L. For example if \(\tau v=z\), an arrow
from v in \(\mathcal A\) is read in \(\mathcal A_*\) at \(L^{-1}z\)
with the same tag, then its head is acted on by L. Connections through the four directions
to an already named site outside Z and outside the W paths give
that first value for free by tracing from the named site. If an
image component has such a seed, its preimage has one as well,
since \(\tau^2=L\) is known. In fact one can read a preimage
from an image by \(\tau^{-1}=L^{-1}\tau\).

Finally two remaining unseeded components cannot be exchanged.
Give the path sites in one component value 1, in the other value
−1, and the rest outside Z value zero. Extend these constants
through the four-direction components into Z. The extension is
well-defined by the named links and absence of seeds. It is
K-constant. Within a wholly hidden cycle both ends of each D
arrow have the same value and its companion has ends in I. The
same check holds on each hidden path. For (3) the sign changes
as required because \(\tau\) exchanges the two components.
This is again a forbidden nonconstant rational assignment.
Each remaining component is therefore fixed as a set, and a first
image in it costs at most the logarithm of its size up to rounding.
Summing gives linear bits. This reconstructs D and proves the bound.

Both erasure results also apply to the disconnected version in
[two involutions and their conjugator](two-involutions-and-their-conjugator-in-the-flag-mother.md).
Use transitivity and plane equality for K,D from that test directly,
and impose one pin per joint orbit of \(K,N,N'\). The nonzero
rational assignments in the proofs vanish on I before translation.
Every joint orbit meets I by independence of X. Thus a nonzero
assignment remains nonzero after subtracting its pinned value in
each orbit separately, and all differences in (1) are unchanged.
The bound using the number s of nonsingleton cycles still requires
that all singleton sites be eligible for simultaneous erasure.

## Group after the erasure

Return to the single-pin setup. Let X be a subset of singleton K
cycles independent in both matchings. Assume (1) gives the order-two
group and that some edge of N or \(N'\) has both ends in I. In
particular this applies when both projected graphs are trees, all
leaves are erased and there are at least two remaining vertices.
We use the common two-colouring of the K vertices, with every edge
of N and \(N'\) joining opposite colours, proved in the dual test.
In fact it suffices to have a binary solution of (1) nonconstant on
I and no second independent binary solution after pinning.

Extend \(D_0\) by the identity on X to a permutation J. Write
\[
       C=J^{-1} D,\qquad B=J^{-1}N'J=C N C^{-1}.
\]
Each cycle of C consists of one site i in I followed by the X path
after i, if present. Form a graph H with vertices I. Every N pair
is an edge joining the C cycles of its endpoints, with multiple
edges and loops allowed initially. Then **H is a forest**.

Indeed put one letter \(b_u=b_{Nu}\) on each N pair, and require
\(b_u=a_{D u}^{-1}a_u\). This is just (1). Pin an I vertex, which
is allowable by common right multiplication of all a. Eliminate
the a at sites of X along the paths. At a C cycle
\((i,u_1,\ldots,u_l)\) the resulting relation is
\[
             \delta_i=b_{u_l}\cdots b_{u_1}b_i,
             \qquad \delta_i=a_{D_0 i}^{-1}a_i.                \tag{7}
\]
Any cycle in H, including a loop, supports a nonzero binary
solution by setting the b on the cycle equal to one and taking all
surviving a zero. This restores a solution of (1) nonzero on X
and zero on I, contrary to the binary assumption. This proves the
forest assertion.

There is additional order within these trees. Each vertex points
along its first incident edge in the C list. Every edge is selected
at least once since X is independent in N. Thus each tree has one
doubly selected edge, the unique N edge with both endpoints in I
in that tree, and all other choices lead towards it. The same
reasoning works for the last incident edge, since D sends the last
sites precisely to I and sends N to \(N'\). Off the path containing
both distinguished edges, the first and last choices agree, so
such vertices are leaves. In particular each component is a
caterpillar.

### Ordered relations using only the first return

Set \(\delta_i=1\) for \(i\in X\). The group on the remaining a
has **one relator per alternating circuit of N and B**. Start at
any i, take successive steps first by B then by N, and read
\[
                     \prod_{j\text{ along }NB\text{ from }i}
                              \delta_j^{-1}\delta_{B j}.         \tag{8}
\]
Use just one of the two NB cycles in each joint orbit. Taking
the other gives the inverse up to cyclic shift. Both involutions
and all the increments here are known from \(D_0,K,N,N'\).

To prove this, colour the vertices of each tree black and white.
Use the cyclic word \(\delta_i^{-1} b_{u_l}\cdots b_{u_1} b_i\)
at black vertices and its local inverse at white vertices. Place
a marker \(\delta_u^{-1}\) after each black occurrence \(b_u\)
and a marker \(\delta_u\) before each white occurrence \(b_u^{-1}\).
These include the original markers and extra identities only.
Each b occurs exactly twice with opposite signs in different
vertex words. Solving for b and substituting concatenates the two
cyclic words at its occurrences, deleting those occurrences.
The tree remains a tree after contracting the edge, so this continues
to one word. Starting just at the black marker i, the next signed
letter before contraction is indexed by \(C^{-1}i\); crossing
to its mate leads to the white marker \(C N C^{-1}i=B i\).
From the white marker the next crossing leads to the black marker
\(N B i\). Thus all markers in the tree form exactly one circuit
of (8), and all eliminations are valid over any group.

### Two copies of the surviving set

Equivalently double I, with permutations
\[
 \begin{array}{ll}
 A_0(+i)=-i,& A_0(-i)=+K i,\\
 C_0(+i)=-D_0 i,& C_0(-D_0 i)=+i .
 \end{array}
\]
Use a fixed matching \(B_0\) given by the N edges within I on
the positive copy, the \(N'\) edges within I on the negative copy,
and the edges \(+Nv,-N'v\) for \(v\in X\). This depends only
on the original fixed data and X. Require a constant on K cycles,
y constant on \(B_0\) pairs and
\[
                  a_i y_{+i}=a_{D_0 i} y_{-D_0 i}.                \tag{9}
\]
Use one a pin and one y pin per joint orbit of \(B_0,C_0\)
(that is, only one a pin in total).

In fact (8) is equivalent to
\(\delta_i=u_i v_i^{-1}\) with u constant on B pairs and v
constant on N pairs. For then \(\delta_i^{-1}\delta_{Bi}
=v_i v_{NBi}^{-1}\). Conversely start with one v equal to the
identity per circuit and use those equalities around it, extending
v by N and defining \(u_i=\delta_i v_i\). Equation (8) is exactly
consistency. Now \(u_i=v_i\) on X. Thus \(v_i=y_{+i}\),
\(u_i=y_{-D_0 i}\) on I, and deleting X identifies the y labels
on the displayed cross edges. This gives (9). More explicitly,
before deletion use a matching on the two full copies with edges
N and \(N'\) on the respective sides, and join \(+i\) to \(-J i\).
After identifying each such join with its index, the remaining edges
are N and B. At v in X contracting the two steps incident with
the join simply splices the two matching edges. No whole circuit
vanishes by independence. Thus the pin convention in (9) is precisely
the one used for (8).

Both \((A_0,B_0)\) and \((A_0,C_0)\) are connected plane in the
product convention. For the first, before deleting the singleton
vertices, use \(A(+i)=-i, A(-i)=+Ki\) and the separate matchings
on the two copies. The square of their product on the positive
copy is \(K N' N\), with \(c(G)\) cycles. Transitivity follows
from \(K,N,N'\), and the cycle sum is \((r+1)+2r+(r+1)=4r+2\).
Deleting \(+v,-v\) splices a two-site A cycle, reducing the two
separate cycle counts by one each and simply skipping the two
removed sites in the product. This preserves connectivity and
equality. For the second pair the product acts by \(K D_0\)
and \(D_0^{-1}\) on the two copies. Use the connected plane
first-return pair already proved. There are \(|I|-r=c(K|_I)-1\)
joint orbits of \(B_0,C_0\), one per tree of H.

Thus the group after deletion can be read from the surviving
permutation alone, without any ordering of the removed sites.
This calculation does not by itself repeat the same erasure.
The matching \(B_0\) can have edges between the two signs, and
after erasing all original singleton vertices K has no singleton
left. The statement concerns the group for an actual first
return. It does not assert that every permutation satisfying (9)
has an extension.

[Checks](verify_leaf_decode.py) reconstruct hidden sites and compare
the reduced words with substitutions along the trees.
