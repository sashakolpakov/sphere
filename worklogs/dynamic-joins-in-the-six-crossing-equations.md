# Dynamic joins in the six-crossing equations

Take the [two permutation pairs](two-permutation-pairs-and-the-six-crossing-equations.md)
for the cubic mother. Fix transitive $Y,Z$ on $n\ge1$ names with
$c(Y)+c(Z)+c(Y^{-1}Z)=n+2$. Count the roots
$$
              K^2=YKZ,\qquad x\longmapsto x+xK-xZ
                   \text{ invertible over }\mathbb F_2 ,
$$
where $(xK)_i=x_{Ki}$. Use the
[two rounds of adjacent cancellations](transporting-internal-arrows-after-the-first-six-crossing-joins.md).
For any family with at most $q$ blocks after those rounds, the number
of named roots is at most
$$
             \exp(O(n))\,\left\lfloor(3q+1)/4\right\rfloor ! .
                                                               \tag{1}
$$
For the [thirty-role construction](the-five-cyclic-lists-on-the-thirty-roles.md)
the bound improves to
$$
             \exp(O(n))\,\left\lfloor(q+1)/2\right\rfloor ! .
                                                               \tag{2}
$$
The saving comes from joining two blocks **before** supplying either
match. A join may interchange the banks. We keep the two copies
synchronized through any number of such joins.

## Starting data

Write $W=Y^{-1}Z$, $C=Y^{-1}K$ and $A=K^{-1}Z$. Bank 0 has the
given pair $Y^{-1},Z$. Bank 1 has an anonymous copy $C_0,A_0$ of
$C,A$, with product $W_0$. The matching $\sigma$ sends bank 1 to
bank 0 and conjugates $C_0,W_0$ to $C,W$. We call $u$ in bank 0
and $\sigma^{-1}u$ in bank 1 the two copies of a site $u$.
The first reference proves the following under the hypotheses above.

* Bank 1 costs $O(n)$ bits up to naming.
* The binary matrix whose rows are the parities of the $W$-cycle
  names in the cyclic lists
  $$
                i,\ Ci,\ Ki,\ CKi,\ CZi,\ Zi                         \tag{3}
  $$
  has kernel exactly the constants. Indeed the matrix acts on cycle
  labels $t$ by applying the displayed invertible operator to
  $x_i=t_{[Ci]}-t_{[i]}$, and $\langle C,W\rangle$ is transitive.
* Each list reads a closed word. Cross at the first site from bank 0
  to bank 1, then alternate directions. The local steps *after*
  successive crossings are $C_0,Y,C_0,Y^{-1},C_0^{-1},Z^{-1}$
  in traversal order. Each position as a function of $i$ is a
  permutation of sites.

Begin with the individual product cycles. At each of the two rounds,
whenever two disjoint pairs of cyclically adjacent positions in (3)
agree within each pair in the current partition, join the two remaining
blocks. Apply all joins simultaneously and take components. The second
reference supplies, in $O(n)$ bits, the transported factor arrows
internal to individual cycles and then to first-round blocks. For either
round we can thus replace each cancelled pair with its intervening
step transported to the other bank. The two surviving crossings are
oppositely directed. The segments between them, read one forward and
one backward, give corresponding links between their sites, one per
bank, described by bounded words in known partial maps.

Retain a spanning forest of these joins at each round, together with
a tree of product steps in each original cycle. On the underlying sites
we now have one tree per second-round block. Each tree edge has two
lifts linking the copies of its endpoints. Record the short word
of each lift in both directions at its two ends. Give corresponding
outgoing lifts the same port number at the two copies of a site and
distinct outgoing edges distinct port numbers. All these marks cost
$O(n)$ bits. The product steps have degree at most two, and each site
has at most six occurrences per round, by (3). Each retained joining
row is used at most once in its round, since any two nontrivial joins
from that row would have the same binary support on the current blocks.

## Growing a forest with two lifts

At a given time some trees have their matches installed. The remaining
trees represent the unknown blocks. We may pay for a block by giving
one matched site in it. We also use two operations on a row, with
all occurrences outside the specified unknowns already installed.
Segments **exclude** their two endpoint crossings. All interior
crossings use installed matches.

**Join.** If the only two unknown occurrences are in distinct blocks,
with sites $u,v$, take both segments between them. Read both from
$u$ to $v$, reversing one. They start at the two different copies of
$u$ and end at the two different copies of $v$. They may both switch
banks. Add the edge $uv$ to the forest and record the two lifts with
ports and reverse readings as above. We have joined two unknown blocks
into one without a seed.

Regard each lift as a single edge, regardless of the sites visited
inside its word. The lifts of any tree form two disjoint trees, called
its sheets, each containing exactly one copy of each site. This follows
by extending from a root along the unique tree paths. A sheet can use
sites in both banks. In particular, knowing a match reveals the match
at each neighbour once both port words can be read, by pairing their
endpoints according to which is in bank 0.

**Free installation.** Suppose just one unknown block remains on
the row and its multiplicity is odd. Give its two sheets temporary
signs. Each occurrence crosses from one sheet to the other. Two
cyclically successive occurrences of this block have the same
direction in these signs, since an odd list cannot alternate.
For a single occurrence take the whole intervening circuit.
The segment from just after the first to just before the next
therefore goes between *opposite sheets*. Its endpoints may lie
at different sites and even in the same bank. Mark the segment by
its start and bounded word. Root this block at any one underlying
site and mark, at every nonroot copy, the port toward the root.
Following these pointers from the two ends of the segment gives
the two copies of the very same root. This installs its match.
No sheet signs need to be transmitted.

## Choosing rows and paying for seeds

Pay first for one block. While any unknowns remain, their indicator
on the original product cycles is nonconstant. Thus some row has an
odd number of unknown occurrences. Its even length implies that it
also has at least one installed occurrence. Write $d$ for the number
of distinct unknown blocks there.

For six crossings, $d\le5$. If $d\ge4$, at least two of the unknowns
occur once. Pay for all other unknown blocks in the row and join
these two. This spends $d-2$ seeds for a drop of $d-1$ in the number
of unknown blocks. For $d\le3$, keep a block of odd multiplicity,
pay for the others and install it for free. This spends $d-1$ seeds
for a drop of $d$. Both ratios are at most $3/4$.

For four crossings, if $d=3$ all unknowns occur once. Pay for one
and join the other two. For $d\le2$ use free installation as above.
Both ratios are at most $1/2$. The initial seed and the remaining
drop of at most $q-1$ give the respective factorial arguments in
(1) and (2).

One can first exhaust any available operations with no payment,
including a join on two distinct sole unknown occurrences even
when the total number of unknown occurrences is even. A segment
between opposite sheets also installs a single unknown block for
free whenever it exists, regardless of multiplicity. Used rows
remain even on all unknown blocks, so this causes no replay cost.

In the thirty-role construction, the first four of the five lists
each have one adjacent pair already equal at the product-cycle
level, of types $2,5$ or $10,11$. Replace that pair by its transported
step as above, leaving four crossings. The fifth row is the binary
sum of the first two at the same chamber. Each list occurs there,
and extra constant rows vanish. Consequently the four-crossing rows
still have kernel just the constants. This reasoning survives every
subsequent identification of cycle names.

## Replay without a schedule

In the completed forest every tree is installed exactly once and
rooted at that time. Mark the roots, parent ports and paid status
on both copies. For $s$ paid trees specify the bijection of their
marked roots in $s!$ ways. No phase is needed. All words used for
links and free segments have bounded length in a fixed alphabet
of local steps, transported arrows, crossings and inverses. A row
used for a dynamic operation has even multiplicity in every
remaining unknown block afterwards, a property preserved by all
further joins and installations. It cannot be used again. Hence
(3) bounds the number of additional marks at each site by a
constant, also for shortened rows. The complete auxiliary record
apart from the bijection costs $O(n)$ bits.

Install the paid roots. At any installed pair, try reading both
words of each common outgoing port to pair their endpoints. Also
try every marked free segment followed by both parent paths to
the marked roots. Wait whenever any required interior crossing is
missing. Iterate until no new pair is obtained. Every successful
read is true, since only previously correct matches can be used
in a word. To see that the scan suffices, consider installations
in their construction order. In each tree, all its link words
use interior matches from earlier installations only. This holds
also for its free segment if present. Thus once earlier trees are
known, its root pair is available and every edge can be followed
from it. Induction recovers $\sigma$ everywhere, hence $K=YC$.

## What iteration alone gives

The estimate already allows arbitrarily many dynamic joins. In
the abstract four-entry incidence problem, full binary rank by
itself cannot make the seed count sublinear by iterating these
operations. Take a common installed block and $b$ disjoint sets of
four further blocks. For each set take the four rows consisting
of the common block and three of the four. After pinning the common
block the matrix is a direct sum of $I+\mathbf1\mathbf1^{\mathsf T}$
of order four, invertible over $\mathbb F_2$. Each untouched set
still has three different unknowns in every row meeting it.
A first seed in each set is unavoidable under these rules.
One may use separate occurrence sites within the common block to
keep the incidence per site bounded. This is a limitation of the
rank argument alone. It does not assert realizability by the
specific permutation words (3).

[Two-sheet replay and arithmetic checks](verify_dynamic_crossing_joins.py)
