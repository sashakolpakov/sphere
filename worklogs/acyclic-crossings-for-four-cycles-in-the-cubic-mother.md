# Acyclic crossings for four-cycles in the cubic mother

Use a full order $P$ on $4k$ sites. Match all sites by chords of
two colours, red $A$ and blue $B$, with each colour separately
noncrossing. Each letter $A,B$ also denotes the product of its
transpositions. Put $D=AB$. Pair up the chords **within** each
colour by a fixed-point-free involution $p$ on the $2k$ chords.
For each pair choose either of the two four-cycles squaring to
its two transpositions. Their product is $T$. Put
$$
                      S=PA,\qquad K=ST.
$$
Permutations act rightmost first and group labels multiply in
traversal order.

Make a directed graph on the chords. For each crossing $a,b$ put
$$
                       a\longrightarrow p(b),\qquad
                       b\longrightarrow p(a).                    \tag{1}
$$

**Theorem.** When (1) is acyclic, the single numerical condition
$$
                              c(K)=k+1                           \tag{2}
$$
suffices for the [pair test](local-pair-slopes-in-the-cubic-mother.md)
to have trivial group. Use $b_i=1$ on one even site in each
four-cycle of $T$, zero elsewhere. Moreover $c(K)\le k+1$ and (2)
is necessary for any choice of the pair exponents to work. The
number of passing named $T$ at fixed $P,A,B$ is therefore bounded by
$$
                    C^k\sum_{j\le183k} S_{4j} .                  \tag{3}
$$
Thus these pairings and phases can be checked without a word or
determinant test. The final section bounds their count and shows
how far beyond acyclicity a lower-bound search needs to go. The
$183$ uses $m=4k,w=k$ in the pair test. Before the cycle test and
(1), the candidate count for $2r$ red and $2s$ blue chords is
$(2r)!(2s)!/(r!s!)$.

The coefficient action has the required cycle equality. In fact
$S=PA,SD=PB$ have respectively $1+|A|,1+|B|$ cycles, with bars
counting chords. Also $c(D)=2k$. The group $\langle S,D\rangle$
is transitive since its orbits are preserved by $A$ and thus by
$P$. Its centralizer acts freely, so the loss to simultaneous
conjugacy at fixed coefficients is at most $4k$. The action $(S,T)$
of the free group of rank two is already transitive and recovers
the pairing and phases in numerical coordinates. Thus we are
counting subgroup conjugacy classes up to this same loss before
applying the return transfer.

## Why the extra group elements become central

Use $e_i,c_i,\ell_i$ from equation (4) of the pair test, constant
on $S,D,DS$ cycles respectively. The equations
$e_i=c_{Ti}\ell_{Ti}c_i$ imply, at the two ends of every chord $a$,
$$
     e\text{ agrees across }a
             \quad\Longleftrightarrow\quad
     \ell\text{ agrees across }p(a).                              \tag{4}
$$
Indeed $T$ commutes with $D$ so both outside factors agree.

The red chords connect the cycles of $S$ in a tree. There are
$1+|A|$ cycles, and $P=SA$ proves connectivity. The path between
the endpoints of a blue chord $b$ uses exactly the red chords
crossing $b$. To see this, read the intervening $P$ interval on
the tree. Each red chord steps across its edge, so exactly those
traversed oddly survive in the tree path. Likewise the blue
chords form a tree on the cycles of $SD$. For the $\ell$ values
on $DS$ use the conjugation by $D$ to $SD$. It swaps the ends
of every chord and leaves every endpoint agreement unchanged.

In a topological order of (1), at a red chord $a$ prove agreement
of $e$ across $a$, and at a blue chord $b$ prove agreement of
$\ell$ across $b$. Indeed, for $a$ we already have all the blue
agreements crossing $p(a)$. They give agreement of $\ell$ across
$p(a)$, which gives the desired equality by (4). The argument for
$b$ exchanges the trees. Both lists become constant, so by the
pair test all $U_i$ equal a single central $U$. This part uses no
$K$ products.

## Why the alternating quotient vanishes

The involution $p$ reverses the arcs of (1). Choose a topological
order reversed by $p$ by placing a source first and its mate last,
then recursing. Take the last $k$ chords as a matching $L$,
extended by the identity. This selects one chord per pair.
No two selected chords cross, since an arc from a selected chord
to the mate of a selected chord would go backwards.

Put
$$
                  H=P L,\qquad Z=L A T.
$$
Then $K=HZ$. On each quartet $A$ is either both transpositions
or neither, so $AT$ is either $T^{-1}$ or $T$. Multiplying by $L$
on the left gives a matching $Z$ interchanging the two chords.
Thus $c(H)=k+1$ and $c(Z)=2k$. The edges of $L$ form a tree on the
cycles of $H$.

Here is a useful observation in any group. Suppose $h_i$ is
constant on $H$ cycles, and
$$
                   h_i^{-1}h_{Zi}=h_{Di}^{-1}h_{ZDi}
                         \qquad (i\text{ on }L).                  \tag{5}
$$
Then $h$ is constant. Indeed for a selected chord $a$ the path
in the $L$ tree joining the ends of $p(a)$ consists exactly of
the selected chords crossing $p(a)$. All these precede $a$ by (1).
Induction gives $h_{Zi}=h_{ZDi}$, so (5) gives $h_i=h_{Di}$.
The tree proves the assertion.

In particular $\langle H,Z\rangle$ is transitive, by applying the
observation to bits constant on its orbits. Hence
$c(H)+c(Z)+c(K)\le4k+2$, giving the claimed upper bound in (2).
The alternating letters on all $T$ cycles have one binary
dependency among the $K$ rows by summing the rows. A trivial
alternating quotient therefore requires $c(K)\ge k+1$.

Assume (2). Write $z_i$ for the alternating letters, so
$z_{Di}=z_i$ and $z_{Zi}=z_i^{-1}$. The products along the $K$
cycles are one. There are values $h$ constant on $H$ cycles
with $z_i=h_i^{-1}h_{Zi}$. Indeed label the two orientations
of every $Z$ edge by these inverse values $z$. Integrate on a
spanning tree of the $H$ vertices. The remaining $k$ edges
connect the $k+1$ product cycles in a tree. Connectivity follows
because a cut of the product cycles supported on the original
tree would give a nonempty binary cycle there by summing the
boundary walks. Each successive leaf product forces its last
edge label after normalization to be one. This proves the
assertion without commuting letters.

Now $z_{Di}=z_i$ gives (5). So every $h$ is the same and
all $z$ vanish. The full group reduces to the central cyclic
group generated by $U$. The chosen sum of the $b_i$ is
$k=1+2k-c(K)$, so multiplying the $K$ rows kills $U$ as in
the pair test. This proves (3).

## Recovering the unique colour split from the coefficient action

There is an exact converse for the propagation rule (4).
Start from *any* $T$ consisting of $k$ four-cycles, $D=T^2$ and
$S$ such that $S,D$ act transitively and
$c(S)+c(D)+c(SD)=4k+2$. Keep two partitions, initially the
cycles of $S$ and $DS$. At chord $a$ compare its ends in the
first partition with the ends of $p(a)$ in the second. When they
agree in one partition, merge in the other. Continue to closure.

**Both partitions become single classes if and only if the input
arises from (1) with an acyclic graph.** In that case $A,B,P$
are unique for the given $S,T$. In particular the test handles
multiple coefficient cycles without guessing any tree or order.

To prove necessity each of the $2k$ comparisons can make at most
one productive merge. The two partitions need exactly
$c(S)+c(DS)-2=2k$ merges. Thus every comparison is used productively.
Take $A$ to consist of the chords whose comparison merges the first
partition. They form a spanning tree there. The complementary chords
$B$ have $p(B)$ a spanning tree in the second partition.

For any spanning tree on the $S$ cycles the complementary edges
form a tree on the $DS$ cycles. This is the same cut argument as
above applied to $S,D$ with $D$ the matching, using conjugation
by $D$ to identify the $SD$ and $DS$ lists of walks. Consequently
$p(A)$ is also a spanning tree in the first partition.

In fact $A$ is the unique subset $A'$ for which $A'$ and
$p(A')$ are both spanning trees in the first partition. Look at
the earliest comparison in a successful sequence where membership
in $A$ and $A'$ differs. If it merges in the first partition,
the two ends in the second partition are already connected by
earlier edges in $p((A')^c)$. But the current second edge also
belongs to that tree, a contradiction. If it merges in the second
partition, the same argument uses the tree $A'$. Taking $A'=p(A)$
proves $p(A)=A$.

Now $P=SA$ is full because the tree transpositions join distinct
cycles successively. Since $S=PA$ and $SD=PB$ have respectively
$1+|A|$ and $1+|B|$ cycles, both colours are noncrossing. For this
last fact each transposition must split a cycle, and an interlaced
pair used first would make a join. The earlier productive merges
supply the entire unique path needed at every comparison.
Recording each merge by the edge it actually joins, red for the
first partition and blue for the second, gives a topological order
of (1). This proves necessity. Sufficiency is the propagation
argument already given.

## A distinction from splitting every pair between two lists

On $P=(0\,1\,2\,3\,4\,5\,6\,7)$ take
$$
 A=(0\,1)(2\,5),\qquad B=(3\,7)(4\,6),\qquad
 T=(0\,2\,1\,5)(3\,4\,7\,6).
$$
The second red chord crosses both blue chords. The order second
red, both blues, first red works in (1), and
$K=(0\,6\,4)(1\,3\,5\,2)(7)$ satisfies (2).
There is **no** splitting of the same chord pairs on this clock
that puts one chord of each pair in each of two noncrossing lists.
The list containing the second red chord would have to omit
both blue chords. This distinction persists at every multiple
by concatenating independent copies on consecutive intervals of
the full order. Concatenation joins one $K$ cycle of each copy,
since the last successors of the separate full orders are joined
in a cycle, and no crossing between copies is added.

## How many cyclic dependencies must a lower-bound construction keep?

The [transport folding criterion](folding-the-transports-in-the-cubic-mother.md)
shows that the two-partition test above detects exactly when the
transport relations alone make $U$ constant. Indeed at a colour with
two occurrences, the fold is exactly comparison (4). The count
within this completely folded sector is **at most exponential**.
The following estimate gives a quantitative restriction also for
the actions outside that sector.

Start with arbitrary $S,T$ as in the converse. Allow any spanning
tree $A$ on the $S$ cycles, so $P=SA$ is full and $A,B$ separately
noncrossing as above. Discard $b$ whole pairs of chords. Require
only that the remaining pairs preserve the two colours and that
their directed graph (1) is acyclic. Use the least such $b$
over all trees and discards. For $c(ST)\ge k+1$ the number of
simultaneous classes with $b\le b_0\le k$ is at most
$$
            C_1^k (4b_0-1)!!\,(2b_0-1)!!,                         \tag{6}
$$
with empty products one. Thus in this four-cycle test even a
slowly unbounded logarithmic count per site requires
$b\log(2+b)/k$ unbounded. This restriction applies before asking
for a nonabelian proof and to all choices of the local exponents
of linear total cost, since those add only an exponential factor.

Here is the count. First retain only $k'=k-b>0$ pairs, with primes
for the resulting permutations. Each discarded quartet contributes
a four-cycle or two transpositions to $AT$ according as its pairing
preserves or exchanges colours. Erasing these factors decreases
$c(PAT)$ by at most $3b$. After that, deleting the discarded sites
from $P$ by first return preserves the cycle count of the product,
since a cycle solely on discarded sites would be a full cycle of
$P$. Thus
$$
                   c(P'A'T')\ge k'+1-2b .
$$
Use $H,Z,L$ from the acyclic proof on the remaining sites, dropping
primes from now on. The pair $H,Z$ is transitive with
$c(H)=k'+1$, $c(Z)=2k'$ and $c(HZ)=k'+1-2g$ for some $0\le g\le b$.
Its unnamed rotation costs at most $C_2^{k'}(4b-1)!!$ choices.
Indeed contract a spanning tree, recording the tree and places
of attachment in contour order at exponential cost. Delete a
spanning tree of the cycle walks in the resulting one-vertex
rotation, merging two walks at each deletion. This leaves $2g$
edges, whose $4g$ ends can be paired in $(4g-1)!!$ ways. Mark the
retained ends. On reinsertion all deleted pairs split walks, so
they are noncrossing in the unique remaining walk order. This
costs only exponentially many choices.

It remains to recover $L$ and the other chords on this unnamed
rotation. Mark all sites by their colour and by membership in $L$.
At each $H$ vertex the sites of $L$ are ports of a tree edge whose
other end is initially unknown. Attach a terminal leaf for each
other site. The tree, with these leaves, has contour order $HL=P$
on the terminals by restriction. The terminal pairing in this
order is noncrossing separately in each of the two colours.

Use the [decoder for a partly visible tree](reading-cancellations-in-a-partly-visible-schreier-forest.md#a-decoding-lemma-for-trees).
A vertex of large degree may first be expanded to a trivalent tree
with its incident slots in order, making the new edges visible
from the start. This keeps linear size. With $O(k')$ bits the
decoder reads every terminal pair as soon as the path between
its ends is visible. Whenever it reads a pair, its two $Z$ images
give the ends of one unknown $L$ edge. Install that edge. Every
edge becomes known, because a terminal pair $p(a)$ needs only
edges crossing it in $L$, which precede $a$ in (1). No topological
order is sent. We recover $P=HL$, both colours of chords and
$T=ALZ$. A cyclic origin suffices to number the result.

Finally put back the missing sites in the full order. Positions
and colours cost exponentially many choices, and the two discarded
chord systems are noncrossing separately. Their $2b$ chords have
at most $(2b-1)!!$ pairings and $2^b$ phase choices. This last
argument alone covers $k'=0$. Summing proves (6).

[Permutation, folding, cycle, determinant and deletion checks](verify_acyclic_cubic_crossings.py)
