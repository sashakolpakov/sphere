# Doubled packets and the quartet rank formula

Use the [signed paths of the six-involution mother](signed-chords-in-the-six-involution-mother.md) with rightmost-first
composition. Let R advance through n packets, n even. Every packet has
four consecutive edges odd A, even A, odd B, even B. For any two
perfect matchings μ,ν of the packets join odd iA to odd μiB, and even
iA to even νiB. Use preserving signs throughout. There are $4n+1$
slots and no labelling ambiguity, since the two path matchings identify
the slot order by their unique fixed ends. Write $W^*(P;z)$ for the
cycle products of P, reading $z_i$ at each source i, **except** the
cycle through the first packet.

## Exact quotient

Assign a potential $h_i$ to each packet and set one to one per joint
μ,ν component. The whole group has the following presentation.
$$
 W^*(Rg; h_i^{-1} h_{g i})=1 \qquad (g=μ,ν,νμ).                 \tag{1}
$$

For the odd outer list contract the even edges. The odd signs are now
reversing. Temporarily close the two outside slots into one. Reading
left to right across the matched strands gives the cycle permutation
of the doubled odd matching followed by the successor. On the A copies
this acts by Rμ, on the B copies by μ. The B digons force the two
signed labels of each packet equal $x_i$, with
$x_{μi}=x_i^{-1}$. The outside closure deletes only the A cycle through
the first packet. The remaining equations are $W^*(Rμ;x)$. The even
outer list similarly gives $W^*(Rν;y)$ and $y_{νi}=y_i^{-1}$.

In the middle list the slots after odd edges compare the two matchings
at equal copy positions. Beginning at iA the steps go to μiB and then
νμiA, reading $x_i y_{μ i}$. The resulting cycles read the alternating
circuits of μ,ν, with their two inverse orientations after duplicate
identification. Thus the x,y labels are exactly potential differences
of a common h on that graph. Conversely the h values with the stated
pins are uniquely recovered by integrating these labels. Finally, the
slots before odd edges alternate by the odd matching and the even one
shifted forward one copy position. Temporarily closing up, the steps
starting at iA go to μiB and then RνμiA. This reads the third list in
(1), again with the first cycle absent. Closing can add a nontrivial
commutator, so no such cycle is imposed.

## The general binary cycle spaces

Over the binary field let $D_g$ be the lists with zero sum on each g
cycle. Define
$$
                    Z_g=D_g\cap D_{Rg}.
$$
This is the cycle space of the connected bipartite graph with one
vertex per g or Rg cycle and one edge per packet incident to its two
cycles. Connectivity follows since the two permutations generate R.
In particular $\dim Z_g=n+1-c(g)-c(Rg)$, where c counts cycles.

The exact zero binary abelianization test for (1) is that
$$
                   Z_μ,\quad μ Z_ν,\quad Z_{νμ}
$$
are in direct sum, with $(μ y)_i=y_{μ i}$. Indeed the three lists
of differences are $x,y,x+μ y$. They have zero sums on their own
permutation cycles. The missing row on the Rg cycles follows by
summing all the others, since the total of each list vanishes.
Thus each list lies in the indicated cycle space. Conversely,
if $x\in Z_μ,y\in Z_ν$ and $x+μy\in Z_{νμ}$, the x,y labels are
constant on their respective matching pairs and their sum around
each alternating component is zero, by the $D_{νμ}$ condition.
They therefore integrate to a unique h with the prescribed pins.
This proves the equivalence. If o counts joint μ,ν components, these
three subspaces all sum to zero on each such component. On a binary
pass the sum of their dimensions is at most $n-o$.

## A paired-cycle subcase

If $Z=νμ$ is noncrossing in $R^{-1}$, its last family forces h
constant on Z cycles. Indeed the incidence graph of Z and RZ cycles
with one edge per packet is a tree by the equality of cycle counts.
The step variables $h_i^{-1}h_{Zi}$ have unit products on each Z
cycle and on every RZ cycle except the root. Leaf elimination kills all.
Set $Y=Z^{-1}, A=RZ$, so $R=AY$ is a shortest product. Each joint
μ,ν component consists of two equal-length Y cycles paired in reverse
by μ. The remaining variables are just one letter x per matched pair
of Y cycles, constant on one cycle and inverse on the other.
The tests become $W^*(Aμ;x), W^*(AYμ;x)$, since ν=Y⁻¹μ.

## Three ordinary interlacements for quartets

Now let μ and ν commute and have distinct mates everywhere. Each
component then has four packets, and the three $g$ in (1) are its three
perfect matchings. Write $n=4k$. Let $N_g$ be the ordinary interlacement
matrix of the $2k$ chords of g on R with zero diagonal. Let E duplicate
a block coordinate onto its two g chords. Then $K=E^t N_g E$ is
independent of g, and the exact **zero binary abelianization** test is
$$
               \sum_g \operatorname{rank} N_g=2k+\operatorname{rank}K.   \tag{2}
$$
This claim does not replace the full group test.

Two chord incidences from distinct blocks contribute their crossing
parity, equivalently the number mod 2 of endpoints of one preceding
those of the other. Thus K is just the parity of the comparisons of
the two lists of four endpoints. Within a block K has zero diagonal.

For each g record the common imbalance $s=E^t x_g$ where $x_g$ is the
list of binary differences $h_i+h_{g i}$. It is the sum of the four
h values in each block, independent of g. Record also $u_g$, the entry
on the g chord through a chosen anchor packet of each block. The only
compatibility constraint is $\sum_g u_g=s$, by pinning the anchor.
The columns $(s,u_g)$ come from $x_g$ satisfying (1) exactly when
they belong to the image of the corresponding congruence
$$
 T_g=\begin{pmatrix} K & P_g \\ P_g^t & B_g \end{pmatrix}
$$
of $N_g$. Indeed the binary equations (1) on $x_g$ are precisely the
ordinary reversing signed path test, with solution space $\operatorname{im}N_g$.
Applying the invertible sum-and-anchor coordinate change to the image
and its transpose on the input gives the displayed congruence.

The mixed blocks satisfy $\sum_g P_g=K+I$. Off the diagonal the three
anchor chords together count each endpoint oddly, proving the assertion.
On the diagonal exactly one of the three matchings interlaces within
its own quartet. Put $t=\operatorname{rank}K$ and
$d_g=\operatorname{rank}[K\ P_g]-t$. Then $\sum d_g\ge k-t$
by the mixed-block identity. Symmetric elimination gives
$$
 \operatorname{rank}T_g=t+2d_g+f_g,\quad f_g\ge0.
$$
Indeed first pivot a nonsingular principal block of K of size t,
then in the remaining zero upper-left block pivot the off-diagonal
rectangle of rank $d_g$ together with its transpose.

Before imposing $\sum_g u_g=s$, the space of three outputs with common
s has dimension
$$
 \dim\bigcap_g \operatorname{im}[K\ P_g] + \sum_g(d_g+f_g).
$$
The compatibility map to $\sum_g u_g+s$ is onto. Evaluating each
$T_g$ on $(z,0)$ gives output $s=Kz$, $u_g=P_g^tz$, with
compatibility value z. Thus trivial binary kernel requires
$\sum d_g=k-t$ and all $f_g=0$. These conditions suffice, since
then the three projected images modulo $\operatorname{im}K$ sum
directly and the displayed intersection has dimension t. They are
equivalent to (2).

## The cross-matrix kernel

Let C denote the crosses between odd and even **doubled** chords of
the signed path test. Index each by the packet of its A copy. For
a column vector b put $P_i=\sum_{j<i}(b_j+b_{ν j})$. Then
$$
                (Cb)_i=P_i+P_{μi}+b_{μ i}.
$$
Hence a kernel vector satisfies $b_i=b_{μi}=P_i+P_{μi}$. Conversely
these formulae give all kernel vectors if $P_1=0$ and
$P_{Ri}+P_i=P_i+P_{μi}+P_{νi}+P_{μνi}$. For quartets the right
side is a constant $s$ per block. Integrate $P_{Ri}+P_i=s$ along R,
consistent since each block appears four times. Summing the resulting
P values over each block gives Ks, the self term vanishing since
there are six earlier-later pairs in a block. The required consistency
is precisely $Ks=s$. Thus
$$
                      \operatorname{nullity}C=\operatorname{nullity}(K+I).
$$

## One neighbouring pair per quartet gives an exponential count

In the quartet case suppose each block has at least one neighbouring
pair in R. The corresponding one of the three matchings may vary
from block to block. Even with just the binary test the number of
numerical choices is at most $C^k$ for an absolute constant C.

In each block write the chosen neighbouring pair as a,b with $Ra=b$.
Write p,q for the two other packets and t for the matching of this
block pairing a with b. Call the three matchings the three colours.
Write $k_g$ for the number of blocks with $t=g$. Delete the b packets
obtaining order P. Write r for the remaining a packet of each block.
On the $3k$ surviving packets define
$$
                A=P\prod_{\text{blocks}}(p\ q).
$$
For each colour g use a partial matching $T_g$ defined blockwise.
On blocks with $t=g$ take the identity. Otherwise, if g pairs a
with p, use $(r\ q)$, and if g pairs a with q, use $(r\ p)$.

The exact counts are
$$
 c(Rg)=k_g+c(A T_g),\qquad \operatorname{rank} K=k+1-c(A).
$$
Indeed on a block of type g the b packet is fixed by Rg and r maps
to Pr. If g pairs a with p, then p maps through b to Pq, q maps to
Pr, and r maps to Pp, exactly the effect of $A(r\ q)$ after deleting
b. The other case exchanges p and q. These substitutions work also
for consecutive chosen pairs since the successor of a deleted packet
is never deleted. For the second count, each pair of adjacent endpoints
contributes even parity against a different quartet. Thus K is just
the interlacement of the p,q chords. The ordinary chord rank is
$k+1-c(A)$, unaffected by the isolated r positions. For example,
in the reversing path test the $c(A)-1$ closed circuit rows are
independent over the binary field. They form an incidence matrix
with the root row deleted, one edge joining the A cycles at the two
ends of each chord. It is connected since P is full.

For each g take the rotation with vertices the A cycles, edges the
$k-k_g$ links of $T_g$ and unpaired positions retained in their slots.
Let $o_g$ count its components. We have
$$
 c(A T_g)=k-k_g+2o_g-c(A)-2e_g,\qquad e_g\ge0.
$$
Indeed a spanning forest of links merges cycles, then each other link
splits or merges. Equality with $e_g=0$ is precisely the plane case.
Applying the same ordinary chord rank count to the individual $N_g$
in (2) gives $\sum_g c(Rg)=4k+3-\operatorname{rank}K$.
The binary equality is therefore
$$
                \sum_g o_g-\sum_g e_g=2c(A)+1.
$$

Make an incidence graph on the A cycles and the components of the
three rotations. Join each A cycle once to its component of each
colour. This graph is connected. The $T_g$ together connect r,p,q
within every block, so along with A they generate orbits containing
the P orbits. The graph has $3c(A)$ edges on $c(A)+\sum_g o_g$
vertices. Thus it is a tree and every $e_g$ vanishes.

To count, root the incidence tree at an A cycle. At each component
node record the connected plane rotation up to naming, rooted at
a slot of its parent A cycle. This costs exponentially many choices
in its number of slots, including isolated rotations. For instance,
mark an ordered spanning tree, record the slots in its corners with
unpaired positions marked, then contract the tree and give the
noncrossing pairing of the remaining paired slots. The root slot
may be recorded separately. Order the child A cycles by a fixed
traversal of this record, and order child components at A cycles
by colour. An ordered tree costs only exponentially many choices.
At an A cycle of degree d in the rotation, the identifications of
its three copies cost at most $d^2$ by their cyclic orders. The
product of these costs is exponential since the total degree,
including unpaired slots, is $3k$. This reconstructs A and all
three partial matchings up to naming.

On the individual slots the union of the three partial matchings
is a disjoint collection of paths p,r,q. Hence the blocks, centres,
and missing colours are recovered. This determines P from A, and
reinserting b immediately after r in each block gives R. The colours
on each path specify the original three matchings by the rules above.
Choosing the first packet in the full order costs at most $4k$, as
required.

## Allowing exceptional quartets

The same proof gives $C^k (2b)!$ choices if $b$ quartets have
no neighbouring pair. Keep all four packets of each such block in
$P$, leave them unchanged in the product defining $A$, and include
their original matching of colour $g$ in each $T_g$. Then
$$
 \sum_g |T_g|=2k+4b,\qquad
 \operatorname{rank}K=k-b+1-c(A)+\Delta,\qquad 0\le\Delta\le2b.
$$
Indeed the good principal submatrix of $K$ is the crossing matrix
of the $k-b$ surviving chords, and each additional row and column
costs at most two in rank. The equation for $c(Rg)$ is unchanged.
The same incidence graph remains connected. Its cycle rank $h$ now
satisfies
$$
             h+\sum_g e_g=b+\Delta/2\le 2b
$$
by substituting in the binary equality. Record a spanning tree as
above. There are $h$ extra incidences to align at cost at most $h!$
besides the cyclic shifts. The union on slots consists of the old
three-site paths and disjoint four-site Klein orbits. This distinguishes
the two types without any new pairing data.

For the full group and the link to unrestricted growth see the
[three pair equalities](three-orbit-counts-for-doubled-mother-actions.md)
and the [full cycle construction](one-full-cycle-for-commuting-packet-matchings.md).

[Free words and binary checks](verify_hex_doubled_packets.py)
