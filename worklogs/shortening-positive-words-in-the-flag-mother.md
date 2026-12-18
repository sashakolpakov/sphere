# Shortening the positive words of a mother-group action

Work in the [two positive returns](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md)
of $\Gamma=A_4*_{C_3}S_3$. Letters are cycles of $v$, and each
$t$-cycle reads one relator in those letters. Call the pair passing if
it is transitive, the group presented is trivial and
$$
         c(t)=c(v)=q,\qquad c(t^{-1}vtv^{-1})=m+2-2q
$$
on $m$ sites. The transfer gives $30m$ tetrahedra with at most
48 readings up to simultaneous conjugacy per unmarked sphere.

Keep $M$ sites forming a union of whole $t$-rows. The other $s$ sites
form $a$ active rows. Partition the active sites in the $v$-cycles
into $g$ nonempty consecutive lists, breaking cyclic order anywhere
on entirely active cycles. There is always a choice with $g\le M+q$.
Use each initial list's name as a tag on all its occurrences.

**Shortening theorem.** Suppose that no cyclic active row of tags
contains $W^H$ for a nonempty word $W$ and fixed $H\ge2$, looking
for factors of length at most the row length. There is a passing
pair on
$$
          O_H\big(M+a+g^{\delta}s^{1-\delta}\big)                \tag{1}
$$
sites for some $\delta=\delta(H)>0$. Marking just the original kept
sites recovers **both** original first returns to them. All estimates
are uniform in the two permutations. It suffices, for example, that
each row visit any one list fewer than $H$ times. Distinct visits to
the same letter in different lists count separately.

## A product substitution respecting the orders

Suppose $I$ is a list of $k$ consecutive active occurrences on
letter $A$, and $J=tI$ is a list of consecutive occurrences in
the same forward order on letter $B$. Require $I,J$ disjoint,
allowing $A=B$. For each of these $k$ factors $AB$ replace its
two occurrences by one of a new letter $E$. Add two new rows
$$
                          A B D,\quad D E
$$
with $D$ also new. In the old columns replace the intervals $I,J$
by their respective single occurrences in $ABD$. Order the $E$
column by the occurrence in $DE$ followed by the $k$ products in
$I$ order. The $D$ column has size two.

Eliminating $D=(AB)^{-1}$ and $E=AB$ recovers the original group,
also for adjacent factors or a whole row equal to one factor.
The parameters become $m-k+5,q+2$. To check the cycle equality,
use the [graph on the incoming and outgoing copies of the letters](recovering-positive-letter-mates-from-marked-return-edges.md).
Edge $i$ goes from the outgoing letter at $i$ to the incoming
letter at $ti$. The rotations on the edges are $v,t^{-1}v^{-1}t$.
Their product is the inverse commutator. The graph is connected
since the relators have full abelian rank. Indeed assigning distinct
rational numbers to components and taking outgoing minus incoming
at each letter gives a vector annihilated by the relator matrix.
Hence all mates are in the same component as each other, and
transitivity finishes the argument.

The $k$ edges from outgoing $A$ to incoming $B$ are consecutive
with opposite rotations. Reducing to one deletes $k-1$ two-edge
faces, each a fixed point of the rotation product. At incoming $A$
split off the consecutive ends arriving at $I$ to incoming $E$.
Insert the two-edge path via outgoing $D$ between these two parts.
At outgoing $B$ split off the ends leaving $J$ to outgoing $E$,
inserting the path via incoming $D$. Splitting a rotation along an
interval and joining the parts by a path preserves the number of
face circuits. Tracing a face just inserts one trip along the path
at each of the two boundaries of the interval. This also holds
when the old side has no remaining ends, giving an excursion out
and back. These are exactly the prescribed rotations, since the
new $DE$ entry separates the two boundaries on each $E$ copy.
When $A=B$ the split intervals are disjoint from the removed ends
in their respective rotations. An edge can have both ends moved.
Thus the commutator count changes by $1-k$, as required. All
rotations remain connected. The first returns on the kept sites
are unchanged.

## Few parallel runs per round

At any round let $b$ be the number of current lists on the active
columns and $l$ the active length. Initially $b=g,l=s$. A list
represents one fixed nonempty word of initial tags at every one of
its occurrences. The added defining rows will always be inactive.

Make an auxiliary graph using only active steps $i\mapsto ti$, on
outgoing and incoming copies of the $b$ lists. Use forward list order
at outgoing copies and reverse order at incoming copies. These
rotations are planar. The full rotations are planar by the cycle
equality and connectedness, and the auxiliary graph is obtained
by deleting edges and splitting vertices into consecutive intervals.

A run is a maximal sequence of steps consecutive in both forward
lists. There are at most $6b$ runs. Indeed in a component with
$e\ge2$ edges and $u$ vertices let $f_2$ count two-edge faces.
All faces have even length, so
$$
              2e\ge 4(e-u+2)-2 f_2 .
$$
Each two-edge face connects distinct edges, since traversing one
edge twice in such a face would give an isolated edge component.
Hence there are at least $e-2u$ continuations in cyclic list
orders, a bound valid also in the isolated case. On passing to
linear lists, at most $2b$ continuations break at endpoints.
The remaining continuations form chains since source indices
increase. Summing over $2b$ vertices proves the bound.

Discard the steps with $ti=i$, at most $a$ of them. Each run
containing such a step consists entirely of fixed points. Split
any remaining run whose source and target overlap. It moves along
one list by a constant nonzero signed shift $d$. If the run has
length at least $H|d|$, starting at its appropriate end gives
$H$ successive distinct sites in a single row, all expanding to
the same nonempty tag word. Their expansion is a consecutive
factor of at most one lap of the original cyclic row, which is
excluded. Hence splitting into pieces of length at most $|d|$
gives at most $H$ pieces, each with disjoint ends. There are
at most $p=6Hb$ pieces overall.

## Simultaneous substitutions

Cut each list at all source and target interval boundaries of
the pieces, yielding at most $b+4p$ cells. Split the pieces once
at the cell boundaries encountered on either side. Each interior
cut can subdivide at most one source and one target piece, since
$t$ is a permutation. There are at most $9p$ resulting subinterval
pairs. The two sides of any pair are in different cells.

Independently colour every cell red or blue with equal probability.
Select the pairs going from red to blue. Their sites are disjoint
across all pairs. Some colouring selects total source length at
least $(l-a)/4$ by expectation. Perform the product substitution
once for each selected pair, even permitting a singleton pair.
After each substitution the remaining selected intervals stay
consecutive, and their $t$ steps stay intact. Old surviving lists
are clipped at the substitutions. Each new $E$ list represents
the concatenation of the two old expansions, so the tag invariant
persists. The active rows remain nonempty and each active row
expands cyclically to its original word.

With $r\le54Hb$ substitutions the new active length is at most
$3l/4+a/4$, the new list count is at most $b+3r$, and there are
$5r$ new inactive sites. Take $K=1+162H$. After $R$ rounds the
total site count is bounded by
$$
      M+a+2 K^R g+(3/4)^R s .
$$
For $s>0$ take $R=\lfloor\log_{4K/3}(s/g)\rfloor$. This proves
(1) with $\delta=\log(4/3)/\log(4K/3)$. If $s=0$ do nothing.

## Application to matchings

In the [free matching construction](a-free-matching-and-simultaneous-word-insertions-in-the-flag-mother.md)
keep all $37n$ old sites, using one tag per nonempty old gap.
There are $n$ active rows, so if the noncrossing and normal
generation tests hold and the gap words meet the power condition,
the shortened pair costs
$$
       O_H\big(n+n^\delta s^{1-\delta}\big)
$$
sites. The first returns on the kept sites give the cut pair.
Mark the private sites too, so the original matching is recovered
up to $2n$ rotations. If $F_n$ numerical matchings have such a
construction with at most $L$ final sites then
$$
          F_n\le96n\sum_{j\le L}3^j S_{30j}.
$$

In particular for $\exp(\Omega(n\log n))$ such matchings it now
suffices to attain **$s=O(n\log n)$** in a linear number of
gaps, under the power condition. Even
$s=O(n(\log n)^{1+\eta})$ suffices for $0\le\eta<\delta/(1-\delta)$.
For $s=O(n\log n)$ one can let $H$ vary with $n$ provided
$\log H=o(\log\log n)$, by taking $R$ tending to infinity with
$K^R=o(\log n)$. These are conditional criteria. The shortening
theorem supplies no count of matchings admitting those words.

[Permutation checks](verify_shortening_positive_words.py)
