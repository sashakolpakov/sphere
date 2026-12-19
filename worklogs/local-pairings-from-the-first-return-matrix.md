# Reading local pairings from the first-return matrix

Use transitive coset actions of degree $12N$, free on the factors, in
$$
 \Gamma=A_4*_{C_3}S_3
 =\langle a,b,t\mid a^3=b^3=(ab)^2=t^2=(at)^2=1\rangle,
 \quad u=ab,\quad v=at,\quad p=b^{-1}t=uv .
$$
Suppose the first returns of $p$ span the binary abelianization
of the stabilizer. Products act rightmost first.

**Result.** With the ordered diagonal blocks of the
[small component argument](solving-small-active-components-in-the-flag-mother.md#mass-weighted-form-and-smaller-diagonal-blocks)
the number of conjugacy classes of subgroups is at most
$$
                  2^{O(N)}(k_*+|S|)!\prod_i d_i! .              \tag{1}
$$
Here $k_*$ counts supplied pairs beyond a spanning tree, $S$
is a set of additionally supplied classes, and $d_i$ are the
orders of the remaining square diagonal blocks. The constant
is absolute. Take the maximum of the product over the family
after minimizing it on each input. All choices, including the
minor and the blocks, may depend on the action.

There is also a recursive bound in (4) below. A bounded number
of bits per name lets the decoder discover components from the
numbered $b,t$ action and the values of $u$ already installed.

## The triangular data

Use the [two-slot closure and classes](incidence-rank-after-flag-disagreements.md).
A raw label is a pair of $p$-cycles exchanged by $u$, with
$upu=p^{-1}$. Each row is an $S_3$ orbit. Choose one of its
two $a$-cycles, read as $b^{-1},u,b^{-1},u,b^{-1},u$.
The raw labels of the three $u$ steps are the slots of the row.
A single value of $u$ specifies the pairing and offset on the
whole raw label.

Start with a connected spanning set $I_*$ in the graph $P$ on
$\langle b,t\rangle$ orbits, with $k_*=\beta(I_*)$. Close to
$I$ by supplying the third slot in a row with two known slots.
A row with one supplied slot gives an edge between its other
two labels in $L$. The components of $L$ are the classes of
unsupplied labels. A row with no supplied slot is active. Count
its slots modulo two on the classes. The resulting active matrix
has full column rank by the [cut kernel](disagreement-cycles-of-extensions-in-the-flag-mother.md#two-incidence-graphs),
since $I$ connects $P$.

Supply one representative raw pairing for each class in $S$.
Choose a square nonsingular minor on all remaining classes.
Group its rows and columns into ordered square blocks, subject
to the following condition. Every actual slot of a chosen row
uses a class in $S$, in its own block or in an earlier block.
This includes occurrences that cancel in parity. Such blocks
always exist, for example one block, or the strongly connected
components of the dependency graph of a nonzero determinant term.
Every diagonal block is invertible.

For each remaining class include also the binary rows of a
spanning tree on its raw labels in $L$. Assign them to its block.
The chosen active rows and these binary rows in each block are
called its rows. A block with $d$ classes and $s$ raw labels
has $s$ rows, of which $s-d$ are binary. In its rows call a
$u$ step local if its raw label belongs to this block. All other
$u$ steps are external. On the $s$ local labels the binary
matrix of the $s$ rows is invertible. Indeed the tree rows force
a kernel vector to be constant on each class and the active rows
then give the invertible diagonal block. Thus **after erasing
any set of classes the remaining local columns are still
independent**, retaining all the rows.

## A graph that can be read before the pairing

For all included rows mark the three directed $b^{-1}$ arrows
of the chosen walk. These arrows are distinct. Their sources are
the three positions of the chosen $a$-cycle, and distinct rows
use disjoint positions. Give each arrow two separate ends, a
tail and a head. Even at the same name keep the head of one
arrow separate from the tail of another. Mark each end as local
or external according to its adjacent $u$ step. Mark also which
arrows came from the binary tree rows. These are bitmaps on the
known names, with no row or block indices.

Keep the marked arrows as undirected edges with their end types.
For each $p$-cycle join **all local ends on it** to a single
vertex for that cycle. For an external head at $x$ join it to
the external tail at $u(x)$ as soon as this value is known.
The inverse rule also works from the tail. The joins are unique
because $b$ is a permutation. The graph has no other incidences.
An external end waiting for its join leaves its component open.

Temporarily suppose all required external values for a block
are available. The same graph construction applies if some of
its classes have been supplied and erased. Turn their local ends
into external ends and join them using their now known $u$.
Form the ordinary graph $G$ on the remaining classes, joining
distinct classes occurring in the same chosen active row of
this block. Erasing classes takes the induced subgraph.

**Component lemma.** The graph of marked arrows belonging to
the block, ignoring components without local ends, has exactly
the components of $G$. In particular both $p$-cycles of each
remaining raw label occur and lie in one component. This is
true after every erasure.

To prove it, assign the components of the marked graph arbitrary
binary colours. For each remaining raw label take the sum of
the colours at its two $p$-cycle vertices. Both vertices occur
since its column is nonzero, and each local step uses one end
on each cycle. Around any included row these sums add to zero.
Indeed the arrows and the external joins preserve colour, and
the local steps account for the entire change around a closed
walk. Column independence forces every such sum to be zero for
every colouring. Thus the two vertices are in the same component.

It follows that a whole row stays in one component even before
the local steps are known. The binary tree rows keep each
remaining class together. Every adjacency of $G$ therefore lies
in one component. Conversely an arrow and an external join stay
in their own row, and a cycle vertex joins rows only at a shared
local label. This proves exactness.

In the global graph, local ends on any one $p$-cycle belong
to just one block. External joins stay in their rows even if
the corresponding label was owned by another block. Thus no
graph edge joins blocks. A closed component cannot acquire
additional edges when an open end elsewhere is resolved. It is
already a full component as in the lemma. Erasing classes
replaces the stars of a label by individual head-to-tail
joins. Those stars were in the same component. Consequently
closed components can only split or disappear during erasure.

## Recovering the classes

Mark the two $p$-cycles of one representative raw label per
unsupplied class. On each of these cycles also mark a single
name so that the two marked names are $u$-mates. These choices
are bitmaps. Once two cycles are paired no further offset is
needed.

The [spanning tree record](disagreement-cycles-of-extensions-in-the-flag-mother.md#counting)
gives the numbered $b,t$ action and the tree pairings. Give the
$k_*+|S|$ extra initial raw pairings by the same cycle marks and
a matching. Scan all starts of the six-step identity with one
$u$ step omitted, starting immediately after the omission.
Whenever all other steps are known the missing step is forced.
Propagate each new value along both $p$-cycles. This recovers
$I$ and the supplied classes. Extra true values obtained in
these scans are harmless. Keep the bitmap of local ends fixed
until explicitly erasing their class.

Choose the first closed component with local ends in a fixed
order on the named ports. If unfinished classes exist, such a
component exists. The earliest unfinished block in the encoder's
order has all its external values installed. Also any earlier
erasure inside a block joins all the resulting external ends.
The component lemma shows that the representative marks in the
chosen component are exactly $2r$ cycles for $r$ entire classes.
Give their matching, using at most
$$
                  (2r-1)!!\le 2^r r!                            \tag{2}
$$
choices. A specified representative recovers its whole class by
the two-slot scans. To identify exactly the local ends to erase,
start at the two representative cycles and use only the marked
binary rows. After bypassing the one external step of a binary
row, two directed paths run between the local steps. From a
known local head and its paired tail, follow the incoming path
backwards and the outgoing path forwards. They end at the
next paired tail and head. This follows the tree of that class
and cannot leave it. Keep the original binary marks during this
propagation. Erase the whole class, install the joins, and
continue. Components with no local ends require no data.

For (1) use (2) on the entire chosen component at once. Send
each matching as an ordinal using a fixed number of bits given
$r$. Each component belongs to one block, so the product of
its factorials in a block of order $d_i$ is at most $d_i!$.
The number of roundings is linear. This proves (1), without
sending an ordering of the components, the row list, or the
minor. One can further split (2) by cycle length or by the
cyclic local head and tail masks, since $u$ reverses the cycle
and exchanges the two kinds of local ends.

## Recursive deletion inside a block

In each initial component of $G$ choose any nonempty set of
classes to erase. Recurse on the components left after their
removal. In a node of size $r$ erasing $z$ classes, specify
$z$, the $2z$ selected cycles among the $2r$ marked cycles,
and their matching. The choice count after giving $z$ is
$$
          \binom{2r}{2z}(2z-1)!!\le (2r)^{2z}.                  \tag{3}
$$
One can give $z$ in unary. Process available closed components
in any deterministic order. Use the component lemma after
each erasure. The number of possibilities for the entire
action is now bounded by
$$
        2^{O(N+L_0)}(k_*+|S|)!,\qquad
        L_0=\sum_{\rm nodes}z\log_2(2r),                         \tag{4}
$$
using a uniform upper bound on $L_0$. Available components in other
blocks may be interleaved with these deletions at no cost.

In particular, suppose $k_*+|S|=O(N/\log(2+N))$ and these
class graphs have separators of size $O(r^\alpha)$ leaving
components of size at most $\eta r$, for fixed $\alpha<1$ and
$\eta<1$, recursively down to bounded size. Then the count is
exponential. Charge each node equally to its $r$ members.
The sizes on any one branch decrease geometrically, so
$\sum r^{\alpha-1}\log(2r)$ over that branch is bounded.
This hypothesis concerns only actual occurrences in a selected
minor after the binary trees are grouped. A separator in the
whole Schreier graph is unnecessary.

## A bound directly in the packet counts

Use the incidence forest choice of $S$ and the component blocks
of the [small component argument](solving-small-active-components-in-the-flag-mother.md).
For $a_C$ missed $A_4$ packets in a component $C$ of $Q_0$,
the number $d_C$ of assigned classes is at most $a_C+1$.
In particular
$$
  \log \#\{[H]\}\ \le\
    O\left(N+k_*\log(2+N)+
                 \sum_C a_C \log(1+a_C)\right) .                 \tag{5}
$$
Here the quantity on the right is bounded uniformly over
the inputs after making the choices on each one.
Indeed $|S|\le\beta(J)\le k_*$, and $(a_C+1)!$ has logarithm
at most $2a_C\log(1+a_C)$, including $a_C=0$.

For example, take a spanning tree and let $A_{\ge t}$ count
missed packets in components with at least $t$ missed packets.
If $A_{\ge 2^j}\le B N/(1+j)^{1+\epsilon}$ for all integers
$j\ge0$ with fixed $B,\epsilon>0$, the sum in (5) is $O(N)$
by adding these tail bounds. This permits arbitrarily large
components with no dependence on the number of degree-two
packets between misses. For one $\langle b,t\rangle$ orbit
and an empty tree, $Q_0$ can consist of all $N$ missed packets
in a single component. The binary rank test alone has not
given the needed tail or recursive separators in general.

[Checks on marked arrows, component recovery and nested erasures](verify_flag_block_record.py)
