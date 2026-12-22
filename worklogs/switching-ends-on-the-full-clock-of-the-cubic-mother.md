# Switching ends on the full clock of the cubic mother

In the [full clock reduction](one-perfect-matching-on-the-full-cubic-clock.md)
of the mother group
$$
 \Lambda=\langle r,s,t\mid r^3=s^2=t^2=(rt)^2=(st)^3=1\rangle
         =S_3*_{C_2}S_3
$$
the free transport in a six-block action is the numerical full cycle
$L$ on $2k$ sites. Products act rightmost first. Take a fixed-point-free
involution $B$ and put
$$
             Z=BL,\qquad V=LBL^{-1},\qquad W=VZ .
$$
Thus $L^2=VLZ$. Write $c$ for cycle count. The tests are $cZ+cW=k+2$
and triviality of the stabilizer quotient
$$
              \langle s_i \mid s_{Bi}=s_i^{-1},
                  \quad s_i s_{Li}=s_{LBi}\rangle .
$$
One equation per pair suffices after the inversions. The number passing
is at most $96k S_{12k}$. Conversely an exponential upper bound on these
passing counts suffices for the unrestricted upper bound, even with all
$Z$ cycles of length at most twelve.

## One bound using two partitions

Let $a$ be the number of orbits of $\langle B,V\rangle$.
For $D$ obtained by retaining any subset of the transpositions of $B$,
set
$$
 u(B)=\max_D(c(LD)-1),\qquad
             \delta(B)=k+1-a-u(B).
$$
If $I_D$ is the binary interlacement matrix of the retained pairs,
then $u(B)=\max_D\dim\ker I_D$ by the
[switched successor identity](the-successor-matrix-and-signed-interlacement-on-the-cubic-clock.md).
In particular $u$ is at least the size $\alpha$ of a maximum noncrossing
submatching. Always
$$
             0\le\delta\le k+1-a-\alpha .
$$
For each integer $d\ge0$ the number of **numbered matchings** with
$\delta\le d$ is at most
$$
                          C^k d! .                              \tag{1}
$$
This holds before either test on $\Lambda$. The earlier
interlacement-rank count uses $r=k+1-cZ$. Taking $D=B$ gives
$\delta\le r+1-a$. Thus (1) saves at least $a-1$ in the factorial
argument and additionally the entire gain from switching ends.
In particular the bound is exponential when $a+\alpha\ge
k-O(k/\log(2k))$. This allows simultaneous linear growth of $r$
and of the number of pairs that must be deleted to get a noncrossing
matching.

## A signed permutation count

Fix a maximizing $D$ and write $R=LD$. The pair $R,B$ is transitive
since $D$ preserves each $B$ orbit and $RD=L$. Crucially
$RBR^{-1}=V$. As in the [doubled conjugator count](binary-gradients-and-dihedral-pieces-in-the-flag-mother.md)
take two copies and use
$$
 T=(R,R^{-1}),\qquad E(i,\pm)=(Bi,\mp),\qquad J(i,\pm)=(i,\mp).
$$
Here $JTJ=T^{-1}$ and $JE=EJ$. Squaring $TE$ on the plus copy
gives $VB$. This has two cycles on each alternating component,
including a doubled edge. Hence $c(TE)=2a$ independently of $D$.

Work on the pairs of copies so that the factorial is $d!$ even
when the doubled system is connected. A signed rotation record
consists of a graph with cyclic order at each vertex and one bit
per edge. Equivalently it has permutations $T,E,J$ as above except
that $E$ can preserve or exchange signs on each individual edge.
Vertices are pairs of $T$ cycles exchanged by $J$, ends are $J$
pairs and $E$ matches the ends. Reversing one vertex order and
changing the sign convention at that vertex preserves this
description up to relabelling on the two copies.

The dual record is given by
$$
                 T^*=TE,\qquad E^*=E,\qquad J^*=EJ .
$$
This operation squares to the identity. The new exchange reverses
the new rotation and commutes with the edge involution. It exchanges
distinct rotation cycles. In fact neither $EJ$ nor $(TE)(EJ)=TJ$
fixes a site, since an edge has distinct ends and the old exchange
swaps distinct cycles. On a preserved cyclic list one of a reflection
and its one-step translate has a fixed site. This proves the claim.
The underlying graph remains connected since the joint orbit
partition of the three permutations stays unchanged.

In any such connected record let $v,l,f$ be respectively the
numbers of vertex pairs of cycles, edges and dual vertex pairs of
cycles. Choose a spanning tree and make its bits sign-preserving by
choosing the sign conventions out from a root. Contract each tree
edge by splicing the two cyclic lists and deleting its ends. On
both copies this simply bypasses those ends on the $TE$ circuits,
so $f$ is unchanged. A circuit could disappear only if both ends
formed an entire two-vertex component with no other edges, in
which case the empty one-vertex order counts as one circuit pair.
Record the rooted ordered tree, the old sign choices, and the
counts of surviving ends in its successive corners. These cost
$O(l+1)$ bits by the ordered tree contour and weak compositions.
The contracted cyclic order is their concatenation in contour
order. A starting position and choice of copy suffice to reverse
the operation, using one corner for a singleton tree.

Take the dual of the resulting one-vertex system. It has $f$
vertices, $l-v+1$ edges and one dual vertex. Thus $l-v+2-f\ge0$
by connectedness. Record another rooted ordered spanning tree
and the positions of the remaining ends in its corners. There
are $2(l-v+2-f)$ of them. Only their pairing and the edge bits
remain. If no edges survived the first tree, omit the second
record. Inverse duality and inverse splicing recover the entire
record. This argument also allows loops and repeated edges.

For our permutations $(v,l,f)=(1+u,k,a)$, leaving precisely
$\delta$ pairs in the second record. Their pairing costs at most
$(2\delta-1)!!\le 2^\delta\delta!$, with the empty pairing counted
once. Mark the original plus copy at each end, read $R,B$ and the
subset $D$ using one bit per pair, and recover the numbering by
choosing the site numbered zero on $L$. There are only $2k$ choices
for this last step. This proves (1).

## Two independent contributions on genuine passes

Concatenate arbitrary blocks of the two types below on the clock,
pairing a lowercase entry with its uppercase occurrence. Each block
has its own five letters. Write $p,q$ for the counts of types $P,Q$.
$$
 P=a\,A\,b\,c\,B\,d\,e\,C\,E\,D,\qquad
 Q=a\,A\,b\,c\,B\,d\,C\,e\,D\,E .
$$
For $p+q>0$ every such matching passes. Its statistics are
$$
\begin{array}{c|c}
 k&5(p+q)\\
 cZ&1+3p+q\\
 cW&1+2p+4q\\
 a\ \text{(orbit count)}&1+p\\
 u=\alpha&4p+3q\\
 r&2p+4q\\
 \delta&2q .
\end{array}
$$
Indeed the first two pairs force $b=1,d=c$. In $P$ the $c,e$
pairs give $c=e^{-1}$ and $e c^{-1}=d^{-1}$, hence $c=1$.
In $Q$ the $c,d$ pairs give $c=e$ and $d c^{-1}=e^{-1}$,
again giving $c=1$. The remaining pair gives $a=1$ in the next
block. This uses the full group relations.

Number entries within a block from zero. In $Z$ the cycles
through 9 concatenate across all blocks, leaving respectively
three and one other cycles. In the overlay of $B,V$ the shifted
edge ending at 0 instead ends at the next 0. Cutting this one
edge per block and rejoining makes one common circuit, leaving
the circuit on $3,7,5,9$ of each $P$. In $W$ the $(2,9)$ cycles
concatenate. The cycle through 0 in each block simply uses the
next 0 instead. The other cycles are $(1,8,3)$ for $P$ and
$(1,7,3),(5),(6)$ for $Q$. This gives $cZ+cW=k+2$. The
coefficient action is transitive as well. For a binary label
$f$ constant on coefficient orbits, $x_i=f_i+f_{Li}$ satisfies
$x_i+x_{Li}=x_{Zi}$ by $L^2=VLZ$. Setting $s_i=x_{L^{-1}i}$
then gives the additive pair equations, so $f$ is constant.

The interlacement matrix splits over the blocks. Apart from the
isolated $a$, the crossing graph is a three-leaf star centred
at $c$ in $P$ and the path $b,c,d,e$ in $Q$. In either graph
the largest induced binary nullity equals the independence number.
For the star keep the leaves, and for the path keep alternate
vertices. Including any edge gives rank at least two on the
chosen vertices, proving optimality in both cases. This gives
the last three entries of the table.

Thus $q=0$ realizes the two savings simultaneously, with $r=2p$
and $\delta=0$. Conversely $p=0$ has linear $\delta$ even after
optimizing every switch. These examples use the full clock test
without the optional length cutoff. The count (1) leaves a factorial
in the latter regime. This does not assert factorial growth of the
number passing there.

[Checks of the two-copy permutations, tree splicing and the block formulas](verify_switching_cubic_clock.py).
