# Depth-two interval products on a fixed path in the Klein mother

Use the [three separate role permutations](a-single-permutation-on-the-original-letters-in-the-klein-mother.md#simultaneously-repairing-a-free-group-of-growing-rank).
All three can be involutions. Two of them form **one prescribed path**.
The third can be prescribed by a binary string and one deletion.
The remaining choice is just the signed assignment of intervals to
the steps of the path. Use rightmost composition.

## Test and count

On $2m$ sites $L_i,R_i$ for $1\le i\le m$, take
$$
     u=\prod_i(L_i\,R_i),\qquad v=\prod_{i<m}(R_i\,L_{i+1}).
$$
Mark some indices as spacers, including at least one of $1,m$.
Every maximal run of nonspacers must have positive even length.
Define $y$ as follows.

* At a spacer use $(L_i\,R_i)$.
* On a run $i,\ldots,j$, pair $i,j$ and pair consecutive indices
  in its interior, starting at $i+1$. For each pair $s,t$ use
  $(L_s\,L_t)$ and $(R_s\,R_t)$.
* Erase one transposition from one **interior** pair, leaving two
  fixed sites. Require such a pair to exist.

Choose any $\sigma$ with $\sigma y\sigma^{-1}=v$. Require
$$
             c(\sigma)+c(u\sigma)=m+2b,\qquad
             b=\#\operatorname{Orb}(u,\sigma).                    \tag{1}
$$
For the lower-count family below take $b=1$. Introduce $h_i$ at
each index with $h_1=1$. Write $\pi L_i=\pi R_i=i$. Impose the
$m-1$ equations
$$
     h_k h_{k+1}^{-1}
      = h_{\pi\sigma^{-1}R_k} h_{\pi\sigma^{-1} L_{k+1}}^{-1}
                       \qquad(1\le k<m).                        \tag{2}
$$
For $b=1$ a pass means the group is trivial. Let $B_m$ be the
maximum number of passing $\sigma$ with $b=1$ at fixed $y$,
or zero if there are no choices. For $g=N+1$,
$$
         S_N^{(1)}\le \sum_{m\le 11g} m\,2^m B_m,\qquad
                   B_m\le 288m\,S_{12m}.                         \tag{3}
$$

Thus the following is a direct lower-bound search. Use the free
basis $d_k=h_k h_{k+1}^{-1}$. The available right sides are empty
products at spacers, one-step products at interior pairs and the
interval $d_i\cdots d_{j-1}$ for each run. Both kinds of pairs
give two copies, except the pair with the deletion gives just one.
Allow inversion of each whole product. Assign these $m-1$ items
bijectively to the $d_k$, retaining their site names, sides and
signs, then match the two fixed sites in either order. Before (1)
this gives $2^m(m-1)!$ choices, even when several words coincide.
The two choices of orientation for an empty product also affect
(1). One can solve the nonabelian equations first and vary all
copies and empty-product orientations without changing that answer.
For example, assigning a spacer to every interior difference
kills those differences outright. Substitution leaves one equation
for each remaining difference and each run product can still have
arbitrary length. The target is an unbounded logarithmic count per
$m$ after (1), $b=1$ and the group test. The raw stock alone does
not imply such a count.

There is a useful way to test (1) **after** choosing the equations.
For each oriented product with endpoints $s,t$ assigned to $d_k$,
put one arrow $s\to k$ arriving at $R_k$ and another $t\to k+1$
arriving at $L_{k+1}$. Take $s=t$ for an empty product. The two
sources at the deletion send arrows to the two free ends in
either order. This fixes a directed graph with two inputs and two
outputs per vertex. Name the arrows by their arrival slots. For one
choice of the copies put the cyclic order
$$
                  L_i,\sigma L_i,R_i,\sigma R_i
$$
on the two incoming and two outgoing **ends** at $i$. The unused
freedom is exactly to reverse these orders independently at each
spacer, and simultaneously at both endpoints of each undeleted
pair. Indeed these moves exchange the two outgoing slots at
precisely the sites where the copies can be interchanged. The
faces in an alternating rotation are followed by $\sigma$ on one
side and $\sigma u$ on the other, reversing one reading. Thus
(1) asks for plane equality on the components under just these
reversals. In particular, constructing many distinct assignments
of oriented intervals with trivial group and a compatible connected
plane rotation suffices, without any estimate of the fraction of
successful reversals.

## The first returns

The order $vu$ is full, reading the two rails in opposite directions.
The $y$ pairs are noncrossing there. No spacer lies inside any
run interval. Thus $c(y)+c(yvu)=2m+1$, giving
$c(u)+c(v)+c(y)+c(uyv)=4m+2$. The three-role test applies.
Since $\sigma^{-1}v\sigma=y$, its last list reads simply
$x_s=x_{ys}$. Its first two lists are the forward products of $x_s$
around $\sigma$ and $u\sigma$ (invert the second words and change
the starting indices).

Under (1) these two lists say exactly
$x_s=h_{\pi s}^{-1} h_{\pi\sigma s}$ with one $h$ pinned in
each orbit of $u,\sigma$. Indeed use the cycles of $\sigma$ as
vertices and $u$ pairs as edges. Give the $\sigma$ arrows labels
$x_s$ and both directions of every $u$ edge identity labels.
The vertex and face products are the two lists. The
[plane potential argument](an-independent-permutation-in-the-three-site-return-test.md#eliminate-both-moving-lists-at-once)
gives the indicated potentials, constant on $u$ pairs and unique
after pinning. The remaining equalities give (2). For arbitrary
$b$ the test is still exact with $b-1$ extra pins, one $h$ in each
other component. This permits the same construction search with
the additional products of differences from the first index to
each extra pin. This proves
the second inequality of (3) by the
[independent permutation transfer](an-independent-permutation-in-the-three-site-return-test.md)
with $\tau=\sigma^{-1}$ in degree $2m$.

## Making the two sides of a signed word

Start with a [native signed list](../sphere-whitehead-presentations.md)
on $g$ letters. In its trivalent rotation graph a vertex (pole)
is a signed letter. Opposite poles are matched by an
order-reversing correspondence of their three occurrences.
An occurrence goes from its entry pole to its exit pole.
A turn joins the exit to the next entry. Keep turns and
occurrences even when they have the same endpoints.
Choose one pivot occurrence per word, using each letter once.
Such a matching exists by the unimodular exponent matrix.
A pivot marks one incident slot at **both** its poles.

Call an edge direct if exactly one endpoint is marked, middle
if neither is marked and single if both are marked. Single edges
are exactly the words of length one. We can ensure that the direct
edges form a forest. Orient each towards its marked slot, so
indegrees are at most one. Remove one edge per circuit from this
direct subgraph by inserting consecutive $w,w^{-1}$ at that turn
and adding the single word $w$, its own pivot, for a fresh letter.
The removed turn now uses one new pole between its old endpoints,
with a loop at the opposite pole and a single edge between the
poles. This is a plane replacement with opposite pole orders
reversed. Its sole direct edge is pendant in the direct subgraph.
If there were $z_0$ single edges, the number $l$ of insertions
is at most $2(g-z_0)/3$, since the original graph is simple and
these circuits are vertex-disjoint. Put $r=g+l$, $z=z_0+l$.
There are now $2r$ poles, $z$ single edges and $r+z$ middle edges.

Put a gap at each pole between its two unmarked slots.
On each face walk use a token for each gap and each side of a
middle or single edge. Middle tokens alternate with the other
tokens. After a middle edge the walk is at
an unmarked slot about to turn at a pole. It either meets a gap,
or turns to a marked slot and takes a single or direct edge.
In the direct case the same situation repeats. After a gap or
a single edge and its following turn, the walk departs on an
unmarked edge-end. The next token must be a middle edge, since
taking a direct edge and turning repeats this departure state.

On each face pair the tokens noncrossingly, always pairing a
middle token with a token of the other kind. In addition pair
the two sides of every middle or single edge, and pair gaps
at opposite poles. We can arrange that these two matchings
have just one alternating circuit. Indeed the complement of
the direct forest connects all face cycles by middle and
single edges. A nontrivial face cut supported in the forest
would have even degree at each vertex, which is impossible.
Begin with consecutive token pairs locally. If multiple
circuits remain, some face contains consecutive tokens of
different circuits by connectivity. Pair them together and
pair their former partners. This preserves noncrossing,
preserves the two token types and joins the circuits.

## Building the path order and the permutation

Construct a directed rotation with incoming and outgoing arrows
alternating at each vertex. Retain the poles, called terminals,
and direct each direct turn towards its mark. Insert a vertex
on each single edge with arrows to the two terminals. At each
middle edge start with a vertex receiving arrows from the two
terminals. The face pairs give arrows from middle vertices to
gaps or single vertices, in the indicated corners. This is a
connected plane rotation. Every vertex has two arrows each way.

Replace a middle vertex with incoming arrows $a,b$ and outgoing
arrows $d,e$ in cyclic order $a,d,b,e$ by three vertices
$P,Q,H$. Use arrows $s:H\to P$, $t:H\to Q$ and
$k_0,k_1:Q\to H$. Their rotations are
$$
       P:(a,d,s,e),\qquad Q:(b,k_0,t,k_1),\qquad
       H:(k_1,t,k_0,s).
$$
These orders are alternating. The three arrows between $Q,H$
are in opposite orders at their ends. Removing the two bounded
digons and contracting the internal path gives the original
four ports in order, proving plane equality. The total vertex
count is
$$
                m=2r+z+3(r+z)=5g+4z_0+9l\le11g .
$$
Use **incoming arrows as the sites**. At each vertex $u$ pairs the
two incoming arrows, and $\sigma$ sends each incoming arrow to
the following outgoing arrow, named as an incoming arrow at its
head. The two directions of face tracing give $\sigma,u\sigma$
(up to cyclic shift or inversion). This proves (1) with $b=1$.

The alternating circuit of tokens gives a cyclic list of these
$m$ vertices by the following rules.

* At a pair of opposite gaps traverse its pivot word from the
  pivot's exit terminal to its entry terminal. For each middle
  turn inside this word include its $P,Q$ in order from the
  $a$ end to the $b$ end, or $Q,P$ in the reverse direction.
  At a single word just list the two terminals.
* Between such runs list $H$ each time the circuit passes
  between the two sides of a middle edge, and the single vertex
  each time it passes between the two sides of a single edge.
  These are the spacers. In particular there is a spacer
  between consecutive runs.

Every vertex occurs once. We specify which incoming site is on
the left and right of each position by the following verification.
For now pair the right site of each position to the left of its
successor, cyclically, to form the uncut $v$.

Within a run a nonpivot occurrence gives two outgoing arrows
from opposite terminals. The arrow at the entry goes to a vertex
of the preceding turn, and the one at the exit to a vertex of
the following turn. Their heads occupy consecutive positions. Pair these incoming arrows
as a step of $v$, in the order entry pole then exit pole.
Inside each middle turn use the extra step $s,t$ from $P$
to $Q$, or its reverse. A single word has instead just the
step given by the two arrows from its single vertex.
This uses the marked incoming arrow of each terminal and
both incoming arrows of each $P,Q$. At the first terminal
the marked incoming arrow is its right site, at the last
terminal its left.

Outside the runs, use the two steps from the head of $d$ to
$H$ and from $H$ to the head of $e$ at each middle, reversing
the order if needed. More precisely pair $d$ with $k_1$ and
$e$ with $k_0$. These steps follow the face pairs of the
token circuit. They use exactly the remaining incoming arrows,
including the gap arrows and both inputs at each single vertex.
This specifies left and right sites everywhere.

Check the preimages of these steps by $\sigma$.

* The two nonpivot occurrences of a letter pair corresponding
  outgoing arrows at opposite terminals. Since the old
  correspondence reverses order and the marked inputs are on
  opposite sides, their preimages pair left with left and right
  with right.
* The steps $s,t$ and those for single words have preimages
  paired by $u$ at their respective spacers.
* The pairs $d,k_1$ and $e,k_0$ have preimages $a,t$ and $s,b$.
  These pair the same sides of the consecutive $P,Q$, in
  either traversal direction.

Now cut the circle at any one of the last kind of steps.
Delete that pair from $v$ and its preimage from $y$. The
result is precisely the prescribed path and mask, with one
end at a spacer. This verifies the conjugacy and all the
coefficient requirements.

## Group and inverse

The spacer preimages force $h_P=h_Q$ in each middle and
identify the two terminals of each single word. The outside
steps of the path now have identity right sides in (2).
On a run, read the terminal difference $h_{\rm end}
h_{\rm start}^{-1}$ as its pivot letter. The active steps
then read the nonpivot occurrences with their original signs
in traversal order. Multiplying (2) along this run gives
the pivot inverse equal to their product. This works also
for a single word and for traversal of an inverted word.
There are no further relations. In the free basis of path
differences, replace one step of each run by the product
along the run. The other steps inside it are determined by
the signed occurrences and the outside steps vanish. This
is reversible over arbitrary groups. The added single words
and adjacent inverse pairs preserve the group.

For recovery, the spacers are exactly the positions where
$y$ pairs the two sites of a position. Thus the terminal
pairs are the ends of the runs. Choose letter names and
signs there. Start each word with its last terminal's letter,
which represents the pivot. At each step of a run, read the signed letter
of the first preimage pole in (2) when that preimage is
a terminal, skipping all other steps. This recovers the
uncancelled list up to the allowed choices of names, signs
and word directions. Since the native words were cyclically
reduced, the new letters are precisely those appearing in
adjacent inverse pairs. Erase them and their single words.
The native inverse recovers the input. There are at most
$m2^m$ possible masks and deletions, which proves (3).

[Checks of the slot orders, all step types, signed word recovery and binary rank](verify_pivot_turns_on_a_path.py)
