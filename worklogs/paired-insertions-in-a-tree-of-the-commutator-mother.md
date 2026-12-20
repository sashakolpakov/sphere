# Pairing insertions in a tree of the commutator mother

Here the permutation to count runs over **all** bijections between
two fixed lists of $r$ positions. There are two tests, a cycle
count on $4r$ marks and a group with one tree path per generator.
The path endpoints take linear space in the construction even
when the sum of the path lengths is quadratic.

## The data

Take permutations $s,v$ on $d=2g-1$ sites with $g$ cycles each.
Require their cycle incidence graph to be a tree admitting a
perfect matching. Give the tree the cyclic orders specified by
$s,v$ and fix one root site. Then
$$
                          f=s v s^{-1}v^{-1}
$$
is full. Indeed the perfect matching in a tree is unique, so
the cycle intersection matrix has determinant $\pm1$. The
[commutator rank inequality](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md)
gives $|f|\ge 2g-2=d-1$ in transposition length.

Just before each old site $a$ in $s$ insert a list $R_a$ of red
positions. Just before each old site $b$ in $v$ insert a list
$B_b$ of blue positions. Either list can be empty. Use $r$
positions in total of each colour. Match red positions to blue by
an arbitrary bijection, using a single new site $i$ at the two
matched positions. Call the enlarged permutations $S,V$. Their
cycle counts are still $g$ and their incidence graph contains
the original tree.

## A single cyclic order before pairing

Each red position contributes two marks $p,u$ and each blue
position two marks $q,w$. On the old cycle $f$ from the root,
at the step from $j$ to $f j$ write the following four lists in
the displayed order, decorating each entry by the indicated mark.
$$
\begin{array}{c|c|c}
 \text{mark}&\text{list}&\text{order}\\\hline
 w&B_j&\text{reverse}\\
 u&R_{v^{-1}j}&\text{reverse}\\
 q&B_{s^{-1} f j}&\text{forward}\\
 p&R_{f j}&\text{forward}
\end{array}
$$
Write $H$ for the resulting cyclic successor, with $r>0$.

The red pairs $(p,u)$ are noncrossing. Before expanding lists,
the two marks at the slot for $a$ occur at $a$ and $f v a$,
indexing steps by their destinations. Since $f=(f v)v^{-1}$
and $f v=s v s^{-1}$, both factors have length $g-1$. Thus
$f v$ is noncrossing in $f$. Its arrows bound cycles in forward
order. At a common site the incoming $u$ precedes the outgoing
$p$, so separating them introduces no crossing. Expanding each
arrow into a bundle in opposite orders preserves this property.
For blue the two sites are $s b,f b$. The same proof uses
$f=(f s^{-1})s$ with the incoming $w$ before the outgoing $q$.

After pairing, name the four marks $p_i,q_i,u_i,w_i$ of a
new site. Put
$$
                         P=\prod_i(p_i\ w_i\ u_i\ q_i).
$$
The first test is
$$
                             c(H P)=r+1.                       \tag{1}
$$

On free symbols $z_i$ indexed by the red positions, walk along
$H$ starting with the empty product at the root cut. Multiply
on the right by $z_i$ at $p_i$ and $z_i^{-1}$ at $u_i$. Do
nothing at blue marks. Denote the value before a mark $t$ by
$L_t$. The product closes freely by noncrossing. These values
are vertices of a rooted tree with $r$ edges. The first endpoint
of a red pair pushes a distinct signed letter onto a stack and
the other endpoint pops it. For each blue position the two
vertices $L_w,L_q$ are known before pairing. The second test is
$$
                    \langle z_i\mid z_i=L_{w_i}^{-1}L_{q_i}
                           \quad(1\le i\le r)\rangle=1.         \tag{2}
$$
Each right side is the signed path between two vertices of the tree.

## Proof of the first test

Read $V^{-1},S^{-1},V,S$ in that order. If each step skips all
new sites along its own permutation the walk on the old sites
is $f$ and the skipped sites, with their directions, are exactly
the four lists defining $H$. In the actual walk, reaching a new
site ends the step there. The next direction starts at the same
site, continuing just after its mark for that direction. Thus
after reaching a mark we move to its successor by $P$ and follow
$H$ to the next hit.

Formally, take the permutation on sites with a four-valued
direction recording which step just ended. Its cycles correspond
one-to-one to cycles of $S V S^{-1}V^{-1}$ by taking the first
return after every four steps. Each cycle hits a new site, since
a cycle avoiding them would traverse the single old circuit
without encountering any of its $4r$ marks. The first return
to marks gives $H P$. Thus (1) is precisely the commutator
cycle count $d+r+2-2g$.

## Proof of the second test

Use the positive products on $S$-cycles with a letter per
$V$-cycle. First write $z_i$ at every new site in place of
its letter. The remaining occurrences are the old sites and
form the original tree. For **any** choice of the $z_i$, the
products determine all old letters uniquely over every group.
Contract each matched row-column edge of the perfect matching.
The other edges form a tree. Direct each from its row to its
column. At a sink row solve for the unique occurrence of its
matched letter and continue in reverse dependency order.

Write $Y_a$ for the resulting old letter at site $a$, so
$Y_{va}=Y_a$. Put $Z_a$ equal to the ordered product on $R_a$.
Let $c=v s v^{-1}$. The products around $s$ have steps
$Y_j Z_{s j}$, and the products around $c$ have steps
$Y_j Z_{v^{-1} c j}$, by applying $v$ to the former cycles.
Both systems have product one.

There are values $h_j$ with $h_{s j}=h_j Y_j Z_{s j}$ and
$h_{c j}=h_j Y_j Z_{v^{-1}c j}$. Indeed the $s,c$ incidence
graph is a tree since $s c^{-1}=f$ is full and the cycle
counts sum to $d+1$. Start with $h=1$ at the root and extend
around each new star from its single point of attachment.
Traversing first $c^{-1}$ then $s$ cancels the old letters,
giving
$$
                     h_{f j}=h_j Z_{v^{-1}j}^{-1}Z_{f j}.
$$
These are exactly the right multiplications in the red walk.
At the $w$ marks of $B_b$ its value is $h_b$. At the $q$ marks
of the same list it is $h_{s b} Z_{s b}^{-1}$, since the
forward red list still follows. Thus the old letter at $b$
is $L_w^{-1}L_q$. Each new site must equal this letter in its
blue list. Restoring these equations gives exactly (2).
All these substitutions used ordered products.

## Counting

Let $M_n$ be the maximum number of passing bijections over fixed
data with $n=d+r$. Count the empty bijection as one for $r=0$.
Then
$$
                        M_n\le 48 n\,2^n S_{30n}.               \tag{3}
$$
Indeed (1) and (2) apply the
[positive Nielsen criterion](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md)
to the transitive pair $S,V$. For recovery mark the old sites by
a bitmap and the root by one index. Restricting by first return
to the marked sites recovers $s,v$. The rooted pair is rigid by
transitivity. The ordered gaps in the two permutations now
identify the matching of all positions.

Conversely take any passing connected balanced positive system.
Its incidence matrix is invertible by abelianization. A nonzero
term of its determinant gives a perfect matching. Extend those
edges to a spanning tree in its incidence graph. Restrict both
permutations to the tree sites by first return. Every cycle is
represented and the remaining sites are exactly the two ordered
lists of insertions with their matching. This covers all cases,
including repeated insertions in the same gap. The rooted trees
with their rotations and bipartite colours have an exponential
code. Both lists of gap sizes cost at most $2^{2n}$ choices by
weak compositions. The
[positive word reduction](positive-presentations-and-binary-planar-rotations.md)
therefore makes unbounded $\log M_n/n$ equivalent to unbounded
logarithmic rate for spheres.

[Checks of actual hits, both orders, integral invariants and noncommuting labels](verify_commutator_tree_insertions.py)
