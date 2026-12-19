# Paired returns of involutions on doubled cubes

Use the [free product $A_4*C_2$ on twelve slots](the-twelve-slot-action-of-the-free-product-a4-c2.md)
with $2k$ packets. On $k$ cubes take the usual regular permutations
$E,F$. For $R=E,F$ take $\widehat R$ equal to $R$ on the plus
copies and $R^{-1}$ on the minus copies. These are again regular
packets, since reversing both generators gives an automorphism of
the presented $A_4$ factor. For an involution $\sigma$ on the $12k$
original slots, allowing fixed slots, take
$$
                 U(i,+)=(\sigma i,-),\qquad U(i,-)=(\sigma i,+).
$$
The question is normal generation by first returns of $eu,fu$.
Group words are in traversal order and permutation products act
rightmost first.

## A smaller graph and its words

Make a graph $S$ on the $k$ packets. Each transposition of $\sigma$
is one unoriented edge, with its two slots specifying the two
incidences. Loops and parallel edges are retained. Write $m$ for
its number of edges and $T$ for the set of fixed slots.

For each $R$ form an auxiliary graph on the $12k$ slots with two
partial matchings. Red is $\sigma$, blue is $R^{-1}\sigma R$, with
fixed points omitted. Its components are alternating cycles, paths
and isolated sites, the last treated as paths of length zero.
Project the steps to $S$ by the following rule.

* A red step $i\to\sigma i$ uses the edge leaving slot $i$.
* A blue step $i\to R^{-1}\sigma R i$ uses the edge leaving slot
  $Ri$.

These are walks because $R$ preserves packets. Each alternating
cycle gives one closed word, including cycles made of two parallel
edges. Let $\Gamma$ be the group of $S$ modulo all these words
for both choices of $R$. Concretely pin a spanning tree to one,
choose an orientation on every remaining edge, and impose each
word, using inverse letters for reversed steps.

A missing red step at $i$ has endpoint label $i\in T$. A missing
blue step there has endpoint label $Ri\in T$. Join the two endpoint
labels of each path to give a graph $D$ on $T$, keeping the paths
for both choices of $R$. For each $R$ every fixed slot occurs twice,
once from each missing colour.

**Projection criterion.** Require $S$ connected. The doubled action
is transitive exactly when $T$ is nonempty or $S$ is nonbipartite.
On transitive actions the tests are as follows.

1. If $T\ne\varnothing$, a pass requires $S$ bipartite. Under this
   condition it passes exactly when $\Gamma=1$ and $D$ is connected.
2. If $T=\varnothing$, let $\epsilon\colon\Gamma\to C_2$ count
   edge traversals modulo two before the tree contraction. It is
   surjective. The full filled stabilizer is $\ker\epsilon$.
   Thus a pass is equivalent to $\Gamma\cong C_2$.

In particular a fixed-free involution only needs one projected word
for each **pair** of first returns. The test distinguishes a quotient
of order two from a quotient with a single binary character.

## First returns and the group

Fill the defining powers of the free product and contract each
regular packet as in the
[cube calculation](the-twelve-slot-action-of-the-free-product-a4-c2.md#a-nonabelian-comparison-on-copies-of-a-cube).
The resulting graph has the two copies of each packet. Each edge
of $S$ gives two edges crossing the signs, and every fixed slot
gives one edge joining the copies of its packet. This proves the
connectivity statement by following walks and keeping their parity.

Two successive steps of $U\widehat R$ on the plus copy give
$\sigma R^{-1}\sigma R$, first blue and then red in the auxiliary
graph, using exactly the indicated edge slots. The missing steps
at path ends use fixed edges, reverse the direction of traversal
along the path, and change the sign. It follows that

* a cycle of length $2r$ gives two returns of length $2r$, projecting
  to opposite traversals of its word,
* a path on $s$ sites gives one return of length $2s$, following its
  steps out and back and using its two fixed edges.

Indeed on a cycle the choice of the first colour selects one
direction at a given slot, and on a path the two directions belong
to the same orbit. This also covers isolated sites.

If there is a fixed slot, label every moving edge of the doubled
graph by one in $\mathbb F_2$ and every fixed edge by zero.
Both types of returns have even sum. A pass would make these
labels vertex differences. The two copies of the packet of a
fixed slot must have equal potentials. Along every moving edge
the equality of copy potentials propagates while their common
value changes by one. Thus $S$ must be bipartite.

Given this bipartition, interchange the copies at packets in one
part. Now the moving graph is two copies of $S$ and the fixed edges
are the only edges between them. The cycle words appear once in
each copy, since a cycle traversal starting in either copy stays
there. Each path return follows the same projected path in the two
copies with opposite directions. Mapping the copies identically
to $S$ and killing all fixed edges gives a surjection of the
filled stabilizer onto $\Gamma$. When $\Gamma=1$, normalize on
a tree in each copy. All moving arrows then equal one. Orient
each fixed edge from the first copy to the second. The path returns
equate exactly the labels joined in $D$. Pin one fixed edge to
complete a spanning tree. The remaining group is free of rank
$c(D)-1$, where $c(D)$ denotes the number of components.

With no fixed slots the graph on the copies is the two-sheet
action of walk parity on $S$. Since $S$ is nonbipartite this
character is nonzero, and all projected words have even length.
Before imposing the words the based group upstairs is the kernel
of parity downstairs, by unique lifting of walks. Imposing both
lifts of every word kills exactly the normal closure downstairs
inside this kernel. Indeed an access path to a word may end on
either sheet, giving one of the two lifts, and every lifted
relation projects to such a conjugate. This gives $\ker\epsilon$.

## Binary tests entirely on the projection

In the fixed-slot case all arguments above also work for binary
characters, since the projection is surjective. For a connected
bipartite $S$ the binary test therefore requires and suffices that
$\Gamma$ have no binary character and $D$ be connected.

In the fixed-free transitive case the binary test is equivalent to
$$
 \dim_{\mathbb F_2}\operatorname{Hom}(\Gamma,\mathbb F_2)=1,
 \qquad
 \epsilon\ \text{has no lift to }\mathbb Z/4.                     \tag{1}
$$
Here a lift reduces to $\epsilon$ modulo two. To prove this,
write $H=\ker\epsilon$ and choose an odd $t\in\Gamma$. Any
additional binary character restricts nontrivially to $H$.
A lift also gives a nontrivial character there by dividing by
two, since $t^2$ has value two in the lift. Conversely if
$\operatorname{Hom}(H,\mathbb F_2)$ is nonzero it contains a
nonzero character $\chi$ fixed under conjugation by $t$. The
induced operator squares to the identity, so either a character
is fixed or its sum with the translate is nonzero and fixed.
If $\chi(t^2)=0$, extend it by assigning zero to $t$. Otherwise
extend $2\chi$ to $\mathbb Z/4$ by assigning one to $t$.
Both extensions preserve multiplication by the conjugation
invariance and the prescribed square, using the two cosets $H,Ht$.

For the calculation keep **all** $m$ edges oriented. Assign
$1+2b_e$ to edge $e$, with $b_e\in\mathbb F_2$. If a word has
signed edge sum $s$ when each forward edge has label one, its
lift equation is
$$
                          \sum_{e\ \mathrm{in\ word}} b_e
                             =s/2\pmod 2 .                        \tag{2}
$$
Count occurrences with multiplicity. This tests all possible lifts.
Indeed, given a lift on the group, choose vertex offsets with parity
equal to the lengths of tree access paths from a fixed root.
Add their endpoint differences to the edge labels obtained by
pinning the tree. Each adjusted edge label is now odd and closed
word values are unchanged.

One further necessary count in the fixed-free case uses the two
graphs with vertices the $R$ cycles and edges the transpositions
of $\sigma$. Together these graphs need at least $k$ bipartite
components. Write $b_R,d_R$ for the counts of bipartite and
nonbipartite components. The corresponding doubled chart has
$2b_R+d_R$ components by parity. Its plane equality on a pass
requires $2k+2b_R+d_R$ projected cycle words, half the number of
returns on $2k$ packets. For each original component these words
have a binary dependency, since each edge occurs once red and
once blue. The combined projected rank is therefore at most
$4k+b_E+b_F$. A connected $S$ has binary cycle rank
$6k-k+1=5k+1$, so (1) needs projected rank $5k$.

[Checks of projected words, transitivity and the two binary tests](verify_paired_cube_returns.py)
