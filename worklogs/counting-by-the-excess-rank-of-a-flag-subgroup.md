# Counting by the excess rank of a flag subgroup

Let $\Gamma=A_4*_{C_3}S_3$ and let $H$ have index $12N$, with both
finite factors acting freely on cosets. Use the
[flag coordinates](a-quarter-bound-in-the-flag-mother.md#the-return-matrix)
with $g=N+1$. We assume the one-vertex orbit counts and full binary
return rank. In particular these hypotheses apply to the one-vertex
actions with $H=R_H$, where $R_H$ is the normal closure in $H$ of
the first returns of $b^{-1}t$. We count conjugacy classes.

Choose a spanning tree $T$ on the $A_4$ packets, using the $S_3$
orbits as links. We construct a subgroup $U_T\le F_g$ below.
Write
$$
 r_T=\operatorname{rk} U_T-g,\qquad
 L=\sum_p d_p\log(2+d_p),
$$
where $p$ ranges over the $g$ alternating returns up to reversal
and $d_p$ counts the crossings in that circuit, so $\sum_p d_p=6N$.

**Bound.** For $L\le L_0$ and some $T$ with $r_T\le r$ the log count is at most
$$
                    \frac{16}{83}r\log(1+r)+O(N+L_0).              \tag{1}
$$
The same bound holds with a potentially smaller parameter $d_T$
in place of $r_T$. For bounded return lengths the remainder is
linear. In particular $r=O(N/\log(2+N))$ suffices for an exponential
bound in this case. By the [bounded-degree reduction](../bounded-degree-one-vertex-recoding.md)
it suffices to handle $d_p\le24$ for the general exponential question.

The proof uses evaluations on an explicitly computable kernel.
There is no need to know which folded edges carry the same free
generator at different states. We give the decoder since the
existence of the folded graph alone would not bound the count.

## The free subgroup

Use the four involutions $s_0,s_1,s_2,s_3$ on the doubled flags.
Write $ij$ for an orbit under $s_i,s_j$, and similarly for triples.
The $012$ orbits are the packets and $013$ the links. The $123$
action is transitive. The $023$ orbits are the $g$ labels $p$,
each having two $23$ orbits as ends, interchanged by $s_0$.
Choose one end as the tail of each $p$.

Start with $12$ classes and identify across $s_3$ on $T$.
There are $N+3$ classes since a fresh packet brings one new class.
Draw an arc labelled $p$ from $[x]$ to $[s_0x]$ for each flag $x$
in the tail of $p$. The graph is connected, since the six local
arcs of each packet give a complete graph before the tree joins.
The labels of based closed walks, read inversely on backwards
traversals, form $U_T$. Changing the base conjugates this subgroup.
Fold arcs of the same label at a common source or a common target,
keeping one copy and identifying the opposite ends. Write $\Delta$
for the result. Its closed walk group maps injectively to $F_g$
by determinism, and the image is unchanged since each newly joined
pair was linked by a path of trivial label. Thus
$$
                \operatorname{rk} U_T=|E(\Delta)|-|V(\Delta)|+1 .
$$

This is the first of the [two projected subgroups](stallings-cores-of-the-two-projections-in-the-cubic-mother.md)
in order $(A,B,C,D)=(3,0,2,1)$. Indeed, in the $AC$ tree take
both halves on $T$ and one half on every remaining link. In the
$BD$ tree take the tail end of each $p$. Contracting the tree
$p$ arcs attaches the packet and link edge occurrences to their
tail corners. Contracting the tree $q$ arcs attaches the link
corners to a packet, and to both packets on $T$. Each surviving
$p$ arc from a link duplicates a packet arc. This leaves exactly
the graph just defined. In particular the [common quotient](integrating-the-return-equations-in-the-cubic-mother.md)
identifies $H/R_H$ with $F_g/\langle\!\langle U_T\rangle\!\rangle$.
The counting argument below uses only binary rank.

## Naming all the folded edges before finding the matching

Use the [relative addresses](relative-addresses-and-all-directed-folds-in-the-flag-mother.md)
on the $123$ graph. The face rule there follows from the directed
folds. In fact if $x\sim s_3x$, then $s_1x\sim s_3s_1x$ since
$s_1$ preserves classes and commutes with $s_3$. Also $s_0x\sim
s_3s_0x$ by a directed fold on the two occurrences $x,s_3x$
at the same end. Thus the rule propagates around the whole link.
In the final state, two flag occurrences represent the same
directed edge exactly when they are at the same end and in the
same class. This test is available from the alternating word
queries for bounded degrees.

Here is another record that also handles unbounded periods.
In the plane $123$ graph add one new site $u$ to every $23$
circuit, adjacent to each flag in that circuit. This is still
plane since the two-colour circuits are the rotation circuits.
Write $u(x)$ for the site joined to $x$. The graph has $O(N)$
edges. Give all sites and flags distinct integer addresses $a$
in a consecutive interval. The sum of
$\log(2+|a(x)-a(y)|)$ over graph edges can be made $O(N+L)$.

Indeed use the same recursive planar separator layout as for
bounded degree. At a split on $m$ vertices the $O(\sqrt m)$
separator vertices of original degree at most $m^{1/4}$ cost
$O(m^{3/4}\log(2+m))$ in all. This sums to $O(N)$ by charging
each vertex on its chain of geometrically shrinking parts.
Every remaining cut edge has a separator end of original
degree $d>m^{1/4}$, so it costs $O(\log(2+d))$. Each such edge
is charged only once. The original flags have bounded degree,
and each of the two added sites for $p$ has degree $2d_p$. This
gives the asserted bound.

Record the ordered packet tree and local frames as usual. At
each named flag supply the signed differences for $s_1,s_2,s_3$
and
$$
                        b(x)=a(u(x))-a(x).
$$
No name of an added site is sent. Integrate the visible differences
in each class, up to a separate additive constant. At flags $x,y$
in one class compare the relative addresses plus $b(x),b(y)$.
Equality tests exactly whether they belong to the same end.
On equality join $s_0x$ to $s_0y$ with signed difference
$b(s_0x)-b(s_0y)$, since the two flags belong to the same
opposite end. Iterate until stable. This performs exactly the
directed folds. The same comparisons now give the partition into
directed edges. Pair opposite readings via $s_0$. All folded edge
names are therefore known at cost $O(N+L)$ bits, without absolute
class origins.

## A kernel that sees the pairs

Each $01$ orbit off $T$ is a site, with three slots given by
its $s_0$ pairs. There are $2g$ sites. Form the binary matrix $W$
with rows the folded edges, one column per site, adding its three
slots in the just recovered edge names. The column is a closed
three-step chain in $\Delta$, so
$$
                    \operatorname{rank}W\le g+r_T.
$$
In fact equality holds by the
[two circuits at a star](stallings-cores-of-the-two-projections-in-the-cubic-mother.md#the-two-circuits-at-a-star).
Only the inequality is needed.

For the proof project each folded edge to its generator $p$ by
a map $\pi$. The two sites of a true pair give identical columns
of $\pi W$, and taking one per pair gives the transpose of the
binary return matrix. It is square of rank $g$. Consequently
$$
           \ker W\ \subseteq\ \ker(\pi W)
                    =\{z:z_i=z_{i'}\text{ on each true pair }i,i'\}.
                                                               \tag{2}
$$

Partition the sites by equality of their evaluations on $\ker W$.
The receiver can do this by transposing any kernel basis. Every
class is a union of pairs. Write its size as $2a_j$ and the number
of classes as $b$. Since the space of class constants has dimension
$b$, (2) gives
$$
         0\le d_T:=\sum_j(a_j-1)=g-b
                \le g-\dim\ker W=\operatorname{rank} W-g\le r_T.
                                                               \tag{3}
$$
In particular at most $2d_T$ pairs lie outside classes of size two.
This conclusion needs no extra assumption about triple repetitions
or integral rank. Direct pairing within classes gives an alternative
upper bound of
$$
                 \sum_j a_j\log a_j + O(N+L_0)                   \tag{4}
$$
on the log count for a prescribed upper bound on the sum. Indeed
$(2a-1)!!\le 2^a a!$ and the site bijections cost a bounded
amount per pair. All sums and products here are computed after
reading the first record, so one takes the worst completion count
over those records.

## Charging the large classes

Write $d=d_T$, $B=\max(1,\lceil\log(1+d)\rceil)$, and
$\theta=16/83$. Supply all pairs with $a_j\le B$ explicitly
within their classes. For these classes
$$
 a_j\log a_j\le \theta(a_j-1)\log(1+d)+O(a_j).
$$
For $a_j=1$ the left side is zero. Otherwise use
$a_j\le2(a_j-1)$ and $2\log B\le\theta\log(1+d)+O(1)$.
On the large classes there are
$$
                 t=\sum_{a_j>B}a_j
                   \le (1+1/B)\sum_{a_j>B}(a_j-1)
$$
pairs left.

On the $6t$ remaining slots the fixed links are known. From an
$s_0$ pair follow $s_2$, then alternate installed $s_3$ and $s_2$
until reaching an uninstalled slot. Both moves commute with $s_0$.
This just suppresses paths in a union of circuits and paths.
Discard closed circuits with no remaining slot. Restoring the
unknown crossings therefore gives the original return matrix
restricted to the $t$ rows, with possibly some zero columns
removed. It has rank $t$, and every row still has three original
occurrences. No row selection or rank claim on a Schur complement
is needed.

Use the [forward queue estimate](forward-queues-in-the-flag-mother.md#the-seed-allowance-with-long-witnesses)
on a nonsingular $t$-minor, retaining the original occurrences
in the [link decoder](linear-decoder-for-cubic-parity-pruning.md).
Here we use only the seed statement before any savings for short
returns. With its block length of order $\log(1+t)$ and a
sufficiently small constant it gives a log cost of at most
$\theta t\log(1+t)+O(t)$. For $t=0$ no step is needed. As
$t\le 2d$ and $\log(1+d)/B\le1$, this is at most
$$
          \theta\log(1+d)\sum_{a_j>B}(a_j-1)+O(g).
$$
Together with the small classes and (3) this proves (1).
All alignments at paired sites can be marked in bounded space
per site. The initial tree could depend on the action.

Thus a superexponential sequence must escape small excess rank
and also small class entropy after the bounded-period reduction.
Neither (3) nor normal generation alone establishes that some
tree has low cost for every passing action.

[Checks of edge names, evaluation classes and restricted return matrices](verify_folded_flag_returns.py)
