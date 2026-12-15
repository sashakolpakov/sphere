# Two singleton banks on common polar edges

For each positive integer $n$ there is a triangulation of the 3-sphere
with $4n+5$ tetrahedra, two banks of $n$ virgin stations, and only one
true edge for each of the endpoint pairs
$K_1U,K_2U,K_1z,K_2z,Uz$. The stations can be addressed by the cyclic
order of pages in the initial sphere. Both $U$ and $z$ can be used as
the active pole in a [matching write](matching-writes-along-two-face-bridges.md).

Start with the boundary of a 4-simplex having vertex labels
$K_1,K_2,U,z,b$. On each of its faces $K_iUz$, insert a linear stack
of $n$ triangular pillows. One pillow consists of two tetrahedra with
the fourth vertex $W$, glued along their three facets containing $W$.
The two remaining facets replace the two banks of a cut along one
triangle. This adds a ball between the cut faces, preserves sphere
topology, and retains all three true edges of the triangle. Each pillow
has its own material centre $W$. Take the tetrahedron on its near side
as the station's private $K_iUzW$ cell. The $n$ direct faces selected
in one bank are distinct pages, even though they share all three true
edges. An oriented initial facet flag fixes the page orders; equivalently
one may root a tetrahedron of the original 4-simplex with its corner
order.

### Recovering the initial ranks

Use the standard relative caps and two direct switches. The write order
can be arbitrary. Mark the original stock cells, and distinguish the
receipt corner and active corner in every added cell. These are finite
local marks. An original stock face has no receipt corner. A later bridge
always uses an earlier receipt, so it can never cut a stock face.
A station arm has its own station vertex; the direct face is a distinct
private page. Thus no virgin source cuts a stock face a second time.

Inspect a stock facet in the completed sphere. If it meets another stock
facet, its original pairing is already present, including the old-old
pair left by a direct switch. Otherwise it meets a bank cell across the
facet opposite that cell's receipt corner. Cross that bank cell's facet
opposite the active corner to locate its twin, and cross the twin's facet
opposite the receipt corner to reach the other stock facet. The two bank
cells of an old stock triangle remain paired on their active-opposite
facets: those facets contain the new receipt and a station or bank pole
and cannot be a later bridge triangle. The direct switch changes only
the receipt-opposite pairings. Restore the old face map by identifying
its three distinct material corner names.

This reconstructs the whole original stock in one pass, without a time
label or a surviving station path. The rooted stock then names the station
tetrahedra. Each receipt still has exactly one material station neighbour
in each bank. These two neighbours determine its matched pair regardless
of when that write occurred. Erasing the finite marks entails a factor
at most exponential in the final volume.

The [Regina verifier](verify_common_axis_singleton_banks.py) shuffles both
the assigned permutation and its order of writing, chooses active poles
independently, and compares the recovered stock to its original face
table after every write, including the gluing permutations. It also checks
each then-existing unordered station pair. A run with width 8 and seed 23
uses 177 cells. This supplies a smaller, symmetric stock; the entropy per
tetrahedron still depends on the cost of reaching the chosen sites.

### Counting partial matchings in adaptive order

Let $M_{n,r}(q)$ be the number of different partial matchings of size
$r$ realized by some schedule on these two rooted banks in at most $q$
total hops. The [two-pole routing proof](routing-every-matching-through-the-two-pole-links.md)
uses only the private pocket triangles and the common initial edge. It
therefore applies to this stock as well. A successful schedule with hop
lengths $d_i$ has exactly $4n+5+12r+4\sum_i d_i$ tetrahedra.
The simultaneous stock reading above applies even if some sites in
either bank were never used. Writing $L=4n+5+12r+4q$ gives

$$
  \max_{N\le L}\log S_N \ \ge\
       \log M_{n,r}(q)-L\log C-\log(L+1)
$$

for an absolute $C$.

Start with one stock and keep a tree of possible endpoint choices for
$r$ writes. At each node keep just one actual route and choice of pole
for each different next pair. Suppose every node at depth $i<r$ has at
least $B_i$ such children, and all resulting paths cost at most $q$
hops. Then

$$
                    M_{n,r}(q) \ \ge\ \frac{\prod_{i<r}B_i}{r!}.
$$

Indeed a completed partial matching has only $r!$ possible orders on
its pairs. For one such order at most one path in the tree can realize it.
Different orders need not lead to isomorphic intermediate spheres.
If the rule fixes the next source from the current state before seeing
the next target, the divisor drops to one. Starting at the root, the
finished matching then specifies the unique partner of each prescribed
source and hence the next state.

In particular, take $r$ proportional to $n$ and $q=O(n)$.
A uniform lower bound $B_i\ge(r-i)f(n)$ with any $f(n)\to\infty$
would suffice even when the source varies among the children. For
example $f(n)=\log^* n$ gives $\log M_{n,r}(q)\ge r\log(\log^* n)$.
Only the product across depths enters the estimate. The common initial
edges give the required branching at depth zero. A lower estimate across
a linear number of writes would establish the superexponential bound.
