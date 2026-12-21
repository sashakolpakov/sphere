# One unordered partition of the simple incidence graph in the free mother

Use the free mother $F_3$ on $A,B,C$, with the three generator
returns and the three pair differences. Use left permutations.
A pair $U,V$ passes the cycle test when transitive together and
$c(U)+c(V)+c(U^{-1}V)=n+2$ on $n$ sites.

**Reduction.** Start with a connected simple bipartite graph
$G$ with $b\ge1$ edges and $v$ vertices, with cyclic orders $A_0,B_0$
on the two banks satisfying the cycle test. Keep these orders fixed.
Count unordered partitions $\mathcal D$ of the **edges of $G$** into
$$
                            q=b-v+2
$$
parts. An edge $e$ has endpoints $a(e),b(e)$ and part $d(e)$.
Take one letter per vertex and one per part. Pin one vertex on
each bank. Test triviality of
$$
            x_{a(e)}\,y_{b(e)}\,z_{d(e)}=1
                              \qquad(e\in E(G)).                \tag{1}
$$
In addition require the following existence test. No choices in
this test contribute to the count.

* On the edges in each part choose an ordinary tree. Its vertices
  are those edges of $G$. Use one occurrence of an edge for every
  incident tree link, or one occurrence for a singleton part.
  On each edge in a nonsingleton part also allow one optional
  extra occurrence. Let $T$ pair the occurrences belonging to
  each link and fix all other occurrences.
* At each vertex of $G$ order all occurrences there cyclically.
  Denote the permutations by $A,B$. Require the cycle tests on
  $A,B$, on $A,T$ and on $B,T$. It must be possible to keep one
  occurrence per edge, the same choices on both banks, so that
  first returns give the original $A_0,B_0$.

Let $L_b$ be the maximum number of passing partitions on one
such ordered graph. Then for an absolute $K$,
$$
 L_b\le K^b\max_{b\le n\le 3b} S_{2n},
 \qquad
 \sup_b\frac{\log(1+L_b)}b=\infty
 \quad\Longleftrightarrow\quad
 \sup_N\frac{\log(1+S_N)}N=\infty .                            \tag{2}
$$

In particular, a lower bound can count just the distinct
partitions. It can use arbitrary multiplicities of the edges and
arbitrary third permutations as auxiliary witnesses, with **no
size estimate on these witnesses**. The reduction to trees gives
the linear bound in (2). Conversely, all simultaneous choices of
the trees and orders over one passing partition have exponential
inventory up to renaming of their occurrences. The same holds
for the more general witnesses below at exponential cost in their
own size. This last assertion uses the rooted permutation group
argument on whole components.

## From the three permutations to the simple graph

Use the [contracted reduction and fixed anchor](one-colour-sphere-switch-action.md).
For the upper direction we may count triples $A,B,C$ in contracted
tables with trivial return quotient. In particular all three pairs
pass the cycle test and
$c(A)+c(B)+c(C)=n+2$. Use the
[triangle presentation of the six returns](summing-the-symmetric-sphere-fibre-over-three-unordered-partitions.md).
Each site has one relation $x_i y_i z_i=1$, with its three letters
constant on the cycles of $A,B,C$ respectively. Pin one $x$ and
one $y$. For the lower direction three passing pair tests and
triviality of this presentation suffice by the same dictionary.

Take the incidence graph of the $A,B$ cycles and keep just one
edge for each pair of endpoints. These parallel classes will be
called packets. Choose one representative per packet to get
$A_0,B_0$ by first returns. The pair remains connected since every
edge type is retained. It passes the cycle equality by restriction.
Let $J$ have one cycle per packet in the order inherited from $A$,
which is also the order inherited from $B$. Indeed restricting to a
packet gives two full cycles satisfying the pair test, so they
coincide. At a vertex the packets are noncrossing, by restricting
to its incident edges and using the prefix criterion. See
[the parallel class calculation](all-parallel-classes.md#orders-visible-from-either-side).

Let $\mathcal D$ group the packets by the joint orbits of $J,C$.
Two sites in one packet already have equal $x,y$ letters, hence
equal $z$ letters. Thus each orbit uses just one $z$ letter, and
all repeated rows on a packet become identical. Conversely a
solution on the simple graph pulls back uniquely, so (1) is the
same group.

The graph with packet vertices on one side, $C$ cycles on the
other and one edge per site is a forest. Indeed the exponent
matrix of the pinned triangle test is square and nonsingular. A
circuit, including a repeated edge, gives a binary sum of site
rows equal to zero, impossible. Thus
$$
                 \#\mathcal D=b+c(C)-n=b-v+2.
$$
This also follows from the [common-order forest](all-parallel-classes.md#the-forest-of-common-orders).

An unrestricted witness for the existence test is any such
$A,B,C$ with positive multiplicity for every edge of $G$,
the original vertex sets, the specified first returns and
the three pair tests, inducing the prescribed $\mathcal D$. Such a witness can have redundant
sites. First choose one representative per packet realizing the
specified first returns. In the graph of packets and $C$ cycles
these selected edges form a forest since each packet has degree
one there. Extend them to a spanning tree per component and take
first returns on just the sites of this spanning forest. Each
packet and each $C$ cycle survives. All three pairs stay connected.
For $A,B$ every packet remains, and for $A,C$ or $B,C$ the paths
in each component of the forest still connect every old incidence.
Restriction preserves the cycle equalities. Also the grouping and
the chosen first returns have not changed.

## Reducing the witness to trees

After this restriction the packet and $C$ graph is a forest.
Remove every unselected $C$ singleton. These are leaf vertices
in the forest. Each packet keeps its chosen site, so neither
connectivity nor the first returns are disturbed. At most one
fixed site remains in each packet. Keeping this optional site
allows a prescribed first return even for interspersed packets.

On the remaining sites replace each $C$ cycle $(i_1,\ldots,i_l)$
of length at least two by the path of pairs from $i_1$ to $i_l$
in this order. At each internal site put two consecutive copies in
both $A,B$, the first for its preceding neighbour and the second
for its following neighbour. The endpoints need one copy each.
Keep singleton sites fixed. Thus the new third permutation is
$T$ as in the test. The graph of links on the packets is a tree
on each nonsingleton part. Indeed this replaces every $C$ star of
the incidence forest by a tree on its neighbours and deletes leaf
stars. Hence there are $b-q=v-2$ links altogether.

The $A,B$ pair retains its equality by simultaneous consecutive
duplication. For the other pairs, write $A'$ for the expansion.
First return of $(A')^{-1}T$ to the last copies gives $A^{-1}C$.
From each site except the last of a path the crossing goes to the
first copy of the next site, followed by the old predecessor at
its last copy. From the last site one follows the first copies
back down to the initial site and then its old predecessor. No
cycle avoids the last copies. Thus the product count is unchanged,
and the added sites increase the third permutation cycle count by
exactly their number. Connectivity follows by the paths. The same
proof works at $B$.

Keep a last copy for each chosen representative. The witness size
is $2(v-2)+s$ where $s\le b$ counts fixed sites. Since $G$ is
connected, this is at most $3b$. This argument only needs existence
at some finite size. Conversely each tree witness has exactly the
required grouping and the same group (1), including the optional
fixed sites. The quotient passes on $n$ sites and hence contributes
at size $2n$. An unmarked output gives at most 48 readings of the
four colours and shores. A bitmap chooses the representatives
and one edge image identifies the first returns with $A_0,B_0$
by transitivity. Reading the $J,T$ orbits recovers the partition.
Summing over the sizes proves the first bound of (2).

## Recovering all the old orbits from their grouping

Fix $G,A_0,B_0,\mathcal D$ and $n$. We bound the original
witnesses, including ones with redundant sites, by $K_1^n$ up to
renaming. First record the $A,B$ pair anonymously, including
the representative bitmap and one representative image. This
costs $O(n)$ bits by the cycle equality and transitivity, using
a spanning tree and noncrossing pairs after its contraction.
Hence we now have fixed coordinates for $A,B,J$ and for the
partition $\mathcal U$ of the $n$ sites obtained by taking the
union of packets in each part of $\mathcal D$. We have given
no individual $C$ cycles.

Supply the charts $A,C$ and $B,C$ anonymously at linear cost.
Each chart can also carry $J$. For this use one noncrossing
partition per vertex on its $A$ or $B$ bank, as above. The two
charts thereby know the $\mathcal U$ blocks anonymously as
the joint orbits of $J,C$. Within a block a single image is
enough to propagate a bijection respecting $J,C$.

The circulation map from the graph on $A,B$ to the two-vertex
graph with one edge per $\mathcal U$ block is onto over the binary
field. Indeed keeping one site per packet suffices. The simple
graph has cycle rank $q-1$. A circulation projecting to zero
gives a dependence on the rows in (1), impossible since that
square matrix is nonsingular modulo two. Thus the image has
dimension $q-1$, as needed.

Use the [rooted permutation group argument](cycle-orders-from-rooted-subgroups-in-the-commutator-mother.md)
with blocks in place of single cycles. Here are the details.
Give one dart image on each shore. Retain the $A$ permutation
on the first shore and $B$ on the second. For an installed block
keep the matching across the shores, which is site identity in
fixed coordinates. For every uninstalled block retain only one
unordered star of its sites on each shore. Initially each shore
is connected by the transitivity of its chart. Once a block
is installed the entire structure is connected. In fact component
potentials have constant differences on each block and zero on
installed blocks. By surjectivity these differences vanish on
every circulation of the two-vertex graph, so all are equal and
therefore zero. Connectedness of $A,B$ finishes the assertion.

Install blocks in descending dyadic bands of sizes $(k/2,k]$
including $k=1$. With $l$ blocks in a band, the possible restrictions
of the current rooted isomorphisms to their $2l$ stars form a
permutation group coset. Every prime dividing its size is at most
$k$. Otherwise a rooted automorphism of prime order larger than
$k$ fixes everything by propagation through the permutations,
installed matchings and stars of size at most $k$. As in the
linked argument, the part of $(2l)!$ at primes at most $k$ has
logarithm $O(l\log(2k))$. This names the stars on the two anonymous
charts. Give one image per block between its stars and propagate
by $J,C$ to install the matching. The summed cost is $O(n)$.
The complete matching and one root identify the anonymous charts
with fixed coordinates, giving the whole $C$.

There are at most exponentially many ordered simple graphs here
up to renaming by the same pair count. Consequently the number of
contracted passing triples on $n$ sites is at most
$K_2^n\max_{b\le n} L_b$. The contracted reduction now proves the
other direction of (2).

The argument allows further grouping. On each of the two anonymous
charts suppose one can specify the same additional permutations in
the true coordinates at $O(n)$ total bit cost. Group the $\mathcal U$
blocks by the joint orbits with these extra permutations. At any
one prescribed grouping of sites in fixed coordinates the count
remains exponential. Surjectivity persists under further aggregation
and propagation uses all the specified permutations. For example
one can include the common parallel order in
$A^{-1}C,B^{-1}C$ in a contracted table, by the
[two parallel partitions](all-parallel-classes.md#the-two-parallel-partitions-at-once).
The orders of the extra permutations need not be supplied in
fixed coordinates.

[Checks](verify_simple_edge_partitions.py) test the spanning forests,
first returns, path expansion, the triangle substitutions and the
recovery of the grouping on both sides.
