# Three coupled plane permutations in the three-step mother

Take transitive coset actions of $F(P,R)$ with the three sets of
first returns
$$
                      PR^{-1},\qquad P^2R,\qquad PR^2 .
$$
This is [test I of the fixed slot lifts](two-universal-imprimitive-lifts-of-fixed-slot-matchings.md).
Words run from left to right. The case $P^3=1$ **as a permutation**
allows a test using just three rotations and a system of group
equations on their cycles. We restrict here to the case where every
pair of rotations is transitive.

## The triple and the count

Take three permutations $A,B,C$ on $d\ge1$ sites. Call a pair $X,Y$
plane when
$$
                  c(X)+c(Y)+c(XY)=d+2 ,
$$
with $c$ counting cycles including fixed points. This uses rotations
$X,Y$ at the two endpoint types of a bipartite chart, with one edge
per site. In particular this is the product convention.

Use one unknown $h$ per $A$-cycle and one $f$ per $C$-cycle. Write
$h_i,f_i$ for their values at site $i$. Pin one cycle of each type to
one, and define
$$
 z_i=h_i f_i^{-1},\qquad D_i=z_i z_{B^{-1}i}^{-1}.
$$
The remaining equations are
$$
 \begin{aligned}
 \prod_{i\in O} D_i&=1 &&(O\text{ an }A\text{-cycle}),\\
 \prod_{i\in O} z_i^{-1}D_i^{-1}z_i&=1 &&(O\text{ a }C\text{-cycle}).
 \end{aligned}                                                    \tag{1}
$$
Products are in forward cycle order.

**Test.** Form the three layers $0,1,2$ of size $d$. Both $P,R$
advance the layer modulo three, with transports
$$
                P=(1,1,1),\qquad R=(A^{-1},C^{-1},B^{-1}).
$$
For pairwise transitive triples this action passes if and only if
all three pairs are plane and (1) has only the trivial solution
in every group. In particular the count $J_d$ of such passing
triples up to simultaneous renaming satisfies
$$
                   J_d\le3 I_{3d}\le144 S_{72d}.                  \tag{2}
$$
Indeed, once one clock layer is specified, $P$ identifies the
layers and $R$ recovers the three permutations. There are only
three clock origins by transitivity. Apply the fixed slot bound
for the last inequality. Conversely, if $P^3=1$ as a permutation
in a passing action of test I, the forced three-step clock in that
bound gives these transports, though the pairwise transitivity
condition need not follow.

## From the free group to (1)

Contract the $P$ arrows from layers 1 and 2. The remaining $P$
arrows, from layer 0, are loops $\alpha$ on the sites. These still
carry group labels. Use the following invertible change of the
three $R$ arrows in the contracted graph, with $\alpha$ retained.
$$
            R_0=A^{-1}\alpha,\qquad R_1=\alpha^{-1}C^{-1},
            \qquad R_2=B^{-1}.
$$
For example $A=\alpha R_0^{-1}$ and $C=R_1^{-1}\alpha^{-1}$.
Directly reading the three starting layers, allowing inversion and
cyclic shift of relators, gives
$$
\begin{array}{c|ccc}
 &0&1&2\\ \hline
 PR^{-1} & A&C\alpha&B\\
 P^2R & B\alpha^{-1}&A\alpha^{-1}&C\\
 PR^2 & BC&AB\alpha^{-1}&CA .
\end{array}                                                       \tag{3}
$$
Each entry gives all its first returns. The rows advance zero
layers in total, so no shorter return crosses between the readings.

**Why planarity is necessary.** The cycle rank of the contracted
graph is $3d+1$. Put $s=c(A)+c(B)+c(C)$. The first two rows give
$2s$ words. The sum of the three plane inequalities bounds the last
row by $3d+6-2s$ words. There are five independent binary dependencies.
Each of the three lists
$$
 (A,C,CA),\qquad (B,C,BC),\qquad
 (A,B\alpha^{-1},AB\alpha^{-1})
$$
has sum zero over all its returns, counting arrow occurrences
modulo two. These dependencies have distinct mixed families.
Also, the sum of the returns of $A$ and $A\alpha^{-1}$, taken
together, is the sum of all $\alpha$ loops. The same holds for
the corresponding $B$ and $C$ pairs. Equating these three sums
gives two further independent dependencies using only the first
two rows. Full binary rank requires equality in all three plane
inequalities.

**Sufficiency and the exact group.** In a transitive plane pair
$X,Y$, labels satisfying the returns of $X,Y,XY$ have the form
$s_i^{-1}s_j$ on every arrow $i\to j$. This is the
[planar pair elimination](five-returns-for-directed-walks-in-the-free-mother.md#extracting-the-smaller-group)
applied to $X,Y^{-1}$. Equivalently normalize a spanning tree.
The pure and mixed returns form $d+2$ vertices in a connected
graph with one edge for each arrow, joining the pure and mixed
return using it. Removing the tree arrows leaves this graph
connected, since a cut supported on tree arrows would give a
nonempty even subgraph of the tree. There remain $d+1$ edges,
and leaf elimination kills the normalized labels.

Use the first pair $A,C$ to normalize all its arrows to one. For
$B,C$, the potential is constant on $C$-cycles, giving
$B_i=f_i^{-1}f_{Bi}$. For $A,B\alpha^{-1}$ it is constant on
$A$-cycles, so
$$
 B_i\alpha_{Bi}^{-1}=h_i^{-1}h_{Bi}.
$$
Each potential is free up to one left multiplier, as fixed by the
two pins. Hence
$$
 \alpha_i=h_i^{-1}D_i^{-1} h_i
         =f_i^{-1}z_i^{-1}D_i^{-1} z_i f_i .
$$
The remaining returns $A\alpha^{-1}$ and $C\alpha$ now give (1).
These substitutions work in either direction and use group
words. In particular a nontrivial solution of the pinned system
cannot be a residual change of labels at the sites.

## The integral test

Let $U$ be the matrix sending additive $h,f$ after the two pins to
$z_i=h_i-f_i$. Let $V$ be the indicator matrix of the $B$-cycles,
one column per cycle. Define $(Tz)_i=z_{B^{-1}i}$. With
$r=c(A)+c(C)-2$ the abelianization has square presentation
$$
                        U^{\mathsf T}(I-T)U                       \tag{4}
$$
of size $r$. The two missing rows are redundant because
$\sum_i D_i=0$ in additive notation. For real $z$,
$$
              z^{\mathsf T}(I-T)z
                   =\tfrac12\sum_i(z_i-z_{B^{-1}i})^2.
$$
Thus (4) is nonsingular exactly when $[U\ V]$ has independent
columns. In particular a pass requires $s\le d+2$.

If $s=d+2$, then
$$
            \det\big(U^{\mathsf T}(I-T)U\big)=\det[U\ V]^2 .       \tag{5}
$$
Choose one representative per $B$-cycle. The standard vectors
away from the representatives, followed by $V$, form a unimodular
basis. In this basis the bilinear form $I-T$ has zero last rows
and columns. Its other block has determinant one, since deleting
one site in each directed cycle leaves triangular blocks with
diagonal ones. The first $r$ coordinates of the columns of $U$
in that basis form a square matrix of determinant
$\pm\det[U\ V]$, proving (5).

## A nonabelian leaf test

Use the three sets of cycle names as vertices and make a triple
$([i]_A,[i]_B,[i]_C)$ for every site $i$. Repeated triples are
retained. Suppose one can remove every site, each time choosing
a site with a degree-one vertex in the remaining triples. Under
the three plane and transitivity tests, if $s=d+2$ then this
implies a pass.

Indeed, in addition to (1), the reverse product of $D_i$ on each
$B$-cycle telescopes to one. Once previously removed $D_i$'s are
one, the equation at a leaf forces the next $D_i$ to one. This
works also in the $C$ rows with their individual conjugations.
Hence $z$ is constant on each $B$-cycle, with value $g$ there,
and
$$
                         h_i=g_{[i]_B}f_i .                      \tag{6}
$$
Start with the last removed triple. The values of its three
vertices, one per type, satisfy a single equation (6). In reverse
order each earlier triple introduces exactly one new vertex.
The leaf condition gives at least one, and $s=d+2$
allows only one. So (6) forces every vertex to have the value of
its type on the last triple. The pins make the solution trivial.
For any complete peeling $s\ge d+2$ by this same count. Thus
$s=d+2$ is necessary as well by (4).

## How much of the registration remains

Say a vertex of the triple system is aligned if its two copies in
the respective pair charts have been paired and a cyclic
order-preserving bijection of their slots is known. Start by
aligning $t$ vertices and repeatedly apply the rule that two
aligned vertices of any triple align the third. The number of
anonymous triples admitting a start of size at most $t$ that
reaches every vertex is at most
$$
                         \exp(O(d))\,d^t .                        \tag{7}
$$
This bound assumes the three plane and connectivity tests and
does not require a group pass.

Store the three charts separately as anonymous rooted plane maps
with their two endpoint colours. Each takes $O(d)$ bits. For
example record a rooted plane spanning tree, the numbers of
remaining half-edges at its corners, and the noncrossing matching
in contour order. Canonically number all slots in each recording.
For each vertex type choose one of its charts as the source.
Mark the starting vertices in the source charts by bitmaps. For
each such vertex send where its first slot goes in the other
chart of that type, at most $d$ choices. This fixes every slot by
the given rotations.

If $B,C$ are aligned at the ends of an edge of the $B,C$ chart,
its two slots select an edge of the $A,B$ chart and an edge of the
$A,C$ chart. Their $A$ endpoints must correspond and the selected
slots fix that alignment. The same applies to either other pair.
Use any deterministic order of all available applications.
Consistent data always extend the true alignments, so no schedule
is needed. Once all vertices are aligned, identify the edge names
via the three slot correspondences to recover $A,B,C$ up to
simultaneous renaming.

For the passing leaf test, two vertices of the last triple suffice
by reversing the deletions. Thus leaf propagation alone allows
only exponentially many anonymous actions. More generally (7)
gives the same conclusion for $t=O(d/\log(2d))$.

## A family beyond leaves

Take even $d\ge6$ on $0,\ldots,d-1$ with
$$
 \begin{aligned}
 A&=(0\,1)(2\,3)\cdots(d-2\ d-1),\\
 C&=(1\,2)(3\,4)\cdots(d-1\ 0),\\
 B&=(0\,1\,2)(3\,4\,\ldots\,d-1).
 \end{aligned}
$$
All pairs are transitive and plane. In $A,C$ the two matchings
make one alternating cycle. In either pair with $B$ there is one
matching edge across the two $B$ cycles, and all internal pairs
are consecutive. Removing these pairs successively leaves the
single connecting edge, proving the plane equalities.

No vertex is a leaf. The returns of $A\alpha^{-1}$ and $C\alpha$
force $\alpha$ values on paired sites to be inverse. In particular
$D_0$ and $D_1$ are inverse, since $h_0=h_1$. The reverse product
on the first $B$-cycle forces $D_2=1$, so $\alpha_2=1$ and all
$\alpha_i$ are one by connectivity. Now $z$ is constant on each
$B$-cycle. Each $A$ pair except $(2\,3)$ is internal to such a
cycle and (6) forces $f$ equal at its ends. Together with all $C$
pairs these edges still form a connected path. Hence $f$ is
constant. The crossing $A$ pair then identifies the two $g$
values and all $h$ are equal. This proves the full group test.
For comparison, at $d=4$ take the three distinct perfect
matchings. All pair conditions hold but (5) gives determinant
four.

[Signed reductions, group identities, ranks, peeling and registration checks](verify_three_coupled_plane_permutations.py)
