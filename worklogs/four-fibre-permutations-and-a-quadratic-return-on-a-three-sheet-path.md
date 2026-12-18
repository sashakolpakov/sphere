# Four fibre permutations and one quadratic return on a three-sheet path

The [four-cube sphere transfer](origami-sphere-lifts-on-one-four-cube-base.md) gives a small imprimitive model with **arbitrary** fibre permutations. On $m$ names take $P,A,B,Q$ generating a transitive group. Make their oriented Schreier graph and fill every first return of each of the four individual generators. Fill also every first return of the single word
\[
                 R=A^{-1}PBP^{-1}Q^{-1}AQB^{-1},                 \tag{1}
\]
reading from left to right. Triviality of this group is sufficient and necessary for the construction to give an $S^3$ triangulation, of size $72m$. Up to $1728$ simultaneous-conjugacy classes of quadruples can give the same unmarked triangulation. There is no additional required cycle equality for (1). Extra return relations are allowed.

## The block action and its inverse

Take the free group $F(a,b)$ on the three blocks $0,1,2$ with $a=(0\,1)$ and $b=(1\,2)$. Gauge the forward steps along $0\xrightarrow{a}1\xrightarrow{b}2$ to the identity on the fibre. The remaining forward voltages are $P$ on $1\xrightarrow{a}0$, $A$ on the $a$ loop at 2, $B$ on the $b$ loop at 0, and $Q$ on $2\xrightarrow{b}1$. They constitute a free basis of the block stabilizer, by collapsing the two tree steps. Every assignment is allowed. The lifted action is transitive precisely when the four permutations act transitively on the fibre. First returns of $a,b$ in the induced action become precisely the first returns of the four basis letters, including all access conjugates. The block commutator $aba^{-1}b^{-1}$ has one cycle. Walking its three copies from block zero and discarding the tree steps gives (1). Taking first returns on the fibre gives its entire family of lifted commutator returns. This proves the group identification directly in Schreier coordinates.

Given the induced uncoloured-by-block action up to conjugacy, the images of one source site under a projection to the fixed three-sheet quotient give at most three projection choices: both labelled generators propagate the map everywhere. For each such projection, gauging along the displayed tree identifies all three fibres uniquely up to their one simultaneous renaming. Multiply 3 by the 576 bound of the four-cube transfer. In particular, for a fixed $A,B$ with centralizer of size at most $m$, a stock of $H$ numerical $P,Q$ that pass gives $S_{72m}\ge H/(1728m)$.

## Switching extra matchings on a distinguished transitive path

Take odd $m$, with $A(x)=-x$ and $B(x)=1-x$ on $\mathbb Z/m$. Their transpositions form a single path with $m-1$ edges because $BA$ is a full cycle. After killing the four sets of individual generator returns, this path can be contracted. If $P,Q$ are matchings with $j_P,j_Q$ edges, the group before imposing (1) is consequently free of rank $k=j_P+j_Q$, on one letter per edge, even when the supports of the two matchings overlap. In fact $A,B$ have trivial simultaneous centralizer for odd $m$: it commutes with the full translation and fixes the unique fixed point of $A$.

There is an exact $4k$-position test for the remaining group. Orient each of the added edges. For each endpoint $u$, write the signed edge name, positive at its tail and negative at its head, in each of its two slots in the following table. Slots are sorted by the cyclic order of $x$ in increments of two starting at zero, breaking ties by their order down the table.

| slot | value of $x$ for endpoint $u$ |
|---|---|
| $P^+$ | $-u$ |
| $P^-$ | $u-1$ |
| $Q^-$ | $u-1$ |
| $Q^+$ | $-1-u$ |

Let $L$ be this full circular order and $D$ exchange the two ends of each edge in each of its slots. Read a cyclic word of signed edge names on every cycle of $LD$, using $D$ first. The triangulation is a sphere precisely when these words normally generate $F_k$. For $k=0$ the criterion gives the trivial group directly. For $k>0$ the necessary rank test is $c(LD)\ge k+1$: the sum of all row vectors is zero since each sign occurs twice per edge.

Indeed when $P=Q=1$ the start $x$ of (1) sees $P^+,P^-,Q^-,Q^+$ at the respective coordinates $-x,1+x,1+x,-1-x$, then moves to $x+2$. Inserting a transposition exchanges the continuations at its two endpoint slots. After that exchange one follows the old clock to the next marked slot, hence $LD$. No omitted cycle is possible since the unmodified clock is full. A transposition orbit has its two positive steps inverse after its two-step first return is filled. Consequently starting a negative step at a specified endpoint has the same signed label there as starting a positive step at that endpoint. Contracting the $A,B$ path gives precisely the displayed presentation. Each edge appears four times, independently of $m$.

This leaves a numerical lower-bound target on a fixed path. Distinct normally generating matching pairs count with loss at most 1728, without paying to identify the path or the covering projection. A family with unbounded $\log H/m$ would therefore suffice even if $k/m$ tends to zero.

## Exact symmetry for the positive presentation

The same free-group calculation relates row substitutions to column substitutions in the [positive Nielsen chart](an-exact-commutator-test-for-positive-returns-in-the-nielsen-mother.md). Let $t,v$ be transitive as a pair, with $q$ cycles each on $l$ sites. Suppose their commutator has $l+2-2q$ cycles and the matrix of row occurrences of the $v$-letters has full rational rank. The two positive groups, one reading $t$ on the $v$-letters and the other reading $v$ on the $t$-letters, are isomorphic.

Indeed both are the sheet stabilizer of $F(a,b)$ filled along $a,b,[a,b]$. To see this in the first order, fill all $b$-returns and collapse each $v$ orbit to a vertex. At each such vertex split the incoming $t$-ends and outgoing $t$-ends, with one connecting edge between its two copies. The $t$-arrows themselves now form the bipartite turn graph. A commutator walk alternates a forward and a backward $t$-arrow. At their common head or common tail it changes to the adjacent occurrence at that pole, so its filled returns are exactly the facial circuits given by the forward and reverse pole rotations. The turn graph is connected: component potentials give a character of the row presentation by taking the difference between mate poles. Full rank forces every such difference to vanish, then transitivity connects the components. Euler's formula and the stipulated commutator count give a planar rotation graph. Filling its faces thus leaves a simply connected complex, which can be contracted for computing the fundamental group. Its $q$ connecting edges then supply the free $v$-letters, and the $t$-returns read precisely the corresponding positive row words. The same proof works after interchanging the generators: the commutator is inverted up to cyclic conjugacy, and the rank matrix is transposed. This lets a row substitution qualified by the transposed cyclic orders use the same free-group test. It supplies no unconditional saving on the factorial dispatch.

[Direct permutation and signed word checks](verify_three_sheet_quadratic_matching_switches.py)

### A substitution costing no new names or definition rows

Let an existing cyclic relator $U$ occur as a proper consecutive factor in another row. Fix a cyclic origin on the pivot $U$. Require that at each pivot occurrence the corresponding target occurrence be its immediate $v$-successor, or that all be immediate predecessors. Delete the target factor, taking first returns on the surviving sites. The group stays the same since the pivot is still a relator. The turn rotations remain planar. Indeed keep the pivot's closing edge from the outgoing pole of its last letter to the incoming pole of its first. The external turn into the target's first occurrence and the turn out of its last occurrence are adjacent to the corresponding ends of this closing edge on compatible sides, since the incoming rotation reverses the column order. Route their new joining turn along a parallel copy of the closing edge and remove the other target turns. The new rotations are exactly the first returns. The operation deletes $|U|$ sites, leaves the number of names unchanged and leaves every non-target occurrence in place. It can equally be used after transposition to shorten a column by an entire aligned column. If components separate, each retains its plane rotations; for an initially balanced trivial group the full-rank block incidence matrix gives equally many rows and columns in each component, and their groups are the free factors of the trivial group.

This gives a literal temporal subtraction for consecutive versions whenever one of their entire rows is a common aligned factor. Two versions that only share disjoint prefix and suffix pieces do not in general have such a pivot.
