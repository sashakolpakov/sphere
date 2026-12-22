# An order-four coefficient on the full clock of the cubic mother

Use rightmost-first products. In the six-block action of $\Lambda=S_3*_{C_2}S_3$ the
coefficient action can always be taken to factor through $C_2*C_4$.
On $n$ named sites let $X$ be
an involution and put $Q=XZ$, $Y=QXQ^{-1}$, $F=YZ^{-1}$. Require
$$
 o(Y,Z)=1,\qquad cY+cZ+cF=n+2 .
$$
Here $o$ counts joint orbits and $c$ counts cycles. The value
$a_i$ at each site is the inverse of $a_{Xi}$ for a pair and one
for a singleton. The group in the
[matching theorem](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
has the equivalent pair rows
$$
                 a_i a_{ZXi}=a_{Zi}
      \quad\Longleftrightarrow\quad
                 a_{QXi}=a_{Qi}a_i,                            \tag{1}
$$
since $a_{Zi}=a_{Qi}^{-1}$. In particular inverting each assigned
generator gives the order of multiplication in
[the perfect full cubic clock](one-perfect-matching-on-the-full-cubic-clock.md).
Also $c(YZ^{-1})=c(YZ)$ by inversion and cyclic permutation.
Thus these tests are exactly the previous ones.

**Strengthening.** On a prescribed numerical full cycle $Q$ count
perfect matchings $X$ meeting the cycle test with trivial group.
Write $G_n$ when requiring maximum $Z$-cycle length four and
$D_n$ when requiring $Z^4=1$. Use zero counts in odd degrees.
Then for an absolute $C$,
$$
\begin{aligned}
 D_n\le G_n &\le 48n S_{6n} \qquad (n\ge2),\\
 S_N &\le C^N\max_{2\le n\le560N+14}G_n,\\
 S_N &\le C^N\max_{2\le n\le1082N+38}D_n.
\end{aligned}
$$
For $D_n$ one can also take the maximum over **fixed**
coefficients $Y,Z$ with $Y$ perfect, $Z^4=1$ and the coefficient
tests above, counting perfect $X$ with $Q=XZ$ full. The same
claim applies to $G_n$ with the corresponding cycle restriction.
There is no requirement that the generated coefficient group
itself be a 2-group.

The previous theorem gave maximum length twelve, with the upper
comparison using $820N$ names. We use the same removal of fixed
points and the shorter
[three-site pair insertion](long-coprime-changes-in-one-action-of-the-cubic-mother.md#forcing-the-full-symmetric-coefficient-action),
choosing its support along the middle steps of the long paths.
The new order reduction uses a separate three-site insertion.

## Disjoint positions on the initial $Z$ cycles

Start with the 30-role construction of the matching theorem.
On $m=12N$ indices per shore use its rank order $(3,0,2,1)$.
Before insertion I the two directions of a step are paired by
$X$, and $Q=CX$, $Z=XCX$, with $C$ rotating the outgoing
darts at each node. Thus the $Z$ cycle of a dart is the list
of incoming darts at its terminal node. In each of the four
colour paths of length three the forward middle dart has
terminal node two, and the backward one has terminal node one,
numbering from zero. Denote these darts by $i,j$, respectively.
They have private two-site $Z$ cycles before insertion I.
The role pairs are $(2,3),(8,9),(14,15),(20,21)$ in order.

The matching theorem inserts fixed points of $X$ in $Z$
immediately after old roles $23,11,5,8,26$ with at most one
insertion at any node. For the middle pairs only the second
internal node can receive a new site, never the first. Indeed
the possible roles on these paths are a last backward dart
or the forward middle dart, both terminating at node two.
Consequently $i$ lies in a $Z$ cycle of length two or three,
$j$ in one of length two, and all these cycles are still
disjoint. The other $Z$ cycles also have length two or three.

Use the graph with vertices the $Q$ cycles and edges just the
middle pairs. It is connected. Insertion I only subdivides $Q$
arrows, so check this before insertion. Each oriented path is
consecutive along $Q$ through the two bivalent nodes. Thus
identifying the sites of $Q$ cycles and the opposite middle
darts identifies **all six darts** of each such path. At
each end node of a long path, changing from one outgoing dart
to the next by $C$ is now allowed from either outgoing long
path dart, by first crossing its pair and then using $Q$.
The node has three outgoing darts, two long and one connector,
so all three are identified. The short connectors between
nodes transport these identifications by $Q$, bypassing any
internal bivalent node. This connects the two nodes of each
chamber and all neighbouring chambers by the original connected
four-colour action.

Take a spanning tree on these middle pairs. It has $s=22N-1$
edges by the original cycle lengths of the four role circuits,
unchanged by insertion I. The initial number $f$ of $X$ fixed
points after insertion I is at most $25N-1$. In the insertion
table one uses one site per $\mathsf{AB}$ and $\mathsf{CD}$ label
($4N$ and $6N$ by their lengths three and two on a shore),
one per $\mathsf{BD}$ label (either role 5 or 26, together at
most $12N$), and one per tree edge of $\mathsf{AC}$. This last
count is at most $3N-1$, because $\mathsf A$ omits rank three
and $\mathsf C$ rank two, with $N$ and $2N$ labels respectively.
In fact, let $v$ be the number of rank-zero residues. There are
$N+v$ rank-one residues by the original flag counts. On each,
the two choices of endpoint are distinct flags even for a loop,
so there are exactly $2(N+v)$ labels of type $\mathsf{BD}$.
Equivalently one holds ranks zero and one fixed and acts by
the other two generators. Each rank-one residue has two such
orbits since the endpoint swap commutes with those generators
and there are no reversed edges. Thus
$f=15N+2v-1$. Also $v\le N+3$ by taking a tree on the $N$
packets. There are four rank-zero choices on the first packet
and a tree step identifies three on each subsequent packet.
The initial size is $360N+f$.

## Joining and padding

For each oriented middle pair $i,j$ in the tree add three sites
$x,v,h$, pair $x,v$ in $X$ and fix $h$. In $Z$ insert $x$ after
$i$ and $h,v$ in that order after $j$. The new $Y$ retains all
old pairs, pairs $v,h$, and fixes $x$. Indeed the new $Q$ arrows
replace the old ones by
$$
            i\to v\to Qj,\qquad j\to h\to x\to Qi .
$$
The first return transposes the successors. These joins therefore
give a single cycle, since the selected edges are a tree. The
two rows at $i,x$ in the first form of (1) now give $a_i=a_x$
and $a_x a_{Zj}=a_{Zi}$ with old $Z$ subscripts. The presentation
is unchanged. The product $F$ subdivides $Zi\to Yi$ by $x$
and $Zj\to Yj$ by $h$, and gains $v$ as a singleton. Thus
$cY,cZ,cF$ change by $2,0,1$, and the new coefficients remain
connected. Every pair uses separate $Z$ cycles with the lengths
just proved. The cycle through $i$ gains one site and the one
through $j$ two sites. This proves the length bound four.

If requiring $Z^4=1$, choose one site $l$ in every remaining
three-cycle of $Z$. Insert $r,s_0,t$ in that order immediately
after $l$ in $Q$. In $X$ add $(r,t)$ and fix $s_0$. This
operation works for an arbitrary $l$, even an $X$ singleton.
Write $A=Ql$ before the change. In $Z$ one inserts $t$ after
$l$ and adds $(r,s_0)$. In $Y$ one replaces the endpoint
$A$ by $r$, adds the pair $(s_0,A)$ and fixes $t$,
where replacing a singleton makes $r$ a singleton. These
identities follow by multiplying $XQ$ and $QXQ^{-1}$ with
the new permutations. The new row at $r$ in the second form
of (1) is $a_A=a_r$. In every old row, any former appearance
as the target $Ql$ now uses $a_r$, so elimination is exact.

The $Y$ edge at $A$ is extended through the new two-site
$Z$ cycle. For a direct cycle check first replace its endpoint,
adding $(r,s_0)$ and the pair $(s_0,A)$ as just stated, before
inserting $t$. In $F$ insert $s_0$ immediately after $ZA$
and $r$ immediately before $A$ in this order, all subscripts
old. Indeed $ZA$ now goes to $s_0$, then to $YA$ if $YA\ne A$
and otherwise to $r$, and $r$ goes to $A$. Next add the
$Y$ singleton $t$ after $l$ under $Z$, which simply subdivides
the current $F$ arrow from $Zl$ by $t$. Thus $cF$ is unchanged,
$cY$ increases by two and $cZ$ by one. Connectivity persists
by the path through the added $Z$ pair. This operation preserves
a full $Q$ and removes each three-cycle without creating any.

## Final matching and cost

At each current $X$ fixed point $h$ replace the single $Q$
position by four consecutive positions paired outer and inner,
using the perfect full clock proof. Explicitly retain $h$ as
the first position and insert $u,v,w$ immediately after it under
$Q$, paired $(h,w),(u,v)$. In $Z$ replace $h$ by $w$ in its old
cycle and add $(h,v)$ and the singleton $u$. In $Y$ add
$(u,Qh),(v,w)$ retaining all old pairs. In (1) the row at $u$
gives $a_w=1$, and the row at $h$ determines $a_u=a_{Qh}$.
The original group survives. The three changes in cycle counts
are $2,1,0$, with connectivity unchanged, as in the earlier
proof. Thus the restrictions on $Z$ persist.

If $d$ padding operations are performed, the final size is
$$
                n=360N+4f+6(s+d).
$$
Indeed each join or padding costs three sites plus the subsequent
three sites to remove its new singleton. For $G_n$ put $d=0$,
giving $n=552N+8v-10\le560N+14$. For $D_n$, initially there were $48N$
trivalent $Z$ cycles, one at each original trivalent node,
and $f$ more after insertion I. Each tree join creates at most
one more three-cycle, so $d\le48N+f+s$. Thus $n\le1062N+20v-22\le1082N+38$.

Bounded type marks suffice to invert the constructions. Removing
the new names and taking first returns of $X,Q$ recovers the
former permutations for padding and perfectization, with
$Y,Z$ recomputed from $X,Q$. In a tree join take
first return for $Z$ and restrict $X,Y$ to old names. Thus the
classes of old systems are recovered at exponential cost without
naming any pair indices. The final full clock can be numbered
from any origin. The matching theorem and the earlier full-clock
comparison prove the two directions as stated. For a maximum at
fixed coefficients use that the connected plane coefficient pairs
have at most exponential inventory up to naming, and each has at
most $n$ automorphisms. Conversely a named full clock has only $n$
choices of its origin.

[Focused verifier](verify_dyadic_clock.py).
