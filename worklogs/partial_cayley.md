# One gradient comparison per site in the free mother

Use the fully connected plane case in
[the three disjoint forests](three-disjoint-forests-and-an-orthogonal-determinant-in-the-free-mother.md#the-fixed-orthogonal-matrix).
Take the matchings from positive names to negative names to be
$L_1=I,L_2=A,L_3=B$ and $C$ on $n$ names. Products act rightmost
first. The incidence chart of every three matchings is connected
and plane. Put
$$
             P_d=L_d^{-1}C,\qquad d=1,2,3 .
$$
These are the three positive word systems $C,X,Y$ of that note.
Assume their cycle indicators have full column rank over a field.
The binary field suffices for the sphere test. Below, all addresses
are vectors over the same field.

## Three maps

For $d$ take the two other indices $j,k$ in increasing order. On
the signed names $+i,-i$ fix the rotation
$$
           R_d(+i)=-L_j i,\qquad R_d(-i)=+L_k^{-1}i .
$$
Join $+i$ to $-Ci$ by an edge $i$, writing $m$ for the matching.
The resulting rotation map $M_d=(R_d,m)$ is connected and plane.
Indeed contracting the $L_j,L_k$ circuits gives this rotation up to
reversal. Directly $R_d^{-1}m$ has the $P_j$ cycles on the positive
names and conjugates of the $P_k^{-1}$ cycles on the negatives.
We have
$$
      c(R_d)+c(P_j)+c(P_k)=n+2,\qquad
      c(R_d)=c(P_d),\qquad\sum_d c(P_d)=n+2
$$
by the four plane equalities.

Write $U_d$ for the subspace of functions on the names of the form
$$
           i\longmapsto x(+i)-x(-Ci),\qquad x\text{ constant on }R_d.
$$
It equals the space $K_{P_d}$ from the three-forest argument.
Indeed such differences have zero sums on every $P_j$ and $P_k$
cycle since $-Ci$ shares an $R_d$ vertex with $+P_j i$ and $+P_k i$.
Their dimension is $c(R_d)-1$ by connectedness, which is the dimension
of this common kernel by connectedness of the $P_j,P_k$ graph.
In particular
$$
      U_1\oplus U_2\oplus U_3=\{u:\textstyle\sum_i u_i=0\}.      \tag{1}
$$
For directness apply any one bank of cycle sums to a vanishing sum
of the three terms. Only its own term can contribute, and full column
rank kills it. The dimensions sum to $n-1$.

## A transversal of comparisons

Pin any name $o$. For every $i\ne o$ choose one unordered pair
$D_i=\{d,e\}\subset\{1,2,3\}$ so that on $u_d\in U_d$ the
$n-1$ comparisons
$$
                           u_d(i)=u_e(i)                         \tag{2}
$$
force $u_1=u_2=u_3=0$.

To prove existence, take any subset $S$ of the unpinned names and
put $W_d=U_d|_S$. By (1) the sum of the $W_d$ is the full space on
$S$. The rank of **all** comparisons on $S$ is
$$
     \sum_d\dim W_d-\dim(W_1\cap W_2\cap W_3)\ \ge\
     \dim(W_1+W_2+W_3)=|S|.
$$
The kernel on the three projected spaces consists of three copies
of the same vector. This proves the rank inequality required for
an independent transversal. For completeness, for finite lists of
vectors with this subset inequality one can induct on the number of
lists. A nonempty proper tight subset is solved first and its span
is then factored out. The remaining lists satisfy the inequality by
applying it to their union with the tight subset. Otherwise take one
nonzero vector in the first list and factor it out, using strictness
for the remaining subsets. The one-list case is immediate. This gives
the required comparisons, since the original domain has dimension
$n-1$.


## Partial identification of three sets of addresses

Give the edges of $M_d$ addresses $z_d(i)$ in a common vector space,
requiring only
$$
                      z_d(i)=z_e(i)\quad\text{for }D_i=\{d,e\}.  \tag{3}
$$
There is no requirement at $o$. Write $Z_d$ for the function on
darts taking value $z_d(i)$ at both ends $+i,-Ci$.

At fixed $A,B$ record the pin and the pair tags at both ends of
every edge in the named table, with a special tag at the pin.
Record also the three anonymous connected plane maps $M_d$ with
the signs of their darts. For each $d$ record the symbols of the
increments
$$
                         Z_d(R_d a)-Z_d(a)                       \tag{4}
$$
on both the named table and the anonymous $M_d$. As in
[the flag increment argument](cayley_rows.md), the same symbol
must give the same value for a fixed input and $d$. No dictionary
of these values is needed. Besides the symbols this costs $O(n)$
bits. Recovering the names of an anonymous connected plane graph
is not required. It is enough to encode a rooted plane spanning tree
and noncrossing complementary edges along its contour.

Compare two marked inputs $C,C'$ with the same record, each using
a transversal satisfying (2) for its own three maps. Identify each
anonymous graph by the alignment of the first input. The second
alignment $h_d$ then commutes with $R_d$, respects signs and matches
the edge $+i,-C'i$ to an edge of $M_d$. In the values of the first
input put
$$
                         x_d(a)=Z_d(h_da)-Z_d(a).
$$
Then $x_d$ is constant on $R_d$ by (4). For $\tau=C^{-1}C'$, we
have
$$
 u_d(i)=x_d(+i)-x_d(-C'i)= z_d(\tau i)-z_d(i).
$$
These are gradients of the **second** input, coordinate by coordinate.
The two named tables have the same tags at all negative as well
as positive names, so $\tau$ preserves the tags of the first input.
By (3) we have $u_d(i)=u_e(i)$ at each selected comparison. By (2)
all three gradients vanish. Thus $\tau$ preserves the full triple
of addresses at every name, and each $x_d$ is constant on its
connected map. One may also pin the image of one dart on each map
to ensure that all three constants vanish.

If $r_z$ counts names with triple $z$, at a fixed record there
are therefore at most
$$
                                \prod_z r_z!
$$
choices of $C$. This includes arbitrary changes of the address
spaces between inputs. In particular a uniform linear bound for
the cost of (4) plus $\sum_z r_z\log(1+r_z)$ proves an exponential
bound here.

The direct graph for an address construction has three copies of
the $n$ names. In copy $d$ put edges between the labels of each
two consecutive darts at an $R_d$ vertex. These are precisely the
arcs of $P_j,P_k$ ignoring orientation. Identify just the two copies
indicated in (3) at each unpinned name. A binary address on this
graph prices (4) by its XOR costs. The graph before identification
is a disjoint union of three plane maps of maximum degree four.
After identification its degree is at most eight. No planar bound
after identification is claimed.

[Tests of the transversal and the comparison equations](verify_partial_cayley.py).
A [two-map version](two-maps-and-one-site-per-cycle.md) needs to distinguish
only the sites selected by a simultaneous forest.
