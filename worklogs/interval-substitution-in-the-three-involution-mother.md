# Interval substitution in the three-involution mother

Fix $r,s$ on the alternating $2k$-cycle in
$\Gamma=C_2*C_2*C_2=\langle r,s,a\mid r^2=s^2=a^2=1\rangle$.
Let $M_k$ count the bipartite matchings $a$ for which the based first returns
of $ra,sa,rsa$ normally generate a dart stabilizer. In the even subgroup use
$L=\pi$, $M=\pi^{-1}t$ with $t=(0,\ldots,k-1)$, so $LM=t$. The test is
triviality after the $L,M,[L,M]$ returns in the free two-letter action.
The [fixed polygon transfer](four-return-families-on-one-fixed-dihedral-polygon.md)
gives $M_k\le96k S_{4k}$ and $S_N\le\sum_{12N\le k\le41N}M_k$.

Call $L$ **atomic** if no nonempty proper circular interval is a union of
its cycles. Let $U_k$ count atomic $L$ that pass after inserting an optional
$L$-fixed site into each gap of $t$. Count each original $L$ only once.

* The limit $\lim M_k^{1/k}$ exists, possibly infinite, and exceeds $4.03$.
* It is infinite if and only if $\limsup U_k^{1/k}$ is infinite.
* There is an exact test for $U_k$ by deleting edges in a bipartite graph.
  The required number of deletions is fixed by three orbit counts.

Failed actions can contribute to a passing one. For example the zero-based
image list $(3,2,0,1)$ fails. Prepending a singleton gives $(0,4,3,1,2)$,
which passes. Four types of rooted interval suffice inside every passing
action, including the type of this failed input.

## Two rotations and one free group

The argument works with any transitive pair until the interval decomposition.
Form the incidence graph $J$ with edges $f_i$ directed from the $L$-cycle
of $i$ to its $M$-cycle. The first two return families give exactly the
free group of $J$, since each single-letter cycle can be replaced by a star.
Write $x=c(L), y=c(M)$ and $d=k-x-y+1$, the rank of this group.

Form a bipartite graph $A$ with two copies of the $L$-cycles. Edge $i$ goes
from the left copy at $i$ to the right copy at $Mi$ and reads
$f_i f_{Mi}^{-1}$ in $J$. The rotations on edge names are
$L,Q=M^{-1}L^{-1}M$. At the right endpoint turn by $Q$ and go backwards,
then turn by $L$ at the left endpoint. The face permutation is
$K=LQ$. These walks read the returns of $M,L^{-1},M^{-1},L$ in chronological
order. Their word is conjugate to the inverse of the usual commutator.
The inverse walks give the second graph $A'$ by replacing $(L,M)$ with
$(M^{-1},L^{-1})$, since its face permutation is $K^{-1}$. Thus the two
graphs have exactly the same face indices, the $K$-cycles. Put
$$
 a_0=o(L,M^{-1}LM),\qquad b_0=o(M,LML^{-1}),\qquad j=c(K),
$$
where $o$ counts orbits of the generated subgroup.

Here are the elementary rotation facts used below. For a graph with $e$
edges, $v$ vertices and $c$ components, the face chains span a space of
dimension $j-c$ over $\mathbb Q$. Their matrix is a signed incidence matrix
of the graph on faces joining opposite readings of each edge. This latter
graph is connected on each component by the two rotations. Isolated
vertices, when allowed, have one empty face. Thus
$j\le e-v+2c$. Call equality planar. The deficit is even by the signs of
the two permutations. At equality, all closed walks are normally generated
by the face words, with any one face omitted per component. Indeed kill
a spanning forest. The graph on faces using only the remaining edges is
still connected on each component, since a sum of faces supported on a
forest is a zero chain. It is now a tree there. Successive leaf faces
eliminate the corresponding letters, leaving the omitted face at the root.
An edge has the same face on both sides exactly when it is a bridge at
equality, by the cycle space statement.

If the action passes, both rotations are planar. In fact the face words
in $J$ have at least $a_0+b_0-1$ independent linear dependencies. Sum
the faces on each component of either graph with its common orientation.
The two spaces of component constants intersect only in constants by
transitivity of $L,M$. Hence
$$
 k-x-y+a_0+b_0=d+a_0+b_0-1\le j
 \le\min(k-2x+2a_0,k-2y+2b_0).
$$
The left side is the average of the two upper bounds. Thus there is
equality throughout, and the listed dependencies exhaust all dependencies.
Only rational rank was needed for this necessity. The eliminations at
equality are valid in the full free group.

## An exact rule for exchanging two arrows

Choose a gap after site $i$, hence the arrow $i\mapsto Mi$.
In the face readings cut between $f_i$ and $f_{Mi}^{-1}$ and also at
the reverse occurrence. The cut is at the $M$-vertex of $i$ in $J$.
The two face indices are those of $i$ and $Li$ under $K$, since the
reverse use starts at $Q^{-1}i$ and $KQ^{-1}i=Li$.

Classify the rooted action as follows.

* **B** passes and has the same face at both cuts.
* **R** passes and has distinct faces in different components of $A'$.
* **E** passes and has distinct faces in the same component of $A'$.
* **X** fails, has the same face at both cuts, and passes when that
  face word is replaced by the two separate words between cuts.
* **D** covers everything else.

For B the chosen edge is a bridge of $A$. Even before imposing the
affected face, both words between cuts are consequences of the unaffected
faces. Each is a closed walk on one side of the bridge, with a possible
change of base path along half the edge. For R the two affected relators
are also redundant, now by omitting one face in each of two components
of $A'$. For E their removal leaves precisely one rational dimension.
Indeed in every linear dependence the two coefficients coincide,
since the faces share a component on each side. Some dependence has
both coefficients one. Thus deleting both lowers the rank by one.

Take disjoint actions with chosen gaps $i,h$. Keep $L$ and replace $M$
by $M(i\ h)$. When both clocks are full this joins their two lists
end to end starting just after the chosen gaps. The exact acceptance
table is

| | B | R | E | X | D |
|---|---:|---:|---:|---:|---:|
| B | 1 | 1 | 0 | 1 | 0 |
| R | 1 | 1 | 1 | 0 | 0 |
| E | 0 | 1 | 0 | 0 | 0 |
| X | 1 | 0 | 0 | 0 | 0 |
| D | 0 | 0 | 0 | 0 | 0 |

Indeed $J$ becomes the union at just the two identified $M$-vertices,
so its group is the free product. Reconnect the two forward cuts
crosswise and the two reverse cuts crosswise. Two distinct-face inputs
give two mixed words, each joining one old word from each input.
One same-face and one distinct-face input give a single word alternating
the two pieces from each. Two same-face inputs give two words pairing
the separate pieces across the inputs. These rules also follow by
multiplying $K$ on the right by $(i\ h)$ and on the left by $(Li\ Lh)$.

For passing inputs B and R the unaffected relations kill their entire
factor. Thus B with B and R with any passing input work. For B with E
the one mixed word contributes zero in rational abelianization, since
the two E words have opposite classes after the unaffected relations.
For E with E the two mixed words are likewise opposite and cannot kill
two dimensions. This proves the passing subtable.

Projecting to either free factor forces its old test to pass unless
both inputs have the same-face pattern. Even then a failing input must
pass the split test defining X. Such an input has positive rotation
deficit in $A$, since at equality the bridge argument already makes
the two split words consequences of the unaffected words. Two X inputs
are impossible. Their summed deficits are at least four, the face count
is unchanged in total and the component count drops by at most one
when the two edges exchange right endpoints. The new deficit is at
least two. With B the two mixed relations impose precisely the two split
words of the other input. This proves the full table.

## Finite substitutions and the growth test

The four useful rows, and the zero row, are distinguished by testing
against the following actual permutations, given by their image lists
with the gap after the last site.
$$
 B=(0),\quad R=(1,0),\quad E=(2,4,0,1,3),\quad
 X=(3,2,0,1),\quad D=(2,0,1).
$$
For example the second and third have distinct faces, and the two
indices belong to different $A'$ components only in the second.
The [short verifier](verify_polygon_interval_substitution.py) checks
the whole table on these representatives using the original three
return families. The singleton has type B and the transposition has
type R directly. The five-site probe passes but fails with B, identifying
E. The four-site probe fails but passes with B, identifying X. The
three-site probe fails both on its own and with B.

Inside a larger permutation any invariant interval can be replaced by
another record of the same type without changing success. Cutting the
interval out and closing both lists gives exactly the arrow exchange
above in reverse. This works in every external test too, so all
substitutions preserve the type of the whole rooted record if they
avoid its root gap. The empty interval is equivalent to R. In particular
E can be weakened to R and X to B while preserving any existing success,
by inclusion of the sets of accepting partners.

There is a unique rooted decomposition into atomic permutations with
one child interval, possibly empty, after each site. Take the maximal
invariant intervals among the linear positions excluding site zero.
They are disjoint because overlapping intervals have invariant union.
Remove them. The remaining rooted permutation is atomic, since a proper
invariant circular interval or its complement would give a larger
invariant interval avoiding zero on re-inserting the gaps. Conversely
in any such decomposition, a larger invariant interval avoiding zero
and meeting the root atom would project to a proper nonempty invariant
interval in it. This also proves unique parsing recursively.

In a passing record every atom belongs to the stock $U$. Indeed consider
the circular gaps of that atom, including the outside list in the final
gap for an internal atom. Each gap is a union of whole cycles. No D is
possible, so each can be weakened to a singleton or the empty list while
keeping success. A rooted ordered tree with $k$ total atom sites has
$k+1$ vertices if empty children are included. Thus $U_h\le C^h$ for all
$h$ implies $M_k\le4^k C^k$ by the plane tree bound. Conversely
$$
                   U_k\le 2^{2k}\sum_{k\le n\le 2k} M_n,
$$
by remembering which positions to delete, keeping site zero original.
This proves the asserted equivalence. It also gives a finite system
for any bounded atomic stock. For each atom substitute the test
representatives in its gaps to obtain its type as a function of the
ordered child types. Accumulate one monomial per choice of useful child
types, with weight $z$ per atom site and a factor of the corresponding
series per child. Discard D and add the empty term to R. The accepted
series is the sum for B, R and E.

## Exactly how many edges must be cut

For $U_k$ one can work entirely on the original $k$ sites. Choose a
spanning subgraph $H$ of $A$ with the same components. Keep the induced
rotations. A witness is exactly such a choice satisfying the three tests

1. $H$ is planar in the rotation equality above.
2. $H$ has $2x-a_0+d$ edges.
3. The labels of its closed walks normally generate the free group of $J$.
   One may use just one fundamental cycle basis from a spanning forest of
   $H$ with paths to the base of $J$.

Indeed insert an $L$-fixed site after $i$ on the clock. This subdivides
the $M$-arrow at $i$. In $J$ it adds a leaf, and in $A$ replaces edge $i$
by two terminal edges at its two old ends. Thus the rotations are planar
exactly when those left after deleting the chosen edges are planar.
The terminal edges do not occur in reduced closed walks. At equality
the new group is exactly the quotient by the retained closed walks.
This proves sufficiency and the necessity of tests 1 and 3, initially
allowing a disconnected restriction. Restore deleted edges between
distinct components until all original components are connected. Each
restored edge is a bridge on insertion. The rotation stays planar and
the group stays trivial.

Write $l$ for the remaining number of deleted edges. The augmented
rotation has $k+l$ edges, $2(x+l)$ vertices and $a_0$ components. Its
cycle rank is $k-l-2x+a_0$. The rank of $J$ stays $d$. By the equality
of the two rotation bounds, the excess of the first rank over $d$ is
the number of augmented $A'$ components minus one. If positive, there
exists a site $i$ with $i$ and $Li$ in distinct augmented $A'$ components.
Otherwise $L$ as well as $M$ would preserve each component. Such a
site is of type R and its edge is a nonbridge, hence an uncut original
edge. Inserting a singleton there preserves success by the table. This
lowers the excess by one. Iteration gives test 2 and the exact number
$$
                      l=y-x+a_0-1.
$$
A negative value rules out success. A witness deletes at most one arrow
from each $M$-cycle. Indeed on rational cycle spaces the full map
$A\to J$ has kernel of dimension $l$, since its restriction to $H$ is
an isomorphism. Restricting that kernel to the deleted coordinates is
injective and hence onto. But every kernel vector is constant on each
$M$-cycle, by the edge labels $f_i-f_{Mi}$. Two deletions on one
cycle would contradict surjectivity. In particular the deleted edges
are a coordinate basis for the kernel and can be tested by minors
before checking the nonabelian words.

One may check the group condition with shorter words. Use one vertex
per component of $A$ and one directed letter per $L$-cycle, from the
component of its left copy to the component of its right copy. Kill a
spanning tree. Impose only the words of the **uncut** $M$-cycles, each
listing in order the $L$-letters at its sites. Indeed by the
[directed word reduction](pure-triple-origamis-encode-sphere-triangulations.md#the-directed-polygon-interpretation)
on the augmented planar rotation this gives the correct group before
discarding the cut words if one includes a private new letter at each
cut. The components are unchanged, as required in the witness. Every
private letter is on a unique word, with only one such letter there,
so eliminate that word and letter. The group test therefore depends
only on which $M$-cycles were cut. The positions on those cycles still
matter for the rotation and connectivity tests.

## A certified growth rate

Enclose a passing record in the first gap of a forward three-cycle,
leaving the next two gaps empty. The result has type R. By substitution
it suffices to check the representatives B, R and E, as in the verifier.
Concatenating this interval with an arbitrary passing second list gives
$M_{p+q+3}\ge M_p M_q$ with a unique reading at the prescribed sizes.
Set $M_0=1$. Iterating with one fixed $p$ and an arbitrary remainder
below $p+3$ proves
$$
                 \lim M_k^{1/k}=\sup_{p\ge1} M_p^{1/(p+3)}.
$$

Use the following unambiguous subset of the interval grammar. Let $r,b$
be its series of types R and B respectively, with the empty term in $r$.
In a root atom call the last gap its tail. First consider the atom with
the tail empty. Allow the following choices.

* A forward cycle of any length $h\ge1$ with $h-1$ internal children
  from $r+b$ has type B if all internal children are B and R otherwise.
  Replace each B by a singleton and R by nothing. The original $A$ has
  two vertices and $h$ parallel edges, and an inserted singleton cuts
  one of them. The remaining tail edge is a bridge exactly when it
  stands alone. The incidence graph $J$ is a tree, so in the other
  case E is impossible. The rotations stay planar throughout.
* Use one of the eight distinct six-site atoms in the verifier, with
  all five internal children from $r$. Each is of type R by the probes.
* Use the four-site X representative with its three internal children
  from $r$, requiring its tail to have type B. The resulting type is B.

For the first two choices allow either tail. Concatenation with R
preserves type. B followed by B gives B, and X followed by B gives B,
as one sees by the representative probes. Thus, with $z$ marking sites,
$$
 H=\frac{z}{1-zb},\qquad P=\frac{z}{1-z(r+b)}+8z^6r^5,
 \qquad r=1+(P-H)r,\qquad b=Hr+(P+z^4r^3)b.
$$
Here $H$ is the first choice when all internal children are B.
The recurrence has nonnegative coefficients, including $P-H$ by the
geometric expansions. At $z=100/403$ start at $(1,0)$ and round down
both updated coordinates to multiples of $10^{-10}$ each time.
The verifier obtains $z(r+b)>1$ after 112 steps. Even the unrounded
finite iterate strictly exceeds the threshold, so by continuity
the series diverges already at a smaller positive $z$. This proves
the claimed strict lower bound. The fixed finite collection of extra
atoms gives a finite exponential improvement. An unbounded rate would
follow from superexponential growth of the atomic witness stock $U_k$.
