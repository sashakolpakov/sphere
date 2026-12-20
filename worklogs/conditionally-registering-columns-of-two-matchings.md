# Registering a prescribed subset of the crossing columns

Use the [two noncrossing matchings](the-half-turn-and-two-noncrossing-matchings-in-the-free-mother.md#the-two-matchings)
on $4k$ sites with full order $P$, and write
$$
            H=P L,\qquad A=L W,\qquad J=H Z=P Z W.
$$
Hold $P,L,W$ fixed. Designate any subset of $W$ pairs as active.
Prescribe the links $Z$ at **every other** pair, including its two
corresponding $L$ sites. Thus the active $L$ sites are known too.
The problem is to register the remaining $W$ pairs with the remaining
$L$ pairs and choose their end correspondences. We count completions
passing the two tests, and need only full binary rank in place of the
word group test.

Form a multigraph $G$ on the $H$ cycles. Each active $W$ pair joins
the vertices of its two sites. Omit loops and discard isolated
vertices. Let $q$ be the edge count of $G$, $r$ the rank over
$\mathbb F_2$ of the active columns of the $L$ versus $W$
**crossing matrix** before subtracting the registration, and $d$
the number of components of $G$.

## A conditional count

For every vertex subset $T$ of $G$ let $q_T$ count the edges not
having both ends in $T$, with multiplicities. For an absolute $C$
the number of completions is at most
$$
  C^k s!,\qquad
  s=\min_{T\subseteq V(G)}
       \left(\max\{1,|T|\}+\left\lfloor\frac{2 q_T}{3}\right\rfloor\right).
                                                               \tag{1}
$$
In particular $|V(G)|=r+d\le 2r$, so the bound also holds with
$s=2r$, including $r=0$ since $0!=1!$. If the components have
vertex and edge counts $v_j,e_j$ it holds with
$$
             s=1+\left\lfloor
                 \sum_{j=1}^d\min\{v_j,2 e_j/3\}
                       \right\rfloor .                         \tag{2}
$$
For example a single nontrivial tree component on $r+1$ vertices
costs at most $1+\lfloor 2r/3\rfloor$ initial correspondences
even when there are many additional active loop columns. For (2)
take $T$ to be the union of the components on which the vertex
term is cheaper. Formula (1) also allows taking only the dense
parts of components.

To see the rank statement, the $L$ pairs form a tree on the $H$
cycles. Around $P=H L$, a step after an $L$ site crosses its tree
edge and all other steps stay put. Between two $W$ ends the odd
tree edges are thus exactly their connecting path, and exactly
the $L$ pairs crossing that $W$ pair. The binary boundary map
of the tree identifies these columns with incidence columns in
$G$, giving $r=|V(G)|-d$.

## What is known in both charts

The fixed chart has $H,A$ on the numbered sites. Give the other
chart $H,Z$ up to simultaneous renaming. It is connected and
plane by the half-turn test. Indeed a full binary presentation
on the $H$ cycles precludes two orbits of $H,Z$ by taking
different constants on them. The cycle equality then gives the
plane count. The chart has an exponential code by its rooted
ordered spanning tree and a noncrossing pairing of the unused
ends in the tree order. Equivalently use the
[three-chart registration](three-simultaneous-registrations-of-two-noncrossing-matchings.md#registering-the-three-pairs)
with only these two charts.

Give the site roles in the second chart by bitmaps. In particular
distinguish the two supports, the active and prescribed links, and
the active $W$ loops. The prescribed $Z$ arrows are available
in both charts. For each active $W$ loop give its pairing within
the $H$ vertex of the second chart. This costs exponentially
many possibilities in total. The loops are noncrossing in that
rotation by planarity of $H,A$ from the two-matchings test.
Explicitly, $H,A$ act transitively since $L$ is a restriction
of $A$, and $H A=P W$, giving the plane equality. Interleaving
loops are impossible in a plane rotation since taking the two
loops first causes a split and a join instead of two splits.

Register one flag on each vertex of $T$ and propagate around $H$.
Now each active $W$ pair internal to $T$ is known in both charts.
So are all active loops. For every such pair one knows the
opposite $L$ pair in the second chart by following $Z$, the
known $W$ pair, then $Z$. Mark by bitmap the corresponding
collection of $L$ pairs in the first chart. This is one partial
matching, with no bijection of its pairs supplied.

An **atom** is a component under $H$, the prescribed $Z$ links,
and this partial $L$ matching. Both charts have that same
structure. One flag correspondence in an atom registers all
its sites by propagation. This use of $T$ only requires the
initial $H$ registrations, so there is no dependence on
knowledge of the atoms before their construction.

## Cuts and the remaining seeds

The additive columns on $H$ vertices have one occurrence for
each of the four sites of a square, reduced modulo two. They
have rank $k$ on $k+1$ vertices by the half-turn test. For
clarity this also follows by integrating the binary word
equations on the $L$ tree, as in its
[tree calculation](the-half-turn-and-two-noncrossing-matchings-in-the-free-mother.md#a-word-calculation-on-a-tree).
Consequently any nonconstant binary assignment on the vertices
has odd sum on some square.

Assign a common binary value to the already registered atoms
meeting $T$, and an arbitrary value per other atom. Prescribed
squares have even sum by their $Z$ links. Active loops have
even sum by the local $W$ loop and opposite $L$ identification.
An active pair internal to $T$ has even sum by the choice of
common value and again the opposite $L$ identification. There
are only $q_T$ other columns. Thus for nonempty $T$ at most
$q_T$ atoms still need registration. For empty $T$ there are
at most $q_T+1$ atoms altogether, and we supply a first flag
correspondence anywhere.

While registration is incomplete, take the indicator of the
unregistered atoms. By the preceding rank argument some square
has one or three unregistered sites.

* If one site is unregistered, its image is forced. The three
  known sites contain two consecutive square steps, one in each
  chart. Following the other step from the two ends identifies
  the fourth site by $A Z=Z A$.
* If three unregistered sites lie in distinct atoms, supply
  two more flag correspondences. If they lie in exactly two
  atoms, supply one in the repeated atom. The first rule now
  finishes the square.
* If all three are in one atom, let $i$ be the registered site.
  The first chart sees $A i$ and the second sees $Z i$.
  Give the image of $A i$ by its ordinal within the second
  chart atom of $Z i$. This registers the atom.

Every step spends at most two new flag correspondences per
three newly registered atoms, with the ratio at most one half
for a two-atom step. This proves the seed budget (1).

Finally, no ordering of the steps needs to be recorded. Give
the initial flags on $T$ and the extra seeds by bitmaps in
both charts and a single bijection between the selected flags,
marking the initial subset. Mark the uses of the ordinal rule
at the corresponding $i$ in the first chart. Encode the ordinals
in unary in the order of these marks, in a fixed numbering of
each target atom. Each target atom occurs at most once, so their
total cost is linear. Install all seeds after the initial
construction of the atoms and scan for consequences of the
first and ordinal rules to closure. These are true
correspondences whenever applicable, and the closure contains
the witnessing process. Registration recovers $Z$ completely.
All choices besides the seed bijection cost $O(k)$ bits.
The same proof with $L,W$ exchanged applies to prescribed
row subsets, since replacing $(L,W,Z)$ by
$(W,L,Z L W)$ preserves $J$ and interchanges the two incident
plane charts. With indices kept on the same squares, the binary
exponent matrix is transposed, so its rank is unchanged.

[Checks of the rank, cut budget and decoding after independent renaming](verify_conditional_matching_columns.py)
