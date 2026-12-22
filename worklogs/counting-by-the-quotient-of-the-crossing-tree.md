# Counting by the quotient of the crossing tree

Use the [four-involution mother](a-tree-of-crossing-chords-and-one-matching-in-the-involution-mother.md).
On the $2m$ numbered ends fix $A,B,C$ with $A,B$ consecutive
alternating and the crossing graph $T$ of the $C$ chords a tree.
Let $M$ reverse the three prescribed bits. For $F=A,B,C$, write
$p_F$ for the number of alternating $FM$ circuits.

Partition the vertices of $T$ by the $CM$ circuits, obtaining
$\mathcal P$. Identify the vertices in each part, retaining
multiplicities of edges. Write $L_{\mathcal P}$ for the binary
Laplacian of this quotient. Then
$$
 \boxed{\quad\text{full binary return rank}\quad\Longleftrightarrow\quad
       \operatorname{rank}L_{\mathcal P}=m+1-p_A-p_B.\quad}         \tag{1}
$$
The binary condition here concerns the three lists of words on
the $M$ letters. A pass of the stabilizer test implies it.

**Counting theorem.** For a fixed partition $\mathcal P$ there
are at most $2^{m-1}\operatorname{Cat}_m$ possible $M$ passing
(1), with no limit on the part sizes. More generally fix a
partition $\mathcal R$ and allow any refinement $\mathcal P$
satisfying
$$
       \operatorname{rank} L_{\mathcal P}-
       \operatorname{rank} L_{\mathcal R}\le k .
$$
There are at most $K^m k!$ such matchings passing (1). Thus it
suffices for an exponential bound to describe **coarsenings** at
exponential cost with rank loss $O(m/\log(2m))$. No identities of
the letters in the $AM,BM$ circuits, or orders inside any circuit,
are needed.

## A projection from the circular order

All spaces in this proof are binary. Let $D$ on the numbered ends
have ones strictly above the diagonal, zeros below, and diagonal
one at even positions only. Denote by $L_F$ the space of functions
constant on pairs of $F$, using a matching subscript to distinguish
this space from a Laplacian. Set $P_F=L_M\cap L_F$.

The form $D$ restricted to $L_M$ is the crossing matrix of $M$,
in the basis of pair indicators. Indeed the off-diagonal entry
counts the comparisons between two pairs, odd exactly when they
alternate. The self-entry is zero because each $M$ pair has one
even end. The radical is precisely
$$
                            P_A+P_B.                               \tag{2}
$$
In fact $L_M^\perp=L_M$ under the ordinary dot product, so the
radical condition on $z\in L_M$ is $Dz\in L_M$. For every $z$
of even total, the suffix sums give $Dz\in L_B$ and $z+Dz\in L_A$.
This proves inclusion in the right side. Conversely $D$ kills
$L_A$ and sends $L_B$ to constants, proving (2). Since $A,B$
are jointly transitive the rank on $L_M$ is $m+1-p_A-p_B$.

Full binary rank means precisely $L_M=P_A+P_B+P_C$, because
the individual circuit vectors are the indicators of the orbits
of $M,F$. By (2) this holds if and only if the rank on $P_C$
equals the rank on $L_M$. Indeed an equal rank forces the image
of $P_C$ to fill the quotient by the radical, and conversely
a surjection preserves rank.

On $L_C$ the same comparison of distinct pairs gives adjacency
in $T$. The self-entry for a chord is one plus its number of
even ends modulo two. This equals the parity of the number of
ends strictly inside the chord, hence its degree parity. So the
form on $L_C$ is exactly the binary Laplacian of $T$. Its further
restriction to $P_C$ sums the rows and columns in each part of
$\mathcal P$, giving $L_{\mathcal P}$. This proves (1).

In this particular tree the quotient is bipartite. The bit
$\epsilon_{AC}+\epsilon_{BC}$ is constant on both $C$ and $M$.
At each triangle expansion the new chord and the old chord it
crosses take opposite values of this bit, since either local
$A$ or $B$ turn between them flips just one summand. The same
holds on the initial two chords. This gives the bipartition.
Also $L_{\mathcal P}$ has zero diagonal, as $D$ is alternating
on $L_M$. Thus in the version with $p_A+p_B+p_C=m+3$, (1) says
that both parts have the same size $h$ and the binary biadjacency
matrix has rank $h-1$. Indeed the rank required is $p_C-2$,
and the biadjacency matrix kills the constants on both sides.

## Eliminating a known coarsening

Let $U$ consist of the indicators of the parts of $\mathcal R$,
viewed as subsets of the $2m$ ends. For any eligible $M$ these
indicators lie in $P_C$. Choose a maximal nonsingular principal
block $Q$ of $L_{\mathcal R}$, retaining the corresponding columns
of $U$ in a matrix $Z$. Its order is $\operatorname{rank}L_{\mathcal R}$
by choosing a coordinate basis modulo the radical. The matrix and
selection are known before choosing $M$.

On all $2m$ ends use the correction
$$
                     D'=D+(DZ)Q^{-1}(DZ)^\top.
$$
For rank zero use $D'=D$. The correction is symmetric and alternating,
so off the diagonal $D'$ is still a tournament. On $L_M$ the form
$D$ is symmetric. Consequently the correction on $L_M$ removes
exactly the selected nonsingular block by the Schur complement.
The remaining form has rank at most $k$ by (1).

At rank zero the [tournament pairing bound](counting-pairings-with-a-prescribed-crossing-correction.md)
gives $2^{m-1}\operatorname{Cat}_m$, since every comparison sum
between two distinct pairs vanishes. In particular this applies
when $\mathcal R=\mathcal P$. For residual rank $j\le k$ choose
a nonsingular principal minor of order $j$ on the unknown pairs.
Give its ends and pairing, costing at most
$\binom{2m}{2j}2^j j!$ choices. A second Schur complement using
these known pair indicators and $D'$ gives another tournament,
now zero between the remaining pairs. Its correction is alternating
since the pivot matrix was nonsingular alternating. Applying the
same bound on the remaining ends proves the counting theorem.

For example, suppose apart from at most $k$ parts the circuit
partition is noncrossing in some prescribed order of the $C$
chords, with no restriction on how many chords lie in the
exceptional parts. Mark their union and give the noncrossing
partition on the other chords. This costs at most exponentially
many choices by the Catalan bound. Merge all exceptional parts
into one. The rank loss is at most $2k$, by restricting a bilinear
form to a subspace of codimension at most $k$. Thus even when most
chords are exceptional the count is exponential for
$k=O(m/\log(2m))$.

[Checks of the crossing Laplacian, binary rank and corrections](verify_crossing_tree_quotient.py)
