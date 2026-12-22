# Arbitrary orders in the four-block mother

In the [five-return mother](five-returns-for-directed-walks-in-the-free-mother.md)
$\Phi=F(x,y,t)$ fix the quotient on four blocks
$$
             x=(0\,3\,2),\qquad y=(0\,1\,2),\qquad t=(0\,3).
$$
Use first returns of $x,y,t,xy^{-1},xty^{-1}t^{-1}$ in path
order. Compose functions rightmost first. Here is a lower-bound
test with one permutation $H$ of **arbitrary** order. It includes
the case where $H$ is a single cycle, and permits cycles of
different lengths simultaneously.

Fix $\rho,\sigma$ on $d$ indices with
$$
 \langle\rho,\sigma\rangle\text{ transitive},\qquad
 c(\rho)+c(\sigma)+c(\rho\sigma)=d+2.
$$
Write $a=c(\rho\sigma)-1$ and $|T|=d-c(T)$. Put
$$
                V=\sigma H^{-1},\qquad Y=H^2\sigma H^{-2}.
$$
Require
$$
                |V|=a,\qquad c(\rho Y)=a+1,                       \tag{1}
$$
and the following group criterion on $d$ letters $h_i$.
The positive products on the cycles of $\rho$ and $\sigma^{-1}$
are one. In addition require
$$
            w_i=h_{Hi}h_i\quad\text{constant on each }V
                     \text{ cycle}.                            \tag{2}
$$
These relations must force all letters to one in every group.
There is no requirement on the order of $V$.

At any fixed numerical pair the count is bounded by
$$
                         384d\, S_{16d}.                         \tag{3}
$$
One may also sum over the fixed pairs up to simultaneous naming
at a cost of at most $16^d$, by putting each connected pair
$\rho,\sigma^{-1}$ under a common full cycle as two noncrossing
prefixes. Thus any family with unbounded log count per index
suffices even if spread across the fixed pairs.

## The homomorphism to the imprimitive group

As in the [four-block lift](primitive-tree-actions-and-a-four-block-lift.md#the-same-count-in-four-blocks)
use $S,A,B,O$ for blocks $0,1,2,3$ and
$$
 \begin{array}{c|cc}
 & \text{between blocks} &\text{other moves}\\
 y\mapsto X &(S_i\,A_i\,B_i)&O_i\mapsto O_{\rho i}\\
 x\mapsto R &(S_i\,O_i\,B_i)&A_i\mapsto A_{\sigma^{-1}i}\\
 t\mapsto L &(S_i\,O_{H i})& A_i\mapsto A_i,\quad B_i\mapsto B_{V i}.
 \end{array}
$$
The fixed pair $X,R$ is transitive and $c(RX^{-1})=d+c(\rho\sigma)$.
Also $c(X)+c(R)=2d+c(\rho)+c(\sigma)$ and
$c(L)=2d+c(V)=c(X)+c(R)-1$ by (1). The other product is
$$
\begin{aligned}
   LRL^{-1}X^{-1}:\quad
   S_i&\mapsto O_{HV^{-1}i},   &O_i&\mapsto S_{H^{-2}\rho^{-1}i},\\
   A_i&\mapsto B_{\sigma i},  &B_i&\mapsto A_{\sigma^{-1}i}.
\end{aligned}
$$
Its cycle count is $d+c(\rho H^2 V H^{-1})=d+c(\rho Y)$ by
first return and taking inverses.

In one letter per $L$ cycle the two positive triples at index
$i$ give $s_i a_i b_i=s_i o_i b_i=1$. Thus
$a_i=o_i=h_i$, $s_i=h_{Hi}$ and $b_i=(h_{Hi}h_i)^{-1}$.
The $V$ identifications are exactly (2), and the remaining two
positive lists are those stated. These reversible substitutions
give the whole group. At a pass, $X,LRL^{-1}$ are transitive
together because each orbit gives a separate binary dependence
in the product rows on $L$ letters and the rank leaves room
for only one. Now the
[balanced five-return test](erasing-entire-letter-cycles-in-the-five-return-mother.md)
gives normal generation of the stabilizer. The five-return
bound gives $96 S_{16d}$ simultaneous classes. The centralizer
of $X,R$ has size at most $4d$ by transitivity and $L$ recovers
$H$. This proves (3).

In fact $\rho,Y$ are transitive together. In the switched pair
the $X$ triples identify $S_i,A_i,B_i$ for orbit purposes.
The transported $R$ triples identify $O_{H^2 j},S_j,B_{\sigma j}$
by setting $i=Hj$. The remaining steps are $\sigma^{-1}$ at
$A$ and $\rho$ at $O$. Thus the joint orbits on the $O$ indices
are exactly those of $\rho,Y$.

## A bound by the transposition length of the square

The following rank condition holds already over $\mathbf F_2$. The
$\rho,\sigma^{-1}$ rows before (2) have rank $c(\rho)+c(\sigma)-1$,
since the bipartite incidence graph is connected. Thus the $a$
comparisons in (2), using a tree on each $V$ cycle, must be
independent even before restriction to the kernel of the rows.

On all binary $h$, the possible $w$ are precisely the vectors
with zero sum on each $H$ cycle. A linear dependence of the
comparisons exists whenever a nonzero vector constant on $H$
cycles sums to zero on every $V$ cycle, since the comparison
vectors span exactly the space with zero sums on $V$ cycles.
Thus the $c(H)$ by $c(V)$ matrix of intersection sizes has
full row rank over the binary field. It does not imply that
$\sigma$ preserves the cycles of $H$. On sites $0,1,2,3$ take
$$
    \rho=(2\,3),\quad \sigma=(0\,1\,2\,3),\quad H=(1\,2\,3),
       \quad V=(0\,1).
$$
Here $c(\rho Y)=c(\rho\sigma)=2$. The $\rho$ products give $h_0=h_1=1$
and $h_2 h_3=1$. The equality $w_0=w_1$ then forces $h_2=1$,
so this is a full group pass with $V=\sigma H^{-1}$.

For the actual bound, put
$$
   s=c(\sigma),\quad b=\#\operatorname{Orb}(\sigma,H),\qquad
   2g=d+2b-s-c(H)-c(V).
$$
This is the nonnegative even cycle deficit of the pair
$\sigma,H$. We have
$$
          s-b+2g\ \le\ |H^2|,\qquad
     \#\{H\text{ passing with } |H^2|\le k\}\le C^d d^k.        \tag{4}
$$

Indeed over the binary field the space of possible $w$ is
contained in the sum of the $H$-constant vectors and a space
of dimension $|H^2|$. On a cycle of length $l$, the even-sum
space has dimension $l-1$ and contains the nonzero constant
vector precisely for $l$ even. Thus the dimension remaining
after quotienting by constants is $l-\gcd(2,l)$. On all
$H$-constant vectors the comparisons in (2) have rank
$c(H)-b$, since $\langle H,V\rangle=\langle H,\sigma\rangle$.
Consequently
$$
            a\le c(H)-b+|H^2|.
$$
Substitution of $a=s+c(H)-2b+2g$ proves the first inequality.

For the count we give the details for one transitive pair on
$m$ sites with deficit $2j$, up to naming with a marked site.
The bipartite graph on cycles with rotations $\sigma,H^{-1}$
has $m$ edges and $c(V)$ face cycles (follow an edge then a
rotation, returning to the same shore). Mark a spanning tree.
Its ordered traversal and the counts of other half edges in
the gaps of its rotations cost at most $C_0^m$ by parentheses
and compositions. Contract the tree by splicing rotations,
retaining the cyclic order of all other ends. Thus there is a
single list with $r$ chords and $r+1-2j$ face cycles. Contraction
preserves the face count by first return, with one empty face
for a tree.


The adjacency graph of faces across these chords is connected,
since the face permutation and the pairing generate the single
list rotation. Delete chords of a spanning tree there, merging
two distinct face cycles at each step. This leaves $2j$ chords
with one face. Record their ends by a subset, and their pairing
in at most $(4j)^{2j}$ ways, interpreted as one for $j=0$.
With the skipped positions restored but unpaired, there is still
a single known face order. All deleted chords split that face
successively on restoration, even when restored in arbitrary
order since the final increase is maximal. Thus they are
noncrossing in that order and cost at most $4^r$ readings.
Expanding the initial tree with the recorded gaps restores
the pair. The mark costs at most $m$ possibilities.

At fixed numerical $\sigma$, take components successively by
the least unused site, using that site as mark. Their sizes
cost a composition, and the sum of their $j$ values is $g$.
For each remaining $\sigma$ cycle in a component supply the
image of one representative, costing at most $d$ and restoring
all its names. This costs $d^{s-b}$ in total. Absorbing all
constant powers gives $C^d d^{2g+s-b}$ as needed.

In particular involutive $H$ preserves every $\sigma$ cycle
and has zero deficit there. The same exponential count holds
whenever $|H^2|=O(d/\log(2d))$, without any bound on the
individual cycle lengths.

## When the order in each component is full and noncrossing

Suppose that in each joint orbit $H$ is one cycle and $\sigma$
is a noncrossing prefix of it. Equivalently $c(H)=b$ and
$g=0$. In this case (2) can be replaced by the positive products
on the cycles of $Y^{-1}$. The others, on $\rho,\sigma^{-1}$,
stay unchanged.

Indeed set $\kappa=H^2\sigma^{-1}=HV^{-1}$ and $g_i=h_{\kappa i}$.
The positive $Y^{-1}$ products are the $g$ products in
$\sigma^{-1}$ order. Equality of $w_i$ and $w_{V^{-1}i}$
is exactly
$$
                   g_i=h_{Hi}h_i h_{V^{-1}i}^{-1}.
$$
Since $V^{-1}=H\sigma^{-1}$, these equations telescope around
each $\sigma^{-1}$ product and imply the required words.

For the converse the bipartite graph on cycles of $\sigma,V$
with edges the sites is a forest. Its components are the joint
orbits and $c(\sigma)+c(V)=d+b$. At a $V$ vertex all but one
comparisons imply the last around the cycle. At a $\sigma$
vertex all but one displayed substitutions force the last by
the two equal products, with telescope cancellation valid in
any group. Thus the forest gives all substitutions by deleting
leaves.

The [six-cycle restriction](four_block_joiners.md) already
retains the unrestricted counting problem. In it $g=0$ and
each cycle of $H$ joins two triples of $\sigma$. So even in
the forest situation it remains essential to count which
cycles are joined across the fixed lists.

[Checks of the general lift and the rank estimate](verify_arbitrary_four_block.py).
