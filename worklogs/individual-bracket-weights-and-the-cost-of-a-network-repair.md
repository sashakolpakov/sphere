# Auxiliary weights for a repair of the paired loops

The [paired-loop construction](paired-loops-saturate-the-internal-circuit-test.md)
satisfies the internal circuit test for any assignment. Here are two
further necessary conditions for an actual connected plane repair
with full binary rank. They concern the weights of the two loops
of each bracket **separately**.

Use $A=Md$ for the original number of program transitions. Write
$G$ for the old wiring multigraph on the $M$ switch poles, omitting
all $M$ output links to the program poles. These omitted links
are bridges. Each remaining edge is uniquely indexed by the
ordinary input port it feeds, including a wire from a star.
Let $s$ be the number of components of $G$, keeping isolated
vertices. Put
$$
      h=\dim Z(G)=A-M+s,\qquad g=h+A ,
$$
where $Z(G)$ denotes the binary cycle space. By the paired-loop
calculation, $g$ is the genus sum after inserting the brackets.
Write $q$ for the number of **old** internal circuits. The new
$2A$ bracket circuits are additional.

Take a repair as in the
[signed matching model](routing-permutations-and-auxiliary-rank-in-the-signed-matching-model.md#splitting-a-matched-pair-into-a-tree-and-adding-auxiliary-pairs).
It may have arbitrary binary identification trees. Write $a$ for
the number of auxiliary registrations, $L$ for their total number
of occurrences, and
$$
                           \eta=a-g
$$
for the excess over the genus bound. This includes any rank $k$
used by pure auxiliary rows, since $a-k\ge g$. All results below
use only the full-rank consequence of a pass. In the notation of
the signed matching model it suffices that the pure and corrected
internal weights together have rank $a$.

* For $\eta=0$ and $q=0$, twice $L$ is at least the minimum total
  length of a binary cycle basis of $G$. For arbitrary $q$ one
  obtains $h-q$ independent cycles. With excess $\eta$ there is
  still a bound using the girth and the growth of neighbourhoods.
* Let $B$ count program-side links of the binary identification
  trees whose realizations traverse an auxiliary pair. Let $F$
  count program-side bracket links whose realizations traverse
  at least two auxiliary pairs, counting repetitions. The sum
  $H$ of the chord genera of the **original** programs in the
  induced orders satisfies
  $$
                  H\le \eta+q+3B+F .                            \tag{1}
  $$
  In particular if $\eta=q=B=F=0$ every original program
  transition pairing is noncrossing.

## Reading the individual brackets

For a link after auxiliary smoothing, count its traversals of each
auxiliary pair modulo two to get a vector of length $a$. Binary
tree contraction comes after this step. For each ordinary port
$u$ there is a switch-side bracket loop enclosing $u$ and a
program-side bracket loop enclosing its corresponding port.
On either side lift this loop before tree contraction by adding
the unique tree path between the two ends of its link. Let
$w^O_u,w^I_u\in\mathbb F_2^a$ be the respective sums of the link
vectors, including the paths. In particular the corrected row
weight of the bracket circuit is $w^O_u+w^I_u$, before any
reduction by pure auxiliary rows.

There is a cost bound even if the same binary tree is used
repeatedly. With $|w|$ the Hamming weight,
$$
                    \sum_u (|w^O_u|+|w^I_u|)\le 2L .             \tag{2}
$$
Indeed each tree link separates the remaining ports of its tree
into two cyclic intervals in the final rotation. To check this,
contract all other edges of the tree first. Contraction of the
last edge concatenates the two remaining lists. A bracket's
lift uses this edge only if its ends are separated by the cut.
Each bracket occupies a consecutive triple $u^-,u,u^+$, and the
triples are disjoint. At most two brackets can be separated.
The bracket links themselves are used only once. All smoothed
links have disjoint sets of auxiliary occurrences, proving (2).

## A subspace detected by the auxiliary pairs

Let $U_O=Z(G)$ and $U_I=\mathbb F_2^A$ on the old program edges.
As in the paired-loop calculation let $L_O,L_I$ record the values
on the $2A$ old ordinary ports, with the two lists indexed using
the registration. Both are injective. There is a subspace
$K\subseteq\mathbb F_2^a$ of dimension $g$ such that the map
$$
   K\longrightarrow \mathbb F_2^{2A}\oplus\mathbb F_2^{2A},
   \qquad z\longmapsto
       \big((w^O_u z)_u,(w^I_u z)_u\big)                          \tag{3}
$$
takes values in $L_O U_O\oplus L_I U_I$ with rank at least $g-q$.
Here the weights are rows and $z$ is a column. In particular the
two entries on the two ends of each old program edge agree on $K$.
For $q=0$ all pairs of cycle vectors on the two sides occur.

To prove this, work in the nonsingular binary space $V$ of
dimension $2a$ from the
[auxiliary cycle replacement](routing-permutations-and-auxiliary-rank-in-the-signed-matching-model.md#why-auxiliary-only-rank-limits-the-induced-genus).
Let $U$ be the image of the cycle space after the auxiliary cycle
edges are deleted, $R$ the radical of its restricted form, and
$\lambda:U\to\mathbb F_2^a$ the row of pairings with the $a$
auxiliary cycles. Thus $\lambda$ gives the link weights of lifted
cycles. The rank of the restricted form is $2g$, so
$\dim R\le a-g$. In $U/R$ the lifted internal circuits span the
space $D$ of the [internal circuit test](internal-circuit-pairings-and-visible-program-transitions.md).
Pure auxiliary circuits map to zero there.

Let $T\subseteq U$ be the span of the pure circuits and all lifted
internal circuits, including the old ones. The corrected weight
calculation gives $\lambda(T)=\mathbb F_2^a$ by hypothesis. Since
$\dim D=g$,
$$
               a\le\dim T\le g+\dim R\le a.
$$
Hence $\dim R=\eta$, $R\subseteq T$, and $\lambda$ restricted to
$T$ is an isomorphism. Take $K$ to be the annihilator of
$\lambda(R)$. Every $z\in K$ now gives a well-defined functional
$x\mapsto\lambda(x)z$ on $U/R$. Its restrictions to $D=T/R$
give the entire dual of $D$ as $z$ varies. In particular their
restrictions to the subspace generated by the new bracket circuits
give rank $g-q$, by the dimension calculation in the paired-loop
note. Those restrictions read the **sums** of the two entries
per port of (3), proving the rank lower bound.

Finally each functional on the nonsingular $U/R$ is pairing with
a vector there. The paired-loop matrix on each side has blocks
$\left(\begin{smallmatrix}J_S&L_S^\top\\L_S&0\end{smallmatrix}\right)$
for $S=O,I$. Pairing against each individual bracket reads
$L_S$ applied to the old-edge part of this vector. This proves
the image assertion of (3). For positive $q$ the bracket sums
alone need not detect all $g$ directions.

## The wiring cost with excess auxiliary pairs

For each auxiliary index $j$ make a vector $v_j$ on $E(G)$ by
taking entry $j$ of $w^O_u$ at each old ordinary **input** port
$u$. This one coordinate per edge gives
$$
    \sum_j |v_j|\le 2L,\qquad
    \dim\operatorname{span}\{\partial v_j\}\le\eta,\qquad
    \dim\big(Z(G)\cap\operatorname{span}\{v_j\}\big)\ge h-q .      \tag{4}
$$
Here $\partial$ is the binary vertex-edge incidence map.
Indeed (3) projects to a subspace of $Z(G)$ of dimension at least
$g-q-A=h-q$ on the wiring side. Thus the map
$z\mapsto\partial\sum_j z_j v_j$ vanishes on $K$, proving the
middle inequality.

For $\eta=0$ the $v_j$ themselves are cycles. Pick $h-q$
independent ones. If $\gamma$ is the girth of $G$ (loops and
digons allowed), this gives $2L\ge\gamma(h-q)$ when $h>0$.
For $q=0$ the selected cycles are a full basis, giving the
minimum total basis length bound.

For arbitrary $\eta$, take any positive integer $t<\gamma$.
There exists a vertex set $X$ with $|X|\le 2t\eta$ such that
$$
            h-q \le
             \frac{2L}{t+1}
             + |E(G[N_{\lfloor t/2\rfloor}(X)])| .                \tag{5}
$$
Here $N_j(X)$ contains the vertices at distance at most $j$ from
$X$. To see this, call columns of weight at most $t$ short.
Choose a basis of their boundary span among their boundaries.
The union $X$ of the supports of the basis vectors has at most
$2t\eta$ vertices and contains the boundary of every short
column. Each short support is a forest by girth. Every edge of a
nonempty component lies on a path between two leaves. Both
leaves are in $X$ since they have odd degree. The length of the
path is at most $t$, so both endpoints of the edge lie in the
stated neighbourhood. This bounds the rank contributed by short
columns. At most $2L/(t+1)$ long columns remain.

For example, if $h-q=\Omega(A)$ and some $t\to\infty$ below the
girth gives $o(A)$ induced edges for every set of the indicated
size, (5) rules out $L=O(A)$. A sufficient numerical condition
for the neighbourhood estimate at maximum degree $\Delta\ge2$
is $t\eta\,\Delta^{1+\lfloor t/2\rfloor}=o(A)$, by counting
walks. The conclusion is conditional on the wiring and excess.

## Reading the old programs from short bracket links

We prove (1) without any girth condition. On $K$ take a basis
of the span of the wiring entries in (3) from among those entries,
of size $h'\le h$. Extend it by $r'$ program entries to a basis
of the entire row span. Each selected program entry represents
one old program edge, because both ports of that edge give the
same functional on $K$. In particular
$$
            h'+r'\ge g-q,\qquad r'\ge A-q .
$$
All $r'$ selected program functionals are nonzero and distinct
modulo the span of the wiring functionals.

Temporarily discard selected edges if either of their two
program-side brackets has a link with at least two auxiliary
passages or its lift uses a tree link with an auxiliary passage.
At most $F+2B$ edges are discarded by the two-interval argument
in (2). For a remaining edge, each bracket must have exactly
one auxiliary passage because its functional on $K$ is nonzero.
The two weights are therefore coordinate vectors. They may be
different coordinates restricting to the same functional.

Among the remaining selected edges suppose the two coordinates
for one edge differ. Their sum belongs to the space of rows on
the $a$ auxiliary indices whose restriction to $K$ is zero. Its
dimension is $a-g=\eta$. The coordinate differences for these
split edges have disjoint supports since distinct selected edges
give distinct functionals. Consequently there are at most
$\eta$ split edges.

Each surviving old edge thus has the same unique auxiliary
index in both its brackets. Different surviving edges have
different indices. There are at most
$$
                    q+F+2B+\eta                                 \tag{6}
$$
old edges outside this selection.

To bound the genus of the selected chord pairings, work first
in the original plane graph before auxiliary smoothing. Keep the
program-side forest links with no auxiliary passage. For each
of its $B$ missing links add an edge in the two designated
end slots, deleting unused incidences there. Keep also the two
fixed links from the ends of each selected bracket to its
auxiliary poles. These are present because the bracket link
uses exactly one auxiliary passage. All these port sets are
disjoint. Deleting edges cannot raise genus, and each of the $B$
new edges raises the genus sum by at most one, by the face cycle
count. Contract the program-side forest. The induced cyclic
orders are the restrictions of the final program orders, since
the added links used the prescribed slots.

For a selected program edge choose one of the two poles of
its auxiliary index. Exactly one end of each of its two brackets
has a fixed link to that pole. Retain these two links for this
edge, independently for all selected edges since their indices
are distinct. Suppress the resulting degree-two auxiliary poles.
The links now give chords pairing the selected old ports in
their original order. Indeed choosing either bracket end in
place of its enclosed port preserves the cyclic order of the
disjoint triples. These chord maps have total genus at most $B$.
Restoring an omitted chord raises genus by at most one. With
(6) this proves (1),
$$
                         H\le \eta+q+3B+F .
$$

For fixed wiring and switch orders prescribed or having jointly
at most $\exp(O(A))$ choices, the [chord count and terminal
decoder](routing-permutations-and-auxiliary-rank-in-the-signed-matching-model.md#consequences-for-program-counts)
therefore bound the number of distinct passing assignments with
$\eta+q+3B+F\le R_0$ by
$$
                         \exp O(A+R_0\log(2d)).
$$
This charges the original transitions, since the bracket
transitions are fixed and leave the terminal map unchanged.
In particular many extra traversals elsewhere in the repair do
not help if the excess, the old internal count and the two
program-side exceptions remain small.
