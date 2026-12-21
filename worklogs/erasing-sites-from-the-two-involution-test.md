# First returns, involutions and erasing arbitrary leaves

Use the [two-involution test](two-involutions-and-their-conjugator-in-the-flag-mother.md).
On \(m=2r\) sites let \(N,N'\) be perfect matchings, let
\(D N=N'D\), and put, with products acting rightmost first,
\[
                 G=N K N',\qquad F=G D=N K D N.
\]
The numerical conditions include
\[
 o=o(K,N,N'),\qquad c(K)=c(G)=r+o,\qquad c(D)+c(F)=r-o+2.
\]
In particular \(K,D\) form a connected plane pair in the product
convention, meaning transitivity and \(c(K)+c(D)+c(KD)=m+2\).
The test requires the group on the a with
\[
 a_i=a_{K i},\qquad a_{N i}a_i^{-1}=a_{D N i}a_{D i}^{-1},           \tag{1}
\]
one pin per joint orbit of \(K,N,N'\), to have order two. In the
proofs we will specify which additive consequences are used. In
particular, in the single-orbit setup transitivity of \(K,D\) also
follows by using a potential constant on each of their joint orbits.

Fix a hidden subset X with nonempty visible complement I. Let
\(D_0,K_0\) be first returns on I. All bounds below are for fixed
\(K,N,N',X,D_0\) in the given names. In the statements using
rational characters assume I meets every joint orbit of \(K,N,N'\).

* If X consists of singleton K cycles then there are at most
  \(\exp(O(m))\) possible D, without any restriction on the matchings
  between hidden sites. This uses only rational rank. If the binary
  nullity after pinning is one and the binary colouring is nonconstant
  on I within some orbit, the bound improves to \(4^r\).
* Suppose each row \((i,Ni,Di,DNi)\), counting occurrences, has
  at most two hidden sites. Then for singleton K cycles in X the
  only record needed is which sites in I enter X, giving at most
  \[
           \sum_{j=0}^{\min(|I|,|X|)}\binom{|I|}{j}               \tag{2}
  \]
  choices. For arbitrary X under the same row condition the bound is
  \(\exp(O(m))m^b\), where \(b=o(K_0,D_0)\). These two results only
  require rational rank. The row condition holds, for example, for
  every X independent in both matchings.
* For general X, write t for its size, q for the number of K cycles
  wholly in X, and u for the number of joint \(K,N,N'\) orbits wholly
  in X. The bound \(\exp(O(m))(t-q+u)!\) follows at binary
  nullity one. Up to simultaneous naming, including the action of
  automorphisms on the wholly hidden orbits, the u term disappears.
  A more intrinsic parameter below can be smaller.

For example, in the single-orbit case erase all singleton K sites,
provided some other sites remain. The reduced pair \((K|_I,D_0)\)
is connected plane. Deleting a K-fixed site on a nonsingleton D
cycle skips it in D and KD, losing one K cycle. Transitivity persists
because every D cycle meets I, and the removed sites have no other
K neighbours. Thus if s is the number of nonsingleton K cycles, all
D for fixed \(K,N,N'\) together number at most \(\exp(O(m))s!\).
An anonymous plane pair costs linear bits. Its naming against the
known rotation \(K|_I\) uses at most a permutation of s cycles and
one cyclic offset each, whose logarithms sum to \(O(m)\).

## An incidence graph that uses the first return

Extend \(D_0\) by the identity on X to J, and put
\[
         C=J^{-1}D,\qquad B=J^{-1}N'J=C N C^{-1}.                 \tag{3}
\]
Although C is unknown, B is known. Each C cycle consists either
of one visible i followed by the hidden path after i, or of a D
cycle wholly in X. Let H have C cycles for vertices, an edge for
each N pair, and cyclic order C at the vertices. Allow loops and
parallel edges. Put \(h=o(C,N)\) and \(\lambda=r-c(C)+h\), the
cycle rank of H.

**Recognition of tree components.** If a component of H is a tree
or has just one cycle of odd length, its sites form a single joint
orbit of N and B. To check this, remove a leaf site j and its mate
\(v=Nj\), skipping v in C. Apart from the one-edge tree case,
\(Cv\ne v\). In the two matchings the deletion shortens
\[
                            Cv\ -\ j\ -\ v\ -\ Bv
\]
to the single B edge joining its ends, since \(Bj=Cv\) and
\(Bv=CNC^{-1}v\). Thus the orbit count stays the same. The last
edge of a tree has \(N=B\). After removing all leaves from a
unicyclic component of cycle length l, C is a matching, N and C
alternate on \(2l\) sites, and \(NB=(NC)^2\). For odd l this still
has two cycles of length l interchanged by N. The argument includes
a loop and the parallel pair of matching edges on two sites.

Consequently if H is a forest, given N and B the number of C is
at most \(4^r\). Work separately on each known orbit of size \(2l\).
A tree with l edges, vertex rotations and one distinguished dart is
an ordered rooted tree, so admits a code of \(2l\) bits by the
depth-first traversal. Root at the least site of the given orbit.
From the tree reconstruct anonymous C and N and compute the
anonymous B by (3). Identifying the distinguished dart determines
the entire naming by simultaneous propagation with N and B.
This also gives an exponential count for trees and odd unicyclic
components together. In a unicyclic component cut a cycle edge
into two edges to new leaves. Encode the resulting tree with its
root at the least original site. Mark the two new leaves, rejoin
their opposite ends, and then propagate as before. All extra
choices cost \(O(l)\) bits per component.

For any H one gets the bound
\[
                         \exp(O(m))\lambda! .                \tag{4}
\]
Indeed cut \(\lambda\) edges outside a spanning forest into two
edges to fresh leaves each. Mark the cut N pairs \((i,Ni)\) and
their image B pairs \((Ci,CNi)\) with two bitmaps. Pair the two
marked sets at cost \(\lambda!\) and send one orientation bit
per cut. C extends by fixing the new
leaves. Thus the new N and B are known exactly, with \((Ci,CNi)\)
in B split to the same two fresh leaves in the specified order.
Use the forest decoder and erase the added sites.

## Rank on hidden paths

Introduce one b per N pair, with
\[
                          b_i=b_{Ni}=a_{Di}^{-1}a_i.
\]
This is equivalent to (1) over any group. For every C cycle
\((i,u_1,\ldots,u_l)\) with visible i, multiplying along the
original D path gives
\[
             \delta_i=b_{u_l}\cdots b_{u_1}b_i,\qquad
             \delta_i=a_{D_0 i}^{-1}a_i.                          \tag{5}
\]
On a hidden D cycle the reversed product is one. Temporarily drop
the K equations on hidden sites and set all visible a to zero in
the additive version. The equations on b then have the ordinary
unsigned incidence matrix of H, one row per C cycle and one column
per N edge, with a loop counted twice. Every solution extends
uniquely along the hidden paths, with one extra free a per wholly
hidden D cycle.

For X consisting of K-fixed sites, transitivity excludes wholly
hidden D cycles. The K equations hold automatically. A nonzero
assignment here is nonconstant in at least one joint orbit because
I meets each one. Subtracting a constant per orbit preserves (1)
in the additive version, so the rational incidence matrix has
independent columns. A connected graph with this property has at
most one cycle, which if present must be odd by the alternating
sign relation on an even cycle. This proves the first exponential
claim by recognition. Over the binary field any cycle gives a
nonzero solution vanishing on I. If there is a solution nonconstant
on I within some orbit and binary nullity one after pinning, this
is impossible. Hence H is a forest in that case. In particular the
colouring changing on both matchings from the dual test is sufficient
when some matching pair is wholly in I.

For arbitrary X let z count the wholly hidden D cycles. The binary
incidence matrix has nullity \(\lambda\). Reinstating K costs at
most \(t-q\) dimensions, since one K cycle contained in X requires
one fewer equality than its size and a partially hidden cycle only
requires its hidden positions to vanish. The remaining dimension
cannot exceed \(u+1\), allowing constants on wholly hidden joint
orbits and the single binary character. Thus
\[
                    \lambda+z\le t-q+u+1.                       \tag{6}
\]
Here no assumption on which orbits meet I is needed. Apply (4),
absorbing a polynomial into the linear exponential. One can also
read \(\lambda+z\) as the cycle rank on r vertices indexed by N
pairs and edges indexed by \(x\in X\), joining the pairs of
\(D^{-1}x\) and x. Indeed the connected components are precisely
those of H, and \(c(C)=|I|+z\).


## Cancelling the hidden-orbit factorial

Take any X, allowing entirely invisible joint orbits. At fixed
\(K,N,N',X,D_0\) the number of D, **up to renamings fixing every
visible site**, is at most
\[
                         \exp(O(m))(t-q)! .
\]
For a fixed forest excess \(\lambda\) one also gets
\(\exp(O(m))\max(\lambda-u,0)!\). In fact the automorphisms
of the fixed triple supported on the wholly hidden joint orbits
have order at least \(u!\exp(-O(m))\). To see this, the ordered
lists of their anonymous isomorphism types cost linear bits in total.
On each orbit use the doubled plane pair described below, marking
the positive and negative sites. The cycle equality on the double
holds on every orbit since the global equality is the sum of the
upper bounds for the individual orbits. The marks recover K by
squaring the doubled rotation and distinguish N from \(N'\).
Permuting equal types gives the claimed order, since if the
multiplicities are \(u_j\), the multinomial
\(u!/\prod_j u_j!\) is bounded by the number of ordered lists.
In the all-singleton case each hidden type is just an alternating
cycle, determined by size.

These automorphisms fix J and preserve each condition on D. The
stabilizer of a given D has at most m elements by transitivity of
\(K,D\). Divide (4) by this group order up to that polynomial
factor. Use (6) and
\((k+u)!/u!=\binom{k+u}u k!\) to obtain the assertion.

In particular one may erase **all** singleton K sites at linear
exponential cost in simultaneous classes, including disconnected
examples. More generally suppose an X with given parameters
\(q,\lambda\) exists. There are at most
\[
          \exp(O(m))\,\frac{(c(K)-q)!\,\lambda!}{o!}
          \ \le\ \exp(O(m))\max(r+\lambda-q,0)!
\]
simultaneous classes. Indeed encode the fixed triple anonymously
by the list just used, send X by a bitmap and take an anonymous
plane pair \((K,D)\) with I marked. Naming its reduced K cycles
against \(K_0\) costs at most \((c(K)-q)!\) and a cyclic offset per
cycle whose logarithms sum to linear size. This gives the named
\(D_0\), so (4) applies. Since existence of such an X is invariant
under all automorphisms of the fixed triple, divide the resulting
named bound by \(o!\exp(-O(m))\) using the same stabilizer argument.
There is no requirement to preserve the individual X for this last
division. The inequality uses \(c(K)=r+o\). The argument even
permits empty I in (3) through (6) and the counting statements of
this section, taking J to be the identity and omitting the names
of the empty return. The rational arguments still need I meeting
each orbit.

## A bitmap when each row has at most two hidden occurrences

Mark the set \(V=\{i\in I:Di\in X\}\), of size at most \(|X|\).
For unmarked i install \(Di=D_0i\) and \(DNi=N'D_0i\).
Every entirely hidden arrow is now known. Indeed both occurrences
of its companion arrow are visible by the row assumption. More
generally, this part of the argument works if the list of all
remaining entirely hidden arrows is supplied, at an added cost of
\(O(w\log m)\) bits for w exceptions.

The internal arrows in X consist of cycles and paths, allowing
isolated sites as paths. Let E be the set of path ends. Define
\(\rho\) to fix I and agree with the internal arrows, closing each
path by sending its end to its own start. The only missing information
is an involution \(\Psi\) exchanging V with E and fixing every other
site. Pair a visible v with the end of the path entered by D at v.
Then
\[
        D=J\rho\Psi,\qquad
        M=(J\rho)^{-1}N'J\rho=\Psi N\Psi.
\]
Both \(\rho\) and M are known. Thus \(\Psi\) interchanges the two
matchings N,M, and its value at any one site propagates along both.

First suppose K fixes X pointwise. Any joint orbit of N,M containing
a known fixed site of \(\Psi\) is solved. Two remaining orbits cannot
be exchanged. If they were, give all hidden paths with ends in the
first value +1, those with ends in the second value −1, and all other
sites zero. This is K-constant. On every site i, \(a_i-a_{Di}\) is
+1 on the first orbit, −1 on the second and zero elsewhere. Indeed
an end exits to I, a marked visible site enters a path of the
opposite sign, and all other arrows have difference zero. This is
N-constant, a forbidden rational solution after shifting the pins.

On each remaining orbit \(\Psi\) is therefore a fixed-point-free
involution interchanging the two matching colours. For an alternating
cycle of size \(2l\), index so that N pairs 0 with 1, 2 with 3, and
so on. For \(l>1\) an automorphism is a rotation or reflection.
A reflection \(i\mapsto d-i\) interchanges colours only for even d,
when it fixes two sites. The only possible rotation is the half-turn,
which interchanges colours just for odd l. For \(l=1\) the half-turn
is again the sole possibility. Thus the bitmap determines D, as
claimed in (2).

## General hidden sites with known internal arrows

For X arbitrary, send an anonymous connected plane pair \((K,D)\)
and indicate which sites are visible. A linear code for the pair is
obtained from a rooted ordered spanning tree of the bipartite cycle
incidence graph, placement of the extra edge ends in its corners,
and their noncrossing pairing in the contour. The noncrossing
property follows by contracting tree edges in the cycle equality,
since each remaining pair must split a circuit. Two vertex colours
specify the roles. Identify the anonymous visible sites with I by
the reduced pair \((K_0,D_0)\). A single named image in each of its
b components determines the rest by propagation and costs at most
\(m^b\) choices.

Use the same bitmap, closed paths and M. The directed graph with
distinguished steps \(K,K^{-1}\) everywhere and \(D,D^{-1}\)
only on links internal to X is known in both named and anonymous
data. In the named graph index the ends of hidden paths by E, and
in the anonymous graph by the visible v preceding that path in D.
The latter index set is V. The isomorphism sends e to the end
indexed by \(\Psi e\). For each visible i trace from i to every
reachable end in the named graph and repeat the path in the
anonymous graph. This gives the value of \(\Psi\) at each such end.

On E make a directed link between every two reachable ends, tagged
by the lexicographically first shortest word in the four directions
taking the first to the second. Do the same on V in the anonymous
graph. These links are computed, never sent. The involution
\(\Psi\) exchanges the two systems of links with their tags preserved.
For each tail and tag the head is unique, and both directions of
reachability are included. Form the graph of these links together
with N and M on all sites. Then \(\Psi\) permutes its components.
Any known image propagates to the entire component. Make all
deductions from fixed sites and the visible traces above, including
the inverse images supplied by involutivity.

Again no two remaining components can be exchanged. Give the ends
in the two components values +1 and −1 respectively, all other
ends zero. Extend by constancy on the four-direction graph and
use zero on any part without ends. This is consistent by the named
links, and is zero at every visible site because all ends reachable
from a visible site have been solved. Hence the assignment is
K-constant, and \(a_i-a_{Di}\) has values +1, −1 and zero according
to the components as in the singleton proof. The same rational
contradiction applies.

Each remaining component is consequently fixed as a set. One image
inside it propagates to the entire component, at cost at most the
logarithm of its size rounded up. Summing uses linear bits. This
proves the general bound with the bitmap and, if needed, the extra
exception list.

## Noncommutative group after erasure

Return to a single joint orbit. Let X be **any subset of singleton
K cycles**. Assume H is a forest, for example by the binary argument
above. All following statements apply to an actual first return,
and do not assert existence of its extension.

When X is independent in both matchings there is additional order
within the trees of H. Each vertex points along its first incident
edge in the C list. Every edge is selected at least once since X
is independent in N. Thus each tree has one doubly selected edge,
the unique N edge with both endpoints in I in that tree, and all
other choices lead towards it. The same reasoning applies to the
last incident edge, since D sends precisely the last sites to I and
sends N to \(N'\). Off the path containing both distinguished edges,
the first and last choices agree, so such vertices are leaves. In
particular each component is a caterpillar in this special case.

### Ordered relations using only the first return

In general one may eliminate all hidden a by (5). Set
\(\delta_i=1\) for \(i\in X\). Choose the pin on I, possible
by a common right multiplication. The resulting group on the surviving
a, K-constant and with one a pin, has **one relator per alternating
circuit of N and B**. Start at any i, take successive steps first
by B then by N, and read
\[
                     \prod_{j\text{ along }NB\text{ from }i}
                              \delta_j^{-1}\delta_{B j}.         \tag{7}
\]
Use just one of the two NB cycles in each joint orbit. Taking the
other gives the inverse up to cyclic shift. Both involutions and
all increments here are known from \(D_0,K,N,N'\).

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
letter before contraction is indexed by \(C^{-1}i\). Crossing
to its mate leads to the white marker \(C N C^{-1}i=B i\).
From the white marker the next crossing leads to the black marker
\(N B i\). Thus all markers in the tree form exactly one circuit
of (7), and all eliminations work over any group.

### Two copies of the surviving set

Equivalently double I, with permutations
\[
 \begin{array}{ll}
 A_0(+i)=-i,& A_0(-i)=+K i,\\
 C_0(+i)=-D_0 i,& C_0(-D_0 i)=+i .
 \end{array}
\]
Use a fixed matching \(B_0\) obtained by starting with N on the
positive copy of all sites and \(N'\) on the negative copy. At
each hidden v splice the two matching edges at \(+v,-v\), removing
those two sites and joining their former neighbours. Equivalently
pair the visible ends of the paths using these matching edges and
the extra links \(+v,-v\) on X. No circuit wholly in X can occur
since such a circuit would be closed under K and both matchings.
When X is independent the new edges are exactly \(+Nv,-N'v\).
This construction depends only on the original fixed data and X.
Require a constant on K cycles, y constant on \(B_0\) pairs and
\[
                  a_i y_{+i}=a_{D_0 i} y_{-D_0 i}.                \tag{8}
\]
Use one a pin in total and one y pin per joint orbit of \(B_0,C_0\).

In fact (7) is equivalent to
\(\delta_i=u_i v_i^{-1}\) with u constant on B pairs and v
constant on N pairs. For then \(\delta_i^{-1}\delta_{Bi}
=v_i v_{NBi}^{-1}\). Conversely start with one v equal to the
identity per circuit and use those equalities around it, extending
v by N and defining \(u_i=\delta_i v_i\). Equation (7) is exactly
consistency. Now \(u_i=v_i\) on X. Thus \(v_i=y_{+i}\),
\(u_i=y_{-D_0 i}\) on I, and deleting X identifies the y labels
along the spliced edges. This gives (8). More explicitly,
before deletion join \(+i\) to \(-J i\). After identifying each
such join with its index, the two matchings are N and B. The
splicing at a hidden join simply suppresses that index. Since
no whole circuit vanishes, the pin convention in (8) is precisely
the one used for (7).

Both \((A_0,B_0)\) and \((A_0,C_0)\) are connected plane in the
product convention. For the first, before deletion use
\(A(+i)=-i, A(-i)=+Ki\) and the separate matchings on the two
copies. The square of their product on the positive copy is
\(K N' N\), with \(c(G)\) cycles. Transitivity follows from
\(K,N,N'\), and the cycle sum is \((r+1)+2r+(r+1)=4r+2\).
Deleting \(+v,-v\) splices a two-site A cycle, reducing the two
separate cycle counts by one each and simply skipping the two
removed sites in the product. This preserves connectivity and
equality. For the second pair the product acts by \(K D_0\)
and \(D_0^{-1}\) on the two copies. Use the connected plane
first-return pair already proved. There are \(|I|-r=c(K|_I)-1\)
joint orbits of \(B_0,C_0\), one per tree of H.

### Tracking the remaining constraints on another batch

For arbitrary X with H a forest, allow K relations involving
hidden sites. Now hidden D cycles could occur. The proof of (7)
still works because a hidden C vertex has all its markers equal
to one. To restore omitted K constraints, impose (7) on the visible
a and use the following substitutions along that circuit.
Take u,v as above and put
\[
 b_i=u_{Ci}v_i^{-1},\qquad
 a_j=t_{[j]_C}v_j^{-1},\qquad
 t_{[i]_C}=a_i v_i \quad (i\in I).
\]
Give each wholly hidden C cycle its own extra variable t.
The b are N-constant because \(CN=BC\). Multiplication around
each C cycle in reverse order telescopes, giving (5) or the
identity since \(u_j=v_j\) for hidden j. These b are the unique
solutions of the tree equations. Also
\(a_{Di}^{-1}a_i=u_{Ci}v_i^{-1}\) follows from
\(a_{Jj}u_j=a_j v_j\), so the formulas restore precisely the
old equations. Conversely \(a_jv_j\) is constant on C cycles
by the same identity and uniqueness. Impose all original
\(a_j=a_{Kj}\) on these expressions.

This tracks the noncommutative group but does not give a recursive
exponential count. The restored constraints can involve the
assignment of sites to C cycles. Even for the first singleton
erasure, the fixed matching \(B_0\) can join signs across the two
copies, and all remaining K cycles may be nonsingletons.

[Checks](verify_leaf_decode.py) decode rooted tree components with cuts,
compare ordered circuit words to symbolic leaf substitutions and
test the restored products over the noncommutative group of
permutations of four letters. They also test the bitmap using
both fixed and permuted hidden names.
