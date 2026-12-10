# Two generators with exact permutation readout and symmetric image

Let \(\sigma\in S_N\), \(N\ge4\), have an actual registered
permutation-ball host of size \(t\). There is an explicit transitive
action of \(F_2=\langle a,b\rangle\) on \(7N+2\) sites such that:

* its image is \(S_{7N+2}\);
* its named undirected Schreier multigraph has uniform positive edge
  expansion, independently of \(N\) and \(\sigma\);
* the unbased named action recovers the entire numbered \(\sigma\)
  uniquely;
* that graph has a material triangulated sphere host of size \(O(N+t)\).

Consequently distinct \(\sigma\) give distinct point-stabilizer
conjugacy classes and distinct normal kernels in the same two-generator
free group. No restriction on the cycle structure of \(\sigma\) is
needed. In particular the construction applies to the
[locally uniform row families](locally-uniform-permutation-rows-in-linear-sphere-hosts.md),
giving expanding symmetric actions with linear-size sphere hosts.

Here a material host includes every graph subdivision, its fixed finite
roles and the full surrounding sphere mesh. This is a graph-host
statement; forgetting the roles in an \(L\)-tetrahedron sphere can cost
\(\exp(O(L))\) readings. A further linear-size construction puts every
generator cycle of a degree-\(d\) transitive action on one native edge of
degree \(4d+1\) for \(d\ge3\). An unmarked output of size \(n\) then has
at most \(12n/(4d+1)\) readings. [One-edge subgroup readout and its counting bound](reading-all-schreier-cycles-at-one-sphere-edge.md)

## The permutations

Let \(\gamma=(0\,1\,\ldots\,N-1)\). Choose the four fixed all-size
Margulis permutations \(D_1,\ldots,D_4\) on these sites, with \(D_1\)
the unshifted horizontal shear. They have \(O(N)\) registered ports,
\(D_1(0)=0\), and the union with \(\gamma\) has an absolute positive
expansion constant. Use the old square sites and adjacent extra sites
as in [the all-size backbone](expanding-actions-from-link-partitions.md#four-fixed-permutations-on-exactly-n-stations).

The old sites are \((j,x)\), \(j\in\mathbb Z/7\), \(x\in[N]\).
Add two tag sites \(u,v\). Define
\[
 a(j,x)=(j+1,x),\qquad a(u)=v,\qquad a(v)=u.
 \tag{1}
\]
First let \(b_0\) preserve the seven layers, with restrictions
\[
               (\gamma,D_1,D_2,D_3,D_4,\sigma,1).
 \tag{2}
\]
Extend \(b_0\) by fixing \(u,v\), and put
\[
                       b=(u\ (0,0))b_0 .
 \tag{3}
\]
Thus the numerical cycle in layer zero becomes
\[
          u,\ (0,0),\ (0,1),\ldots,(0,N-1),
 \tag{4}
\]
while \(b(v)=v\). Every other layer is unchanged.

## Full symmetric image

The action is transitive: (4) reaches layer zero and \(u\), (1)
reaches every old layer, and \(a(u)=v\). Also
\[
                              a^7=(u\,v).
 \tag{5}
\]
Let \(H\) be the normal closure of (5) in \(\langle a,b\rangle\),
and let \(B\) be its orbit containing \(u,v\). Normality and
\(a(u)=v\in B\) give \(aB=B\). Likewise \(b(v)=v\) gives \(bB=B\).
Transitivity implies that \(B\) is the entire site set.

The conjugates of (5) are transpositions. Their edge graph is connected
because \(H\) is transitive, and the edge transpositions of a connected
graph generate its full symmetric group. This proves the claim.

## Exact unbased inverse

The two tags are intrinsically \(\operatorname{supp}(a^7)\).
Exactly one of them is fixed by \(b\); this is \(v\), identifying \(u\).
The \(b\)-cycle through \(u\), with \(u\) deleted, is layer zero.
Its first-return map is \(\gamma\), and its numbered origin is \(b(u)\).
This identifies every \((0,x)\), without choosing a root in the action.
The powers of \(a\) identify all the other layers with this one.
Restriction of \(b\) to layer five therefore reads \(\sigma\) exactly.

This argument does not identify layer zero by a maximum cycle length.
It still works when another layer also contains an \(N\)-cycle.
It also proves that the named action has trivial centralizer.
Equal normal kernels would induce an automorphism of \(S_{7N+2}\)
between the two surjections. Since \(7N+2\ne6\), that automorphism is
inner; the resulting conjugacy would force equal decoded permutations.

## Expansion before and after the tags

Before inserting the tags, the seven copies of each site form a
connected \(a\)-cycle of size seven. Contracting these cycles gives
the union of the seven permutations in (2). It contains the fixed
expanding graph of \(\gamma,D_1,\ldots,D_4\), so it expands uniformly
for every \(\sigma\).

Replacing a bounded-degree expanding graph by uniformly bounded
connected clusters preserves uniform edge expansion. For completeness,
a cut that splits \(m\) clusters already crosses at least \(m\)
internal edges. Rounding to full clusters changes its boundary and
volume by \(O(m)\). If \(m\) is a sufficiently large fraction of the
smaller side, the internal edges suffice; otherwise expansion of the
rounded quotient gives the bound. Here all clusters have size seven
and the quotient degree is at most fourteen.

The two tags only subdivide the old edge
\((0,N-1)\to(0,0)\) through \(u\) and attach \(v\) to \(u\).
The transposition in \(a\) supplies the two corresponding parallel
undirected edges, and the \(b\)-loop at \(v\) is harmless.
Contract the connected set \(\{(0,0),u,v\}\); the old graph is
restored, up to loops. Its size is three and its diameter is two.
The same bounded-cluster argument proves uniform expansion after
tagging, including cuts supported entirely on the tags.

## Actual sphere-host cost

The permutation (1) has a linear-size port: it rotates seven
consecutive \(N\)-site blocks and swaps the two adjacent tag sites.
For (2), concatenate the seven supplied ports. The numerical cycle,
the four fixed shear ports and the identity together cost \(O(N)\);
the only variable contribution is \(t\).

Equation (3) needs one further target-side transposition. Stably
extract the two specified target sites, swap them, and reinsert them
in their fixed locations. These are linear-size relative ports,
costing \(O(N)\) including the tag charts. Thus both actual named
permutations together have cost \(O(N+t)\).

Place their two port balls in separate slots of one ball scaffold.
At each of the \(7N+2\) sites use a bounded vertex chart for its four
incoming/outgoing germs. A constant-width rectangular transpose groups
these germs by generator, keeping their actual site order, and joins
them to the two supplied ports. Each port attaches along one disk
containing its two banks and a lateral seam. The construction remains
a ball. Cone its remaining boundary and cap it to obtain a sphere.
Its size is \(O(N+t)\), with the named graph as a material subdivision.
This is the [standard named-port assembly](three-hamilton-returns-and-a-common-monodromy.md),
using the [relative port and transpose charts](expanding-theta-port-reduction.md#one-port-for-repeated-transports-in-an-arbitrary-row-order).

For a row array on \(N=kh\) sites, the decoder simply divides the
recovered numerical layer into its \(k\) consecutive \(h\)-site rows.
Therefore exact uniformity or independence statements for those rows
remain statements about intrinsically recoverable ordered data in
the unbased action. The linear row hosts cited above give linear
hosts here without an added row-registration cost. Their currently
proved total logarithmic count is still only of linear order.
