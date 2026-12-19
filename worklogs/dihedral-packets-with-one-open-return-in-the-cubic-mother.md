# Eight-site dihedral packets with one open return in the cubic mother

Use left function composition. In the pure square for the cubic mother
$\Lambda=S_3*_{C_2}S_3$, the coefficient permutations are $y,z$, the
unknown is $K$, and the group to kill is
$$
 K^2=yKz,\qquad
 G=\langle x_j\mid x_j x_{Kj}=x_{zj}\rangle.
$$
For a connected coefficient action the other test is
$c(y)+c(z)+c(y^{-1}z)=n+2$, where $n$ is the number of names.
See the [pure-square transfer](universality-of-the-pure-twisted-square-in-the-flag-mother.md).

We give a direct test in two permutation charts sharing a rotation $F$.
An input that passes the test yields a **connected passing square on
$3(m+1)$ names**, where $m$ is the degree of the charts. The eight-site
words below apply also without any triangular elimination hypothesis.
The [cycle presentation](the-cycle-presentation-and-gram-determinant-in-the-dihedral-action.md) eliminates all but one generator per nonroot cycle and gives the integral determinant for arbitrary packet and cycle counts.

## The two charts and the words to test

On $m$ names let $P,L$ be involutions. Suppose each alternating
$L,P$ circuit has eight sites, i.e. each component is the regular
dihedral action of order eight. Require that both pairs $(F,P)$ and
$(F,L)$ be transitive and plane. For an involution $J$, the precise
plane test used here is $c(F)+c(J)+c(FJ)=m+2$. Fix a site $h$ and call
its $F$-cycle the root.

Put $R=PLP$ and $\sigma=RFLR$. Then $R$ is an involution commuting
with $L$ since $(LP)^4=1$. Use letters $g_i$ to form the words
$$
 a_i=g_i g_{Li}^{-1},\qquad v_i=a_{Pi}g_{Ri},\qquad
 d_i=a_i a_{RPi}a_{Ri}^{-1}a_{Pi}^{-1}.
$$
The **normalized open presentation** has generators $g_i$, the
relations $v_{Fi}=d_i v_i$ at all $i\ne h$, and $v_h=1$.
If this presentation is trivial, the input gives a passing square.

To prove this, first act on three banks $U_i,V_i,W_i$ by the table below.
$$
\begin{array}{c|ccc}
 &U_i&V_i&W_i\\\hline
 K&V_i&W_{Ri}&U_{Li}\\
 z&W_{Pi}&V_{\sigma i}&U_i\\
 y&W_{Pi}&V_{Li}&U_{F^{-1}i}
\end{array}
$$
Multiplication gives $y=K^2 z^{-1}K^{-1}$. On $U$ the permutation
$w=y^{-1}z$ is the identity, and on $W$ it is $F$. On $U\cup W$ the
projections to the names generate $P,F$ and $zW_i=U_i$ identifies
the banks. The cycle counts of $y,z,w$ there are respectively
$c(PF),c(P),m+c(F)$. On $V$, conjugating the two coefficients by $R$
gives $L,FL$. The inverse product has $c(F)$ cycles. These are
therefore two connected plane components.

Denote native group letters by $u_i,b_i,a_i$ on $U,V,W$.
The native rows are precisely
$$
 a_i=u_i u_{Li}^{-1},\qquad u_i b_i=a_{Pi},
 \qquad b_{\sigma i}=b_i a_{Ri}.
$$
Eliminate the first two families and set $g_i=u_i$.
Substitute $b_i=g_i^{-1}a_{Pi}$ into the third row at $i=Rj$ to get
$v_{FLj}=a_j^{-1}v_j$. In addition,
$v_{Lj}=a_{RPj} a_{Rj}^{-1} a_{Pj}^{-1}v_j$ and $a_{Lj}=a_j^{-1}$.
So the original third row at $i=RLj$ becomes exactly
$v_{Fj}=d_j v_j$.

### Closing the three-bank square

Insert a fresh name $*$ immediately after $h$ in $F$, fixing it by
$P,L$. The enlarged base charts stay plane and connected because the
insertion leaves $c(F)$ unchanged, raises $c(P),c(L)$ by one, and
inserts $*$ in existing cycles of $FP,FL$. Construct the three banks
on these enlarged names. Interchange the $z$-successors of $U_*,W_*$
and keep $K$ fixed. Set $y'=K^2 (z')^{-1}K^{-1}$. This splits the old
$z$-transposition $(U_*\,W_*)$ into fixed points. The $y$ change
interchanges the two old images $K^2 U_*=W_*$ and $K^2 W_*=V_*$. This inserts $V_*$ between $U_*$ and $W_*$ in $y$, joining the banks.
In particular, the lost $z$-edge is replaced by the path
$U_*\to V_*\to W_*$ in $y'$, and all old coefficient components
stay internally connected. With $s=(U_*\,W_*)$ one has
$$
 (y')^{-1}z'=w\,(U_*\,V_{\sigma^{-1}*})\,s .
$$
Here $U_*,W_*,V_{\sigma^{-1}*}$ lie on three different $w$-cycles,
so the two transpositions merge two pairs of cycles. The changes
in $c(z),c(y),c(w)$ are $+1,-1,-2$. The new coefficients are connected
at equality on $3(m+1)$ names.

Let $i=RLh$ on the old names. The insertion alone split the equality
$b_{\sigma i}=b_i a_{Ri}$ through $b_*$, where $\sigma i$ denotes its
old target. After the swap the $U_*,W_*$ rows kill $b_*,u_*$,
respectively, and the $V_*$ row reads $a_*=b_{\sigma i}$.
Thus the seam **deletes** the old third row at $i$ and **adds**
$b_i a_{Ri}=1$. All new letters have been eliminated. In the resulting
open presentation we can isolate a free generator. Choosing $t=v_h$ and
writing $g_j=g'_j t$ gives $a_j=a'_j$, $v_j=v'_j t$ and $v'_h=1$.
The open relations use only the primed letters. This Tietze change is
invertible, with $g'_j=g_j v_h^{-1}$. The new pin $b_i a_{Ri}$ equals
$t^{-1}(g'_i)^{-1}a'_{Pi}a'_{Ri}$, so it eliminates that free generator
$t$. The full native group after the seam is exactly the normalized
open presentation.

Marking the three banks and the three new names in the output costs
$\exp(O(m))$ choices. Restore the old $z$-transposition, recompute $y$,
and identify $W$ with $U$ by $z$ and $U$ with $V$ by $K$.
Then $K|_W$ gives $L$, $z|_U$ gives $P$, and $w|_W$ gives $F$.
Delete $*$ and read its predecessor. Thus this transfers even a
superexponential inventory of *unmarked* input charts, should one be
found, at linear cost and exponential ambiguity.

## The packet calculation

In a regular packet start at $i$, step alternately by $L,P$ and list
the eight sites. Their indices in order are
$$
 i,Li,RPi,LRPi,LRi,Ri,LPi,Pi.
$$
Expanding $d_i$ gives the word on these eight $g$ letters with signs
$+,-,+,-,+,-,+,-$. In particular $d_{Pi}=d_i^{-1}$ literally, and the
eight $d$'s are cyclic conjugates of one word or its inverse.

In fact the missing transport at $h$ follows from the others under the
stated plane hypotheses. Regard $d_i,d_{Pi}$ as oppositely oriented
labels of the same edge. The $F$-cycle holonomy is the vertex word
in the reversed rotation $(F^{-1},P)$, which is also plane. All vertex
words except one normally imply the remaining one. To verify this, solve
successively for the edge labels of a spanning tree of the vertices
from its leaves toward the omitted vertex. Eliminating the dart shared
by two vertices splices their two cyclic words by substituting for that letter using the vertex word at the removed vertex.
The remaining vertex has a noncrossing matching of oppositely signed
darts since contracting the tree preserves planarity. Its word therefore
cancels freely. This remains valid when the edge labels are words in an
arbitrary group. All nonroot holonomies thus force the root holonomy.
Together with the transports on the open root path this restores the
omitted edge equation. In particular the seam kills precisely the common
free cyclic factor of the **closed** three-bank group, with no extra
condition about a deletable relator.

For the change to $v$, number the packet by $0,\ldots,7$ so $L$
pairs each even site with the next, and $P$ with the previous.
View $g_j$ as a label from vertex $j$ to $j+1$ for even $j$, and in the
reverse direction for odd $j$, with vertices modulo eight. The product
$v_j=g_{Pj}g_{LPj}^{-1}g_{Rj}$ reads three successive edges.
For even $j$ it goes from vertex $j$ to $j-3$. For odd $j$ it goes
from vertex $j+1$ to $j+4$. The eight resulting edges form one circuit
since $3$ is coprime to $8$. Following it in alternating order starting
at $i$ gives the word $d_i(g)^{-3}$, with all factors in their original
order. Once $d_i(g)=1$, vertex potentials based at one reference vertex
give arbitrary labels on the other seven vertices. Both the $g$-edges
and the $v$-edges are their differences. Hence the packet can then be
presented using the eight $v$'s with their one alternating circuit
relation. This argument works for noncommutative labels and identifies
the presented groups in both directions.

One can also retain the eighth variable before imposing $d_i=1$ by taking seven $v$-edges of a spanning tree and the once-around word
$d_i(g)$. These form a free basis. Indeed in the original eight-edge
graph choose the seven corresponding three-step paths from the base
vertex to every other vertex along the new tree. Each former edge is
the inverse of one chosen path, followed by a based loop and another
chosen path, as read in the free groupoid of the circuit. Each based
loop is a power of the once-around word. Conversely arbitrary labels
on the seven paths and the loop give a unique groupoid labelling.
The remaining $v$-edge is determined by the circuit word $d_i(g)^{-3}$.

## Sufficient simultaneous triangular elimination

Suppose there are $k$ packets and $k+1$ cycles of $F$. Delete the root
cycle's row from the incidence matrix counting **sites** in the
intersection of each $F$-cycle and each packet. Assume rows and columns
can be ordered so that the matrix is lower triangular and every diagonal
entry is exactly one as an integer. The normalized open presentation is
trivial.

For the first nonroot cycle, multiplying its transports $v_{Fi}=d_i v_i$
in path order shows its single remaining $d_i$ is trivial. All packet
words in that column consequently vanish. Induct in row order. All
nonroot cycles are closed, so the missing root edge does not enter.
Every $d$ is now trivial. On the root, deleting one outgoing edge of a
cycle still leaves a path through every site of that cycle. Thus $v$ is
constant on **every** cycle and takes value one on the root. Use the
packet presentation in $v$ just proved. In reverse column order each
packet has exactly one occurrence (with exponent $+1$ or $-1$) of the
current unknown cycle letter, and all other letters in that packet
already vanish. This kills every $v$. Recovering the $g$ via the packet
edge change proves the claim.

Both planarity hypotheses and a genuinely nondiagonal triangular matrix
are compatible in every size $k\ge2$. Number each packet $0,\dots,7$
as above, writing $j_t$ for position $j$ in packet $t$. Take a singleton
cycle $(0_1)$ and cycles $(1_{t-1}\,0_t)$ for $2\le t\le k$.
The root is all remaining positions, in increasing packet order and
decreasing numerical order within each packet. The two charts are
connected. For $L$ the nonroot cycles form a chain attached at the
remaining $1_k$. The other root sites are paired consecutively.
For $P$ the singleton attaches at $7_1$ and each two-site cycle
attaches at consecutive root sites $2_{t-1},7_t$. The remaining
root pairs are consecutive. Deleting these pendant edges, parallel
edges and adjacent loops reduces each rotation system to one root
vertex, proving the plane equalities. The nonroot incidence matrix
has ones on the diagonal and immediately below it.

There are only exponentially many triangular inputs up to simultaneous
renaming. Encode the two connected rooted plane charts separately
at exponential cost (they are rooted plane maps with at most $m$ darts).
Supply an identification of a root site in one chart with its counterpart
in the other and propagate around $F$. Whenever seven sites in a packet
are already identified, the eighth $x$ is forced. Start at its known
$P$-neighbour and go the other way around the packet for six steps through
known sites, alternating $L$ in the second chart and $P$ in the first.
The last $L$ edge in the second chart gives the counterpart of the
site reached by the first chart's $P$ edge at the starting site.
Implement this by trying every known start. Every such comparison is
valid on an eight-circuit. Extend each recovered correspondence around
its $F$-cycle. Reverse column order ensures these forced extensions
cover all cycles. No elimination order needs to be encoded. Thus any
unbounded rate in this test must use registrations beyond this triangular
criterion.

## Cyclically coupled packet assignments

The nonabelian cancellation criterion extends beyond triangular incidence.
Keep the same local positions and assign packet indices modulo $k$,
with $k\ge2$. For any permutation $\pi$ on those indices take the
nonroot cycles
$$
                 (0_j,1_{\pi j},2_{\pi j})
$$
and, on the root, concatenate $(3_j,4_j,5_j,6_j,7_j)$ in numerical
packet order. The nonroot holonomy reads
$d_{2_{\pi j}}d_{1_{\pi j}}d_{0_j}=1$. Since $P$ pairs positions 1 and
2, this forces $d_{0_j}=1$ for every packet without ordering the cycles.
In the reverse packet word the two positions 1 and 2 also cancel, since
they have the same $v$ and their signs are opposite. Its remaining
nonroot $v$ is the letter at $0_j$, which must therefore be trivial.
The normalized open group is trivial for **every** $\pi$.

The $P$ chart is plane for every $\pi$ because each nonroot triple has an internal
loop and a single edge to the root, whose remaining loops are consecutive.
For the $L$ chart, erase the two consecutive root loops in each packet.
The remaining map has one spoke from the root to each triple and a directed
edge from triple $j$ to triple $\pi j$, paired at the sites
$1_{\pi j}$ and $0_{\pi j}$. Around each triple the order is (incoming,
outgoing, spoke). There is one face per directed rim cycle. Writing $T$
for the numerical full cycle, the root rotation on the spokes named by
their triple is $\pi^{-1}T\pi$. On the remaining faces each step along
the root is followed by one backwards rim step. The number of these
faces is $c(\pi^{-1} T)$. There are $k+1$ vertices and $2k$ edges, so
planarity is exactly $c(\pi)+c(\pi^{-1}T)=k+1$. This includes all
noncrossing prefixes of $T$. Taking $\pi=T$ gives a passing family with
nonroot incidence $I+2\Pi$ (up to transposing the permutation matrix).
Its off-diagonal entries contain a directed $k$-cycle. The diagonal
of any literal triangular elimination would have to use the entries equal
to one, so no such elimination exists.

One larger class also has an exponential reconstruction. Suppose each
nonroot vertex contains a single distinguished site and all its other
sites are paired internally by $P$. Suppose the $P$-mate of each
distinguished site is on the root, and each eight-packet contains
exactly one such distinguished site. Encode the plane $(F,L)$ chart,
the distinguished sites, and the internal $P$-pairings separately around
each $F$-vertex, including the root. Each internal pairing is noncrossing
on its own cyclic order by the plane condition on $(F,P)$, so the total
cost is exponential. Each eight-circuit has exactly one unassigned
$P$-edge. The surviving edges form a path of length seven, whose two
ends must be joined. This recovers the whole registration even if the
distinguished sites occur in mutually dependent packet assignments.

## Binary test without triangularity

For completeness, before opening the root, the exact binary equations in
independent variables $v_i$ are
$$
                v_{Fi}+v_i=\sum_{j\in O(i)}v_j ,
$$
where $O(i)$ is the eight-site packet. In fact $g\mapsto v$ has
augmentation one in the binary group algebra of the dihedral group of
order eight. It is therefore a unit because the augmentation ideal of a finite
2-group in characteristic two is nilpotent. Alternatively the three-step
edge map sends the unique binary cycle word to three times itself and
is invertible on the quotient by the cycle word, by the vertex-potential
proof. The packet sum of the $v$'s equals that of the $g$'s since each
$g$ appears three times. For the normalized open group, **omit the
equation at $h$** and set $v_h=0$. In particular if the nonroot cycle
incidence matrix is square and invertible mod 2, summing around the
nonroot cycles forces every packet sum to vanish. The $v$'s are then
constant on cycles, the root constant is zero, and transposing the same
matrix forces all remaining constants to vanish. Such inputs pass the
binary test even without a literal triangular ordering. Normal generation
and counting in that larger class require additional arguments.

## Integral abelianization

Assume there are $k$ eight-site packets and $k+1$ cycles of $F$. Choose
a local numbering as above in each packet $Q$ and set
$\epsilon_i=(-1)^i$ in its local coordinates. Define the $k$ by $k$
matrix on nonroot cycles $f$ and packets $Q$ by
$$
                 M_{fQ}=\sum_{i\in f\cap Q}\epsilon_i.
$$
After the seam the absolute determinant of the native abelian relation
matrix is $(\det M)^2$. In particular the abelianization is trivial
exactly when $M$ is unimodular. A zero determinant gives positive
rational rank.

Indeed write $q_Q$ for the abelianization of $d_0$ at the origin of
packet $Q$. Then $d_i$ abelianizes to $\epsilon_i q_Q$. The packet
change of free basis above gives a presentation with generators $v_i,q_Q$
and one relation per packet,
$$
                 \sum_{i\in Q}\epsilon_i v_i=-3q_Q .
$$
The unit coefficient on any chosen $v$ in this relation eliminates the
eighth $v$ and yields exactly the seven tree-edge generators and $q_Q$.
The other rows are $v_{Fi}-v_i=\epsilon_i q_{Q(i)}$ off $h$, together
with $v_h=0$. Integrate down each $F$-cycle from a reference site,
using a path along the remaining edges on the root. This leaves one
constant $t_f$ for each nonroot cycle, the $k$ packet variables, and
the nonroot closure equations $Mq=0$. Substituting into the packet
relations gives $M^t t+Hq=0$ for an integral matrix $H$. With column
order $q,t$ the diagonal blocks are $M,M^t$, regardless of $H$.
The elimination steps used unit pivots, proving the assertion for the
native presentation.

For example take $(4_j,2_j,0_j)$ as the nonroot cycle of each packet
and concatenate the remaining sites on the root in increasing position
within increasing packet order. Both charts are plane. In each chart a
nonroot triple meets the root on three spokes in opposite cyclic orders
at the two ends, and the remaining adjacent root loop is confined to
its packet. The attachment for each packet occupies its own interval
of the root. Here $M=3I_k$, giving finite abelianization of order $9^k$
even though the binary test passes.

[Structural checks on the words, binary system, Euler equalities and native groups](verify_dihedral_packets_with_one_open_return.py)
