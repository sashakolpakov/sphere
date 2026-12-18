# A quarter bound for subgroups of the flag mother

Let $\Gamma=A_4*_{C_3}S_3=\langle a,b,t\mid a^3=b^3=(ab)^2=t^2=(at)^2=1\rangle$
and $p=b^{-1}t$. For $H$ of index $12N$ with both finite factors acting
freely on cosets let $R_H$ be the normal closure **in $H$** of the
first returns $u p^\ell u^{-1}$ at $Hu$. Use any field $F$ and put
$b(H)=\dim_F((H/R_H)_{\rm ab}\otimes F)$. Uniformly for $0\le b\le N+1$,
$$
 \log\#\{[H]:b(H)\le b\}
 \le \frac{N+3b}{4}\log(N+1)+O(N\log\log(N+3)).
$$
A root costs at most $12N$, so the same estimate holds for actual
subgroups. Taking $b=0$ and $F=\mathbb Q$ gives at the original size
$$
      \log S_N\le\log H_N\le \tfrac14 N\log N+O(N\log\log N)
$$
for unmarked sphere and rational homology sphere triangulations.
This improves the [cofactor bound](cofactor-deletions-in-the-flag-mother.md)
$154673/557445=0.2774677\ldots$. We use the three occurrences of each
free generator directly. No optimization over local map orders is needed.

## The return matrix

In the [flag action](mother-group-permutation-coordinates.md) take the
bipartite graph of factor orbits, with one edge per $C_3$ orbit. The
$A_4$ vertices have degree four, the $S_3$ vertices degree two.
Suppress the latter, giving $N$ vertices and $2N$ edges. The subgroup
is free on the $g=N+1$ edges outside a spanning tree. This is the
quotient of the amalgam tree by $H$, with trivial vertex stabilizers.
Orient those $g$ edges arbitrarily.

Here is the [three-ended port record](../sphere-surface-map-encoding.md#coverage-at-gn1)
in these coordinates. Retain the tree and its local flag frames.
Each vertex has four ports with three slots apiece. The turns between
different ports there are the six edges of a $K_4$, one slot at each
end. Each paired port crosses by the given three-slot bijection.
Splice along the tree crossings first. There are now $2g$ unpaired
ports with $3g$ fixed strands between their slots. There is no closed
strand using only the tree, since the projected walk would be a
closed nonbacktracking walk in a tree. The rooted ordered tree,
frames and tree crossings have $\exp(O(N))$ possibilities. Restoring
the port pairs and slot bijections recovers the action. This argument
allows loops and repeated edges after tree suppression.

This can be seen directly in the mother. Put $u=ab$ and $v=at$,
two involutions with $uv=b^{-1}t$. The $a$-orbits are the ports.
Inside an $A_4$ orbit, $u$ matches the slots according to the $K_4$
above, since $\langle a\rangle$ and $u\langle a\rangle u^{-1}$
are distinct subgroups of order three. Inside an $S_3$ orbit,
$v$ matches the two ports and reverses $a$. Thus the two directions
of an alternating circuit give the two cycles of $p$ there, with
inverse readings after basing. These involutions together with $a$
also recover $b,t$. In the free basis read only the non-tree
crossings of $v$, with coefficient $+1$ in the chosen direction and
$-1$ on reversal. Each circuit gives a column of the abelianized
return matrix. Its rank is $g-b(H)$. Each row has three occurrences
in the entire circuit list, counted before cancellations. Take a
nonsingular minor of order $g-b(H)$. Its rows have at most three
nonzero entries.

## Recovering a block of rows when the inverse is local

Use an invertible square matrix $A$ over any field. Give each row of
support size $d$ the credit
$$
               w_d=\min(1,9/(4d)).
$$
We designate at least $\sum_i w_{d_i}$ rows for recovery, calling the
rest seeds. Retain full columns including the coordinates suppressed
when taking a minor. For each block of designated rows we give one
witness per row, a linear combination of current full columns nonzero
on that row and zero on its block mates. All subsequent columns are
zero on the entire block.

As in the [earlier elimination](cofactor-deletions-in-the-flag-mother.md#an-arbitrary-nonsingular-matrix),
at degree one designate the row with its column as witness and
delete both. At degree two designate the row with either incident
column as witness and replace the two columns by a combination
cancelling this row, with both coefficients nonzero. Remove the
row. The smaller matrix is invertible by expansion at a singleton.
Other degrees weakly decrease. These steps each pay for a potential
drop of at most one.

Now all degrees are at least three. Put
$$
 \Delta_d=w_{d-1}-w_d,\qquad
 T_j=\sum_{i:A_{ij}\ne0}\Delta_{d_i}.
$$
The key identity for $d\ge3$ is
$$
              d\Delta_d=\min(3/4,w_{d-1}).
$$
Match columns $j$ to rows $i$ by a nonzero determinant term of
$A^{-1}$. Since the sums on both sides coincide, some matched
pair has $T_j\ge\min(3/4,w_{d_i-1})$.

For this $j$ we can delete **any** row $h$ with $(A^{-1})_{jh}\ne0$
together with $j$, leaving an invertible matrix. Seed $h$ and perform
the deletion whenever the total credit change
$$
             T_j-w_{d_h}-\mathbf1_{A_{hj}\ne0}\Delta_{d_h}
$$
is nonnegative.

If no such $h$ works, the matched row gives $3/4\le T_j<1$.
Every row in $S=\operatorname{supp}(A^{-1})_{j,*}$ is incident to
$j$ and has degree three. Otherwise its charge is at most $3/4$.
Each contributes $1/4$ to $T_j$, so $s=|S|\le3$.

Let $X$ be the other columns meeting $S$. Draw the rows of $S$ as
edges on $X$, each between its two entries there. The inverse row
expresses the unit vector at $j$ as a combination of the $S$ rows
using every one. Thus $A[S,X]$ has rank $s-1$ by independence on
$\{j\}\cup X$, and its unique row dependence uses every edge. The
graph is connected since otherwise each component supplies a
dependence. Its minimum degree is two, since an entry at a leaf
could not cancel. Hence
$$
                  s-1\le |X|\le s,\qquad 2\le s\le3.
$$

* If $|X|=s-1$, delete $S$ and $\{j\}\cup X$ together.
* If $|X|=s$, the nullspace on $X$ is a line. Every nonzero
  vector in it has full support since a zero at one vertex forces
  zeros at all neighbours. Replace $X$ by the combination with
  those coefficients, delete $j$ and remove $S$. In this case we
  can omit **any one** column of $X$ from the witnesses.

In either case the $s$ chosen columns including $j$ restrict to
a basis on $S$. Invert that block to supply the witnesses.
The other columns now vanish there, so the smaller matrix is
nonsingular. Every other row degree weakly decreases and the $s$
designations pay the drop in credit. Induction proves the claim.
For the flag action every initial row credit is at least $3/4$.

## Packing all witnesses into disjoint sets of circuits

Measure each input column by the number of crossings in its circuit.
The total mass $M$ is at most $3g$. Give each active column a history
of disjoint input columns. At any operation on a group of columns
with one output, transfer **all** their histories to the output,
including the history of $j$ even when its coefficient is zero.
Operations with no output terminate that group of histories.
There are at most four input columns in any group. Take
$K=\lceil\log(3+g)\rceil$ and call a history large if its mass
exceeds $K$.

Seed an entire designated block in any of the following cases.

* Two or more input histories are large.
* A large input history occurs and the group has no output.
* In the inverse-row operation the history of $j$ is large.

For the last rule, when $|X|=s$ there is a subtlety. If the discarded
$j$ is the unique large input, **terminate its history separately**
and carry only the $X$ histories into the output. Do this also
whenever $j$ is large and other large inputs occur. This is valid
since $j$ does not enter the combination. With this convention,
large terminations have disjoint leaf sets and there are at most
$M/K$ of them. Operations merging two or more large histories are
branching vertices in the forest of large histories. That forest
has at most $M/K$ leaves. Consequently these exceptions seed
$O(M/K)$ rows altogether.

At every remaining designation either all inputs are small, or
there is one large input which we omit from the witnesses.
In a degree-two step use the smaller child. In the inverse-row
operation omit the large member of $X$ if present.

Package the input circuits as follows. At each operation whose output
is large or absent, group all its small input histories into one
package, skipping empty packages. A large initial circuit is
unneeded and may be ignored. The packages are disjoint, each has
mass at most $4K$, and every remaining witness uses circuits within
one package. Indeed when a small output is made, the small inputs
are carried together until that history enters a package. This
includes the small $j$ in a block operation.

## Reading the mates

First install all seeded pairs, including the $b(H)$ rows outside
the minor. For each designated block the witnesses can now be
used in reverse block order. In a witness take the weighted sum
of its oriented circuits. Keep the strands and the crossings at
installed pairs. Omit every still unknown crossing, allowing
strand ends at the **same port** to meet. The resulting chain has
boundary zero except at the two ports of the target pair. There
its values are opposite and nonzero. Indeed a missing crossing
contributes its signed matrix entry at one port and the negative
at the other, and the witness vanishes on all other unknown rows.
The total boundary on each connected component is zero, so the
two target ports are connected.

Here are sufficient instructions for finding the other port.
A package touches at most $8K$ ports and each port meets at most
three packages. Give intersecting packages different colours and
separately colour ports so that those touched by any one package
are all different. The two conflict graphs have maximum degree
$O(K)$, so $O(K)$ colours suffice. Tag every strand in a package
with its package colour and record the port colours. At a marked
source port record the witness package colour and destination
port colour. Include all local pairing offsets, with canonical
slot origins fixed in the tree record.

Search from that port along strands of the indicated colour. One
can jump between tagged ends at a port and cross an installed pair
using the actual slot bijection. A jump stays within the true
package by the colouring, and a crossing stays within one circuit.
Only the true destination can have the indicated port colour.
If it has been reached, install the pair. Every available move
remains available under further installations. The witness argument
guarantees a successful order, so repeatedly executing any ready
instruction finishes. Only the colours and local choices are
transmitted, at cost $O(g\log(2+K))$ bits. In particular no matrix,
list of circuits or elimination order is transmitted.

There are at most
$$
          s_0=b(H)+(g-b(H))/4+O(g/K)
$$
seed pairs. Their endpoint marks cost $O(g)$ bits and pairing the
marked ports takes at most $(2s_0-1)!!$ choices, with the empty
pairing counted once. This costs $s_0\log g+O(g)$ nats. Inserting
$g=N+1$ proves the claimed upper bound.

## Other mother actions

For the [three-ended cubic amalgam](../cubic-spot-pairing-count.md)
the same argument gives $(a/4)\log(a+1)+O(a\log\log(a+3))$ in the
logarithm at zero Betti number. The spanning tree of components
there leaves at most $a$ pairs. At the [four-colour ports](linear-combinations-recover-four-coloured-polygon-ports.md)
with $2n$ tetrahedra, let $g\le(n-1)/3$ be the minimum incidence cycle
rank at zero Betti number. For each of the $g$ minor rows of perimeter
$d$ its credit is at least
$$
              \min(1,9/(4d))\ \ge\ 3/4-d/16,
$$
by $(d-6)^2\ge0$. The perimeters sum to at most $2n$. Thus at most
$g/4+n/8\le 5n/24$ initial seeds are required.

Seed also the ports of perimeter greater than $K$ and use the
package exceptions above, at total cost $O(n/K)$ further seeds.
Use $K=\lceil\log(3+n)\rceil$. Colour packages and ports using only
the ports initially unseeded, of perimeter at most $K$. The palettes
are now $O(K^2)$. Allow jumps only there. Elsewhere always follow
the actual installed crossing, which stays on one circuit. This
is the same chain calculation with the installed crossings kept
as separate slot pairs. The offset choices still have exponential
inventory since the sum of perimeters is linear. Hence the
successful count in the [fixed alternating wreath image](onto-a-fixed-nine-block-alternating-wreath-product.md)
satisfies
$$
  \log h_m\le \frac{5m}{24}\log m+O(m\log\log m),\qquad
  \log\frac{h_m}{(m!)^2}\le-\frac{43m}{24}\log m+O(m\log\log m)
$$
by the four-colour realization on $2m$ tetrahedra with at most
$48m$ readings. This leaves a gap between the upper count and
an exponential bound.

The [verifier](verify_quarter_return_bound.py) tests the algebra,
the exceptional local blocks, package selection and reconstruction
from actual strand records.
