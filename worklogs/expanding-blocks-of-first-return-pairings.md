# Expanding blocks of first-return pairings

Define a counting problem on **one fixed list of directed links**
with no ambient group action to supply. The following reduction
uses the full normal-generation test in
$\Gamma=A_4*_{C_3}S_3$. It also works with just the binary test
if the local group condition is weakened correspondingly.

## The local count

Use $m$ directed links. Partition their $2m$ ends into $2r$
nonempty cyclic lists, called stars. At a star the ends can be
heads or tails in any order. The links, stars and orders are
fixed on numbered ends. A choice consists of a matching of
the stars and an order-reversing bijection of the ends at
each matched pair, exchanging heads and tails. Follow a link
and then take the matched turn from its head to a tail. This
partitions the links into directed circuits.

Give one generator to each matched pair of stars. Read it on
a turn from the first star to the second and its inverse on a
turn in reverse. The choice of first star is arbitrary. Count
only choices satisfying all of the following.

* Each circuit has length two or three.
* The words of the circuits normally generate the free group
  on the $r$ generators.
* Form the simple graph $G$ on the pairs, joining different
  pairs used on the same circuit. The graph is connected.
  For every set $U$ of $s$ pairs with $1\le s\le r/2$ the
  number of other pairs adjacent to $U$ satisfies
  $$
    |\partial U|\ \ge\
    \frac{s}{\log_2(2r)\,(\log_2(2s))^{1+\epsilon}} .             \tag{1}
  $$

Fix any $\epsilon>0$. Let $B_\epsilon(m,r)$ be the maximum
number of such choices over the fixed data. The graph $G$ can
change with the choice. In particular the expansion condition
applies to the graph **after** pairing the stars.

**Theorem.** For all unmarked sphere inputs,
$$
  \log S_N \le O_\epsilon(N)+
    \max_{\sum_i m_i\le 3(N+1),\ \sum_i r_i\le N+1}
       \sum_i\log\max(1,B_\epsilon(m_i,r_i)).                    \tag{2}
$$
Thus a uniform exponential bound on this local problem suffices
for the entire count. Conversely, unbounded $\log S_N/N$ would
force unbounded $\log B_\epsilon(m,r)/m$ on individual fixed
lists satisfying these restrictions, for every $\epsilon>0$.
The lists in that assertion can be restricted to those reached
by the reduction. A large count on arbitrary lists need not lift
back through the omitted equations of the mother group.

## Reading a normal presentation from any two trees

Use rightmost-first actions and traversal-order word labels.
Write
$$
 \Gamma=\langle a,b,t\mid a^3=b^3=(ab)^2=t^2=(at)^2=1\rangle,
 \quad u=ab,\quad p=b^{-1}t,\quad v=at=up .
$$
Take a transitive action on $12N$ names with free restrictions
to the finite factors and with the first returns of $p$ normally
generating the point stabilizer $H$. The
[flag dictionary](mother-group-permutation-coordinates.md)
includes the sphere count here. Recall the
[two connected graphs](disagreement-cycles-of-extensions-in-the-flag-mother.md#two-incidence-graphs).
$P$ has vertices the $\langle b,t\rangle$ orbits and edges the
pairs of $p$-cycles exchanged by $u$. The graph $Q$ has vertices
the $A_4$ orbits and edges the $S_3$ orbits, called rows.
Choose any spanning trees of $P,Q$ independently. Both have
$g=N+1$ edges outside their respective trees by binary rank.

Use one letter per edge of $P$ outside its tree. Label $u$ on
the two $p$-cycles of this edge by this letter and its inverse,
respectively. On the tree of $P$ put label one. Write $U(i)$
for the label at the start of the $u$ arrow at $i$. Label
$b,t$ by one. For every row outside the tree of $Q$ take one
of its two $a$-cycles and read $(b^{-1},u)$ three times.
The resulting $g$ words normally generate the free group on
the $g$ letters.

Here is a direct proof. Work in the group presented by those
words. On the $a$ step starting at $i$ the label is
$U(b^{-1}i)=U(ai)^{-1}$. On the $a$ step starting at $vi$
it is $U(b^{-1}vi)=U(pa^{-1}i)=U(a^{-1}i)$.
Since $vav=a^{-1}$ the other end of the row therefore reads
a cyclic shift of the inverse. At one regular $A_4$ packet
the $b$-orbits form four vertices and the six $u$-pairs join
each pair of vertices once. Indeed $\langle b\rangle$ and
$u\langle b\rangle u$ intersect trivially. The four $a$-cycles
read the four triangles on these vertices. Each uses three
distinct vertices by the same trivial-intersection argument for
$\langle a\rangle,\langle b\rangle$. Each vertex occurs three
times, so each is omitted once. In a group, closure on any three
triangles implies closure on the fourth by expressing its three
edges as differences of products from the omitted vertex.
Peel leaves of the tree of $Q$ to get every row.

Now all defining relations of $\Gamma$ have trivial labels on
every starting flag. In particular $u^2$ and $(up)^2$ read
the identity since $U(ui)=U(i)^{-1}$ and $U(pi)=U(i)$.
Consequently labels of loops at a fixed flag respect the
stabilizer relations and are trivial on the based first returns
of $p$. Normal generation forces every loop label to be one.
Integrating from that flag gives a well-defined group potential
on names. It is constant on every $\langle b,t\rangle$ orbit
and equal across tree edges of $P$. Thus it is constant
everywhere and all the letters are one. This proves the claim
using just the presentation of the mother. For the binary version
one may perform the argument with additive labels over
$\mathbb F_2$ instead.

## The known links and their components

Record $b,t$ and the tree pairings of $P$ at linear cost by the
[tree code](disagreement-cycles-of-extensions-in-the-flag-mother.md#counting).
Mark just the $3g$ directed $b^{-1}$ arrows in the chosen walks.
Their sources are distinct since the $a$-cycles are disjoint.
At each $p$-cycle put all marked ends in cyclic order along $p$,
a head just before a tail in case both are at the same name.
A head at $i$ is matched to the tail at $ui$ and conversely
when read backwards. Thus these ends match in reversed cyclic
order on the paired stars, including the case of ties,
by $upu=p^{-1}$. Once a single matched turn is specified the
entire raw pairing, including the shift of the original $p$-cycles,
is determined.

Erase a known pair by splicing its incoming links to the
appropriate outgoing links at every turn there, discarding
closed circuits with no remaining turn. Do this first on the
tree of $P$. At all stages the links and the cyclic orders on
remaining stars are available without any unresolved pairing.
On the words, erasure just sets the corresponding letter to
one. Hence the presentation stays trivial after every set of
erasures. Its binary matrix has full column rank on the remaining
pairs, so both stars of each remaining pair have ends. Every
remaining circuit has at most three turns. All its links together
use disjoint original arrows.

Consider the visible graph on stars joined by the current links.
Its components are exactly the components of the true graph $G$
after the two stars of each pair are identified. Indeed colour
each visible component by an arbitrary bit. Each still unknown
pair has a colour difference. These differences sum to zero
on every circuit by telescoping, so full column rank forces
them all to vanish. Thus the two stars of a pair are already in
one visible component. After identification, the links record
successive turns around the circuits and give exactly the
connectivity of $G$. This is the
[component lemma](local-pairings-from-the-first-return-matrix.md#a-graph-that-can-be-read-before-the-pairing)
in this special case. Each component separately has trivial
word group by killing the other letters. Erasing pairs leaves
the induced graph of $G$ on the other pairs, since the
definition uses co-occurrence.

## Removing singletons at linear total cost

Whenever a circuit has one turn left, use its one remaining link
to supply that turn and erase its pair. In the true action give
this operation priority, breaking ties by the least original
tail at the missing step. Its implementation needs no list of
times or addresses. For each row actually used this way flag
its three original arrows and mark the tail and head of its
last turn on them. These marks are disjoint between rows.
The receiver starts at each such tail and follows marked arrows
and installed turns until reaching the marked head of that row
or waiting at an unknown turn. A path cannot leave the row.
On reaching the head the remaining turn closes the walk, so
the pair is determined. Skip targets already erased.
Every enabled instruction describes a genuine one-turn circuit.
Whenever the encoder has one to use, the one it uses is among
the enabled instructions. Taking the least enabled tail therefore
reproduces its choice. All flags and marks cost $O(N)$ bits.

## Cutting a component

At a connected component with $r$ remaining pairs, if (1)
fails, choose a witnessing $U$ and supply the $z=|\partial U|$
boundary pairs. Here $z\ge1$ by connectivity. Among the $2r$
visible stars specify the two stars of each supplied pair by
local ordinals. Mark one corresponding turn for each such pair
by an advance bitmap on the original ends. This supplies every
offset at linear total cost since a pair is erased only once.
The extra cost at this node, including a unary value of $z$,
is $O(z\log_2(2r))$. Erase the supplied pairs. The component
lemma recovers all the new parts, including the separation
of $U$ from its exterior, without sending $U$.

Charge this cost equally to the $s$ members of $U$. Each member
pays $O((\log_2(2s))^{-1-\epsilon})$. At its next such charge
the size of the charging set is at most $s/2$, since its new
component had size at most $s$ immediately after the cut and
can only shrink. Each dyadic size is charged at most once.
The convergent series gives total cost $O_\epsilon(N)$ even
for unbalanced cuts.

## The terminal counts

After singleton priority take the visible component with least
remaining original end, and give one bit distinguishing a cut from
a terminal count. If the true graph there meets (1), the known
links and stars give one fixed instance of the local problem.
Give the actual matching with its reversals as an ordinal among
the counted choices there. This is an information bound. The
finite list is defined by the predicates above, and no efficiency
assumption on recognition of the word group is needed. Erase
that component. Distinct terminal components have disjoint
original arrows and disjoint pairs even when obtained at
different times. Thus their sizes satisfy both budgets in (2).
There are at most $g$ nonempty operations, so rounding and
decision bits fit the common linear cost. At the end the entire
permutation $u$ is known, hence also $a=ub^{-1}$. This proves
(2).

In particular a sequence of superexponentially large sphere
families would force local examples with $r\to\infty$ and
$m=o(r\log(2r))$ along a subsequence. Indeed the total count
on any fixed list is at most $2^{O(m)}r!$ by giving the
matching and one offset per pair. Expansion in (1) alone is
not an estimate for the number of choices of the pairing.

[Checks of the oriented rows, star orders, deletions and components](verify_expanding_return_blocks.py)
