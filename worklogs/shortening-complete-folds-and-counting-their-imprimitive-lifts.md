# Shortening complete folds and counting their imprimitive lifts

Use the [pair test](local-pair-slopes-in-the-cubic-mother.md) for the
flag mother $A_4*_{C_3}S_3$. Permutations compose rightmost first and
words are written in traversal order. On $m$ sites let
$$
 D=T^2,\quad K=ST,\quad k=c(T)>0,\quad q=c(K),\quad
 c(S)+c(D)+c(SD)=m+2 .
$$
Require transitivity of $S,D$ together and even cycles of $T$.
Mark the sites of each $T$ cycle alternately by a free generator
and its inverse. Let $z(i)$ be the signed letter at $i$ and $W_C$
the word along a $K$ cycle $C$. Assume that the
[transport graph](folding-the-transports-in-the-cubic-mother.md)
folds to one vertex on each side. There are no pins.

**Result.** For every such base we have $q\le k+1$. Equality is
necessary and sufficient for some choice of pair exponents to
give trivial group. In the equality case, choose **any** one
based word $W_0$. There is a free basis $B_1,\ldots,B_k$, one
conjugate of each other word in a suitable order, such that
$$
                          W_0=(B_1\cdots B_k)^{-1}.                 \tag{1}
$$
This includes arbitrary even degrees. It strengthens the
[four-cycle criterion](acyclic-crossings-for-four-cycles-in-the-cubic-mother.md).

For $n$ copies of this base, give each of these $k$ generator
types an arbitrary permutation of the copies. Put a full cycle
of the copies on a single $S$ arrow. Before the group test this
gives $(n!)^k$ distinct named actions. The **exact number passing**
when $q=k+1$ is
$$
                      \frac1{kn+1}\binom{(k+1)n}{n}.               \tag{2}
$$
We give a numerical test also for shifts on any number of arrows.

## Two vertices and a change of basis

In the full [signed rotation](deleting-pins-in-the-cubic-mother.md#from-a-rotation-to-cubic-permutations)
the face graph has arrows $w_i\to v_{Ki}$ labelled $z(i)$ and
their inverses. Reindexing the old bipartite edges by $Ti$
gives exactly this graph, with a bijection on labels. Its
loop labels generate the subgroup of even-length words in $F_k$.
Indeed folds preserve the loop subgroup, and the two final
vertices have one arrow in each direction for every signed label.

Let $L$ be the integral matrix of signed counts of the $W_C$.
Over any field the kernel of $L^\top$ is the constant vectors.
In fact membership is exactly the condition for solving
$x_i+x_{Ti}=u_{[i]_K}$ around each even $T$ cycle. These values
satisfy the additive transports. Complete folding makes all $u$
equal. Conversely each generator has total signed sum zero.
Thus $q-1\le k$, and a trivial alternating quotient needs equality.

Suppose $q=k+1$. Apply the
[repeated-face reduction](deleting-pins-in-the-cubic-mother.md#a-reduction-at-a-repeated-face)
whenever the face graph admits a fold identifying two vertices.
We justify its use here with an index-two loop subgroup.

* The splice acts on words by a free group automorphism up to
  cyclic conjugacy. Thus the signed total per letter remains zero
  and the unique binary row dependency still uses every word.
  No word disappears since $q\ge2$. Every generator still occurs
  by full column rank. Different components of the shortened
  graph on signed symbols would have disjoint alphabets by the
  component potential argument in the reduction. Each component
  would give its own row dependency, so the graph stays connected.
* On the face graph the split retains every old loop label,
  using the two new arrows with their common target as a
  path of label one. The subsequent change of labels acts on
  the loop subgroup by conjugation and a free group automorphism.
  Contracting identity edges preserves the image. Therefore
  it still contains a subgroup of index two. It cannot be all
  of $F_k$, since complete folding to one vertex implies row
  independence by the binary circulation argument in the reduction.
* Each splice strictly decreases the number of occurrences.
  At termination merge duplicate arrows, which do not affect
  the vertices or the subgroup. A connected folded graph with
  loop image of index two has exactly two vertices. Indeed map
  each vertex to the coset of a path label from the root. In
  a folded graph closed words can be freely reduced as paths.
  Two reduced paths to the same coset therefore have the same
  endpoint, by cancelling their common suffix and lifting the
  resulting loop. One vertex would give the full group, since
  all letters still occur.

The terminal connected graph on signed symbols has $2k$ vertices
and two faces, hence $2k$ edges. Every letter occurs at least
twice since its signed total is zero. Thus each occurs exactly
once with each sign. Join the two words containing its two
uses by one edge, allowing loops. This graph on the $k+1$ words
is connected since distinct components would give separate
binary dependencies. It has $k$ edges, hence is a tree.

Root at the designated word. Use each generator in the sign in
which it occurs at the parent, calling this letter $x$. Start
its child word at $x^{-1}$ so the child word is $B=x^{-1}U$
with $U$ the ordered list of letters towards its children.
These $B$ form a free basis by the triangular inverse
$x=U B^{-1}$, starting at leaves. Substituting into the root
word gives the product of the inverses of all $B$ exactly once
each. Undo the automorphisms and, if necessary, conjugate the
whole tuple so the root word has the prescribed start. This
proves (1), including $k=1$. In particular the alternating
quotient vanishes. The central transport in the pair test now
dies on choosing $\sum b_i=1+m/2-q$, which proves sufficiency.

## Imprimitive actions with several coefficient permutations

For $n\ge1$ work on $(i,a)$ with $a$ in a set of $n$ copies.
Take permutations $\beta_i$ of the copies and choose one
permutation $P_j$ per generator, using its inverse on the
opposite sign. Write the action as
$$
 \widehat S(i,a)=(Si,\beta_i a),\qquad
 \widehat T(i,a)=(Ti,P_{z(i)} a).
$$
The blocks of constant $i$ are preserved as a system and
$\widehat D(i,a)=(Di,a)$. Suppose the lifted coefficients are
transitive and satisfy the cycle equality. For each $K$ cycle $C$, let $M_C$
be the permutation of copies read by its steps. Each step at $i$
acts first by $P_{z(i)}$ and then by $\beta_{Ti}$. Write
$|M|=n-c(M)$.

Whenever the lifted graph also folds completely, a pass for some
choice of exponents is equivalent to
$$
             q=k+1,\qquad \sum_C |M_C|=n-1.                     \tag{3}
$$
Indeed $\widehat T$ has $nk$ cycles and $\widehat K$ has
$nq-\sum_C |M_C|$ cycles. We have $q\le k+1$, so this follows
from the proved criterion. For arbitrary shifts, complete folding
can be tested in the base coordinates. Initialize two equivalences by
$$
 v_{i,a}=v_{Si,\beta_i a},\qquad
 w_{i,a}=w_{SDi,\beta_{Di}a}.
$$
For $i,j$ in the same $D$ cycle close under both implications
$$
           w_{i,a}=w_{j,a}\quad\Longleftrightarrow\quad
           v_{Ti,P_{z(i)}a}=v_{Tj,P_{z(i)}a}.                   \tag{4}
$$
These are exactly the folds because matching lifted forward
labels requires the same $D$ cycle **and the same copy**.
The target of an arrow is written using the $S$ equivalence.
Requiring one class on each side and (3) is a sufficient test
with only permutations and equivalences.

## One shift gives a closed formula

Place a full cycle $\lambda$ on the $S$ arrow at $h$ and the
identity elsewhere. In each of $S,SD$ the corresponding cycle
now joins all copies, giving transitivity and reducing both
cycle counts by $n-1$ relative to disjoint copies. This proves
the coefficient equality. The starting equivalences identify
equal-copy occurrences of a given base vertex, since each cycle
has at most one shifted step. One vertex on **each** side also
has all its copies identified.

Every base fold now holds at equal copy indices. This follows
inductively by (4), since $P_{z(i)}$ runs bijectively across all
copies and agrees for any two sites of the same signed label.
Hence each whole side folds to one vertex, for every choice of
the $P_j$. The corresponding statement with a full return on
only one side fails. For instance take $T=(0\,1\,2\,3)$,
$S=(0)(1)(2\,3)$, shifts $\lambda,\lambda^{-1}$ at $0,1$ and
the identity elsewhere. Here $SD$ is full downstairs and its lift
has identity return. The lifted coefficients are transitive and
satisfy the cycle equality. With $P_1=1$ both $K$ returns are
identity on copies, so $c(\widehat K)=2n>n+1$ for $n>1$.

Start the affected word $W_0$ just after the shift, so that
its copy action is the unshifted action followed by $\lambda$.
All other words have unshifted action. Evaluating (1), let $Q$
be the unshifted permutation of $W_0^{-1}$. Thus $Q$ is an
ordered product of $k$ arbitrary permutations (the basis
values in reverse order). All tuples occur exactly once because
evaluation on a free basis is a bijection. Each basis factor
has the length of the corresponding return, since conjugation
preserves length. The exceptional return is $\lambda Q^{-1}$.
Consequently (3) means precisely a shortest ordered factorization
of $\lambda$ into $k+1$ factors, allowing identities. The $k$
basis values and the exceptional factor are recovered from it.

To count these factorizations, form a bipartite graph with a
black vertex per copy and a white vertex of colour $j$ per cycle
of factor $j$, including fixed points. Connect every black
vertex to the $k+1$ cycles containing it, using the order in
which the factors act. Rotate white neighbours by their cycles.
The graph is connected by transitivity of the product. The length
equality says precisely that it is a tree, since it has $(k+1)n$
edges and $n+(k+1)n-(n-1)$ vertices. Conversely every tree
with these local orders reads a full cycle. The turn walk
has one cycle by leaf deletion and taking the first return at
black departures of the first colour reads the product.
Rooting at a black vertex fixes the labelling from $\lambda$.

Count such rooted ordered trees by black vertices. A black
subtree attached to a parent of specified colour has series
$B=x(1-B)^{-k}$ since the other $k$ colours each supply an
ordered list of children. The rooted series is
$R=x(1-B)^{-(k+1)}=B/(1-B)$, hence $R=x(1+R)^{k+1}$.
Coefficient extraction by Lagrange inversion gives (2).
This count is at most $2^{(k+1)n}$, uniformly even for growing
bases. At fixed coefficients, simultaneous conjugacy loses at
most $mn$ since their centralizer acts freely. Thus any larger
growth in this lift model must exploit more than one shifted
arrow after changes of copy coordinates constant on $D$ cycles.

[Finite checks of the two fold tests, lifted returns and exact counts](verify_complete_fold_lifts.py)

## Several shifts of minimum total length

Keep the hypotheses on the base and the lifted coefficients. A change
of coordinates $(i,a)\mapsto(i,g_i a)$ with $g_{Di}=g_i$ gives
$$
 \beta'_i=g_{Si}\beta_i g_i^{-1},\qquad
 P'_{z(i)}=g_{Ti}P_{z(i)}g_i^{-1}.                                \tag{5}
$$
The second expression depends only on the signed letter, and taking
the next $T$ step gives its inverse. Thus a fixed change gives a
bijection on the choices of the $P_j$. It preserves the complete
fold and the lengths of all $M_C$.

The $\beta_i$ together generate a transitive action on the copies.
Indeed the $D$ steps preserve the copy and the $S$ steps act by the
$\beta_i$. The same holds after (5). Hence
$\sum_i|\beta_i|\ge n-1$, for example by using the edges in shortest
transposition factorizations of the $\beta_i$.

**Proposition.** Suppose some coordinates (5) achieve
$$
                           \sum_i|\beta_i|=n-1 .                  \tag{6}
$$
Then every choice of the $P_j$ gives complete folding upstairs.
In particular (3) is necessary and sufficient. For fixed base and
named coefficient shifts the number of passing choices is at most
$$
                     n C_0^n(m+q)^{2n-2},                        \tag{7}
$$
for an absolute constant $C_0$. This is exponential in $mn$ uniformly
in the base size. In coordinates satisfying (6) the bound without
the factor $n$ also counts choices of the shifts and the $P_j$
together up to simultaneous conjugation of the copies.

To prove complete folding, work in coordinates satisfying (6).
In the transposition factorizations just used the edges form a
tree on the $n$ copies. For any sublist of distinct indices, in
any order, the product of their $\beta_i$ has one cycle on each
orbit of that sublist. Indeed the corresponding edges form a
forest and every successive transposition joins two cycles.
The edge components are the sublist orbits, since any shortest
factorization of a permutation uses a tree within each cycle.
Apply this observation separately to the $\beta_i$ encountered
along each $S$ cycle and the $\beta_{Di}$ along each $SD$ cycle.
The starting equivalences in (4) already identify occurrences of
one base vertex at every equal copy index. They also identify all
copies in each orbit of its sublist at that vertex. Thus the base
folds propagate at equal copy indices as in the one-shift proof.
On each side the resulting equivalence contains the identifications
by every $\beta_i$, hence has only one class by transitivity.

For the counting argument assume $q=k+1$, as otherwise there are
no passes here. Work with words in traversal order, so the
permutation of a list of factors is their product in reverse
order. Choose based words and fixed conjugators as in (1), writing
$B_0=W_0$ and $B_j=h_j W_{C_j} h_j^{-1}$ for $1\le j\le k$,
with $h_0=1$ and $C_0$ the designated cycle. Thus $B_0\cdots B_k=1$
and $B_1,\ldots,B_k$ are a free basis.

Use formal symbols $b_i$ for the shifts in this paragraph.
Let $\widehat B_j$ result from inserting $b_{Ti}$ just after
the step $z(i)$ in the **middle word** $W_{C_j}$ only, keeping
the conjugator unchanged. Here $b_{Ti}$ acts by $\beta_{Ti}$,
so $\widehat B_j$ acts by a conjugate of $M_{C_j}$. Collect these
symbols on the left to obtain
$$
          \widehat B_j=R_{j,1}\cdots R_{j,l_j} B_j,\qquad
                         l_j=|C_j|
$$
where $l_j$ counts sites and each $R_{j,s}$ is a conjugate of
one shift symbol by a known word in the base generators alone.
Indeed for a prefix $U$ with earlier shifts omitted, use
$U b=(U b U^{-1})U$. Every shift occurs precisely once among
the $R_{j,s}$.

For $j=0,\ldots,k$ concatenate the following lists and evaluate
the entries to make a tuple of $m+q$ permutations.
$$
              R_{j,l_j}^{-1},\ldots,R_{j,1}^{-1},\widehat B_j .
$$
Each list acts by $B_j$, so the tuple acts in total by the
identity. It recovers all basis values by the indicated list
products, then all $P_j$ by the free basis property, and finally
all $\beta_i$ by undoing the known conjugations. In particular
the tuple is transitive. The sum of its lengths is
$\sum_i|\beta_i|+\sum_C|M_C|=2n-2$ by (6) and (3).

Here is a uniform count of such tuples with $r=m+q$ factors,
up to simultaneous conjugation. Use one black vertex per copy
and one white vertex per factor cycle, with incidence given by
membership. Rotate black incidences in factor order and white
incidences by the corresponding cycles. The rotation is connected.
There are $rn$ edges and $n+rn-(2n-2)$ vertices. The turn
circuits number $n$, since first return to black departures of
the first colour gives the total product. This is the plane
cycle equality. When $n>1$ delete white leaves, retaining all
black vertices by transitivity. The remaining graph has at most
$4n-4$ edges since a cycle of length $l\ge2$ costs $l-1\ge l/2$,
and at most $2n-2$ white vertices. The graph, rotations and one
factor colour per remaining white vertex recover the tuple.
A missing colour at a black vertex just fixes that copy.

For completeness there are at most exponentially many connected
plane rotations with boundedly many vertex colours by edge count.
Mark and root a spanning tree and store its ordered branching,
then the positions of the remaining edge-ends in its corner order.
Both use exponentially many choices. Contracting the tree preserves
the plane equality and gives a single vertex with noncrossing
edge pairs. Indeed each pair transposition must split a cycle,
whereas applying interlaced pairs first would make a join.
Balanced parentheses record the pairing, so expansion recovers
the rotation. This proves a bound $C_0^n r^{2n-2}$ after assigning
the white factor colours. The case $n=1$ is immediate. All tuple
recovery is equivariant, and fixing the $\beta_i$ costs at most
$n$ namings since their joint centralizer acts freely. This proves
(7).

### When one lifted coefficient cycle is global

Condition (6) is automatic if either $\widehat S$ or
$\widehat S\widehat D$ is a single cycle on all $mn$ sites.
To see it, for $R=S$ or $SD$ write $N_C$ for the permutation
on copies on returning around a base $R$ cycle $C$. The lifted
cycle equality gives
$$
             \sum_{C\text{ of }S}|N_C|
             +\sum_{C\text{ of }SD}|N_C|=2n-2 .
$$
The globally cyclic side contributes $n-1$ and its base permutation
is full. Take $R$ to be the **other** base permutation.
Then $c(R)+c(D)=m+1$. For each $R$ cycle omit one step and
join the $D$ classes of the endpoints of every remaining step.
This is a connected graph since $\langle R,D\rangle$ is transitive
and each cycle remains connected. It has $m-c(R)=c(D)-1$ edges,
so is a tree.

On that tree choose the $g_i$ constant on $D$ classes to make
all retained step permutations identity. For $R=S$ the transformed
step at $i$ is $g_{Si}\beta_i g_i^{-1}$. For $R=SD$ it is
$g_{SDi}\beta_{Di}g_i^{-1}$, using $g_{Di}=g_i$. In either
case all $\beta'_i$ occur once. The remaining step on each
$R$ cycle acts by a conjugate of its $N_C$. Their total length
is $n-1$, verifying (6). A full return on only one of several
base cycles does not imply this global hypothesis.

### A uniform estimate with excess

One can use the same tuples without assuming the lift folds
completely. Put
$$
                        d=\sum_i|\beta_i|-(n-1)\ge0
$$
in any chosen coordinates (5). The number of passing named
choices at fixed shifts is bounded by
$$
           n A_1^{n+d}(m+q)^{2n-2+d}\max(1,2d)^d                 \tag{8}
$$
for an absolute $A_1$. In particular the count is at most
$\exp(O(mn))$ when $d=O(mn/\log(2mn))$.

Indeed the alternating quotient of a passing lift must vanish.
Its $nk$ columns each sum to zero, so there are at least $nk+1$
rows. Hence $nq-\sum_C|M_C|\ge nk+1$ forces $q=k+1$ and
$\sum_C|M_C|\le n-1$. The tuple construction still recovers
everything. Its total length $L$ is at most $2n-2+d$. The
connected rotation above has vertices minus edges plus turn
circuits equal to $2n-L=2-2g$, with $0\le2g\le d$. Indeed a
transitive product-one tuple uses at least $n-1$ joins and as
many splits when its factors are written by shortest
transposition words. The first transpositions to connect
previously disjoint components are joins. Thus $L$ is even and
at least $2n-2$.

As above assume $n>1$, delete white leaves, leaving at most
$2L$ edges and $L$ white vertices, and store a rooted spanning
tree with the intervening edge-ends. Contracting the tree gives
a one-vertex rotation with $e$ edges, say, and $e+1-2g$ turn
circuits. To bound its pairings use the rotation on the turn
circuits. Explicitly if $\sigma$ is the full vertex rotation
and $\alpha$ the pairing, keep $\alpha$ and use $\sigma\alpha$
as the new vertex rotation. The operation is reversible and
preserves connectivity. This graph has a spanning tree with
$e-2g$ edges. Store its ordered branching and the placements of
the $4g$ remaining edge-ends in its corners, at exponential cost
in $e+1$, and then their arbitrary pairing. For a one-vertex
tree store the ends in cyclic order with one marked start if
needed. The pairing costs at most $\max(1,2d)^d$ since $4g\le2d$.
The empty pairing is unique. A start to align the recovered
one-vertex rotation with the original tree record costs at most
$\max(1,2e)$ more. This gives (8) after assigning the white
colours and fixing the shifts.

For the pinned test a sharper parameter is available. If $r_*$ returns
are pinned upstairs, a pass requires $r_*\ge1$ and
$c(\widehat K)=nk+r_*$ by row independence. Hence $q=k+1$ and
$L=2n-2+d-(r_*-1)$. In (8) one can use **$d-(r_*-1)$** in place
of $d$ throughout for the permutation choices at this fixed number of
pins. The new parameter is even and nonnegative. The pins themselves
contribute at most $2^{mn}$ choices. Thus a large excess spent entirely
on producing extra pinned returns gives no unbounded exponential rate.
