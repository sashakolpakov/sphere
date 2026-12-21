# Colour mergers before counting full flag packets

Use the [flag mother](a-binary-basis-on-the-original-flag-schreier-graph.md)
on $12N$ names. Its graph $Q$ has $N$ packets and $2N$ edges.
Inside each packet the four ends are the vertices of a $K_4$, with
one port for each incident link. Each edge of $Q$ is a registration
of two such vertices with a bijection on the three ports. A link is
one of the six local unordered pairs. The alternating circuits of
links and registrations give binary columns on $E(Q)$. We assume
$Q$ connected. All costs below refer to simultaneous conjugacy
classes, allowing a bounded number of marks per flag.

There is a distinction between finding a nearly full binary basis
with few full packets and **merging columns during elimination**.
On the [hexagon strips](hexagon-strips-force-linearly-many-full-nodes.md)
every static choice of independent columns of load at most three
has rank loss plus full-packet count at least $N/42-O(1)$. The
following test has zero cost there, with no change of the
original mother or of its degree.

## The test

Colour the alternating circuits arbitrarily, allowing zero as one
colour. A nonzero colour denotes the sum of the circuits of that
colour. Write $d=N+1-r$ for the codimension of these sums in the
cycle space of $Q$. Each port carries the colour of its circuit.
Across a registration the three colours correspond, including all
zeros and repetitions.

Apply the following operations to triples of colours at ends of $Q$,
always changing the colours **everywhere**. A triple means a
multiset. Use any order until no change is possible.

* On $(0,a,b)$ identify $a,b$.
* On $(a,a,b)$ set $b=0$.

Count a packet only if all six of its links now have distinct
nonzero colours. Let $k$ be the count.

**Theorem.** At most $C^N s!$ classes admit an initial colouring
and a calculation with $d+k\le s$. The initial colours can include
all the original return columns separately. In the passing case
their cycle span is full, so dropping $b$ of these columns costs at
most $b$ initially. The fixed links and registrations
may also be auxiliary provided the four sites per packet still form
a $K_4$ and the registrations still give $Q$. Recovering $Q$ suffices
since the original flag registrations cost only bounded information
per packet and per edge.

## Elimination at the ends

We use the history and path construction of
[parallel turns](parallel-turns-and-one-cycle-in-the-twisted-square.md)
and the [seed forest](the-seed-forest-on-disconnected-return-graphs.md).
All four sites in a packet have that packet as owner. A history may
contain several circuits. Give it the total mass of those circuits.
Grouping at the start is allowed, since it only enlarges the sets
of original circuits kept together by later witnesses. Discard the
zero circuits at the start. Neither an initial partition of the
circuits nor the addresses of any discarded circuits have to be sent.

First remove only whole registered pairs, never splicing. At every
remaining pair its ports are precisely its original occurrences
whose present colour is nonzero. A fixed link can be a concatenation
of several original links. Its two ends still have the same colour.

* At degree two bypass the two ports locally on each side. Merge
  the two histories if distinct. If equal the row is zero, so
  supply this pair as a seed. Degree zero also takes a seed.
* At degree one, or degree three with two equal colours, the
  binary row has a single nonzero entry. Discard that entire
  history, including the ports elsewhere. At degree three bypass
  the two equal occurrences locally on **both** sides if they
  survive. In case all three colours agreed all are discarded.

In the second step the two equal occurrences need not be consecutive
in their circuits. Restricting the remaining columns to the other
rows is exact because the local bypasses join ports in one history.
Keep any separated pieces grouped. Likewise the degree-two step
uses the sum of its columns on the other rows. A column with no
remaining occurrence can be dropped. These operations retain the
row defect except that removing a zero row lowers it by one.

This realizes the displayed colour rules. A removed row has
projected parity zero, forever, so it cannot force another colour
change. Conversely a change at a row of degree one, two or three
is precisely one of the rules. Idle zero-row removals can be
made without changing the colours. Run to exhaustion, so every
remaining site now has three different colours.

## Removing a packet with opposite repetitions

An owner with at most three surviving sites already excludes
$K_4$. An owner with four still has its six original links.
If the colours at the four sites are individually distinct within
each triple, a repetition among the six links must be on opposite
links. Take two sites $p,q$ on different links of that repeated
colour, one site on each link. They have two ports which can be
matched in pairs of equal colour, one using the repeated colour
and the other using the common link $pq$.

Here is the more general move we need. At two cubic sites $p,q$ in
the same packet, match their ports in order $0,1,2$, so that
$p_j,q_j$ are in the same history for $j=1,2$. The fixed links
need not join those ports directly.

If the sites are currently registered to one another, give their
local port correspondence and remove their row, continuing the
circuits straight through that registration. This is a known
terminal, with both physical ends in one owner. The whole current
column matrix simply loses this row. In particular its row defect
cannot increase. This rule does **not** declare that the old row
projected to zero.

Otherwise let $x,y$ be their two rows. Replace $x$ by $x+y$,
supported only on the histories of $p_0,q_0$. Eliminate this sum
by merging those two histories, taking a seed if they coincide.
Physically bypass $p_j,q_j$ together in the fixed graph for
**each** $j$ and pair their two former mates by matching the
corresponding ports. To verify the operation, all new fixed links
and registrations join occurrences in the same resulting history.
On all other rows the columns are therefore unchanged except for
the merger. On the new registration each of the three matched
ports contributes once, exactly the old contribution of $y$ after
the merger. This is the stated row operation and elimination.
The bypasses may leave several disjoint pieces of a column, which
stay together.

Apply this move once to each four-site owner with a repetition.
No operation at one such owner changes the fixed links of another.
It may merge histories, so the two designated equalities at another
owner persist. Matched ports 1 and 2 may now be in the same history
as each other or as port 0, which is covered by the move.

At this stage the only possible $K_4$ minors are in the $k$ remaining
intact owners. **Now** choose one fixed link at each such owner and
discard the whole current history containing it. This costs at most
$k$ in row defect, since it deletes at most $k$ current columns.
The resulting fixed graph excludes $K_4$ minors. Finish with the
ordinary parallel decoder, which uses only further minors of that
graph.

## Checking the address cost

The starting row defect is $2N-r=N-1+d$. A seeded step just described
removes a zero row after any indicated row addition and lowers the
defect by one. All unseeded steps weakly decrease it, except for the
explicit late discard. There are thus at most $N-1+d+k$ seeds in
the entire calculation.

For completeness the modifications preserve the decoder for
unknown installations.

1. All physical splice partners, including those of the later
   ordinary decoder, can be named locally at constant cost. Each
   owner has four original sites. The same holds for a known
   terminal pair, and for the bypasses on each block. A splice
   can occur only before any loss of a port at either site.
   As in the path construction, it joins two distinct current
   registration paths. Give anonymous paths from starting
   terminals, with the original port maps, including the maps
   on the paired ports at every splice. The opposite terminal
   of a known pair can be identified at once in the same owner.
2. Keep the original links and all copy wires, even for discarded
   histories. On an uninstalled splice use the three paired
   bypasses on each side. On an uninstalled repeated-colour
   terminal use the equal pair bypass on each side, blocking
   the third port. The degree-two and remaining rules are as
   in the ordinary decoder. For a merger use its smaller history
   as witness. For a repeated-colour terminal use the discarded
   history and the third port. Even if all three colours agreed,
   the other two ports are bypassed within that history.
3. For the last missing step of the true elimination order, all
   earlier uninstalled bypasses remain inside or outside its
   witness. At a splice the two ordinary pairs already agreed
   in history, and the distinguished pair agreed after the
   merger. An earlier blocked occurrence was discarded. The
   late discard only removes entire histories, so it changes
   none of these assertions. At the target the witness has
   exactly the two free ends of the query, one physical and
   one on the copy. They are joined by a path no longer than
   the witness mass. This is the same short-query invariant,
   including when the witness has several components.

Witness masses still sum to $O(N)$ initially, and two smaller
children at the same dyadic scale are disjoint. Thus the original
conflict colours and scale encodings use $O(N)$ bits without any
elimination order. Every physical splice and known terminal pair
is internal to one owner, as are the fixed links and local
bypasses. Consequently the seed graph already connects the $N$
owners by the seed-forest argument, since $Q$ is connected.
Its first $N-1$ forest edges use linear information. At most
$d+k$ seed identifications remain to permute. This proves the
bound.

## A stronger necessary condition on survivors

One can continue the same local moves with the registration known,
before making the late discard. At any current pair use the degree
rules, including the equal-colour rule, whenever applicable. In a
remaining intact packet with opposite repetitions use the indicated
splice or known terminal. Continue removing sites until all
remaining owners are intact packets with six distinct nonzero colours.
This is possible because at a cubic owner with at most three sites
there is a loop or a parallel pair. Use the ordinary decoder move
there. At a cubic four-site owner the fixed links are still the
original six. Each step removes sites. A late discard at one link
per survivor again suffices.

Assign to every original colour its final history name, or zero if
discarded. Keep separate formal names for histories that became
empty. Denote the unit vector of a colour $a$ by $z_a$ and take
$z_0=0$. For the six original links in each packet write
$(a,a'),(b,b'),(c,c')$ for the three opposite pairs. A packet
which did not survive must have **at least two equal** among
$$
              z_a+z_{a'},\quad z_b+z_{b'},\quad z_c+z_{c'} .      \tag{1}
$$
To see this, follow the four original row vectors
through the entire elimination. At a splice the vectors of the
two removed sites agree after merging. A degree terminal makes
its endpoint vectors zero. A known pair removes equal vectors
inside the owner, with no zero requirement. The same bookkeeping
holds for sites already connected by registration paths because
the ends of each current path have equal projected vectors.
Thus the removed sites can be paired with equal vectors, pairing
the remaining zero vectors among themselves. The sum of the four
vectors is zero by conservation. Equality of a pair is exactly
an equality in (1).

It follows that $k$ may be replaced by the maximum number of
six-distinct nonzero packets in any further colour quotient
satisfying (1) at every other packet. Further quotients may
merge colours or send them to zero. This maximum is a test
on finite partitions, independent of any particular choice
of elimination schedule.

## Hexagon strips

In the [strip family](hexagon-strips-force-linearly-many-full-nodes.md#the-two-strips),
start with the actual circuits and discard the $48$ circuits of
the final interface. Its $32$ triples give $96$ slots counted
twice, and the interface property gives one circuit for each
of its $48$ pairs of tokens. Use the actual circuits meeting the final
interface, since earlier internal circuits may use the same token
names.

Work backwards through the insertion levels. In each of the two
new packets $(A,B,C,D)$ all pairs on the output triples $ABD,ACD$
are now zero. The remaining pair $BC$ becomes zero at $ABC$ by
the triple rule. This works separately on the two sides of the
insertion, whether or not the two $BC$ slots still belong to
the same circuit. The two input triples $ABC,BCD$ are therefore
zero. This proves the induction. All strip packets have been hit,
leaving at most the $96$ initial packets. Thus $d+k\le144$
uniformly, whereas every static load-three list has linear cost.
The same backwards argument works for any length sequence of
the indicated two-packet insertions with bounded interface and
bounded initial table.

### Zero cost for the two strips

Here is a sharper calculation for the specific grid caps. Use
the [starting table](hexagon-strips-force-linearly-many-full-nodes.md#a-starting-table)
with indices modulo four and the two sets of private centre names
$C^L_j,C^R_j$. Set the following $23$ circuits to zero initially.

* In the left cap take the three nonwrapping horizontal edges in
  row zero, and all twelve nonwrapping vertical edges.
* On the left take $C^L_j w_{0j}$ and on the right $C^R_j w_{j0}$
  for all four $j$.

One circuit per named edge at the indicated cap suffices. At the
start the two interface slots for a grid edge are joined within
each cap. Subsequent insertions may separate the two caps' routes
for that edge but never divide a route within the starting cap.
For a private spoke at $C^L_j$ the cyclic packet lists at
$w_{ij}$ and $w_{i,j+1}$ are respectively
$$
\begin{split}
 &X_{i-1,j},V_{ij},X_{ij},U_{i,j-1},U_{i-1,j-1},\\
 &U_{i-1,j},U_{ij},V_{ij},X_{i-1,j},V_{i-1,j}.
\end{split}
$$
The right table interchanges the directions. These private circuits
do not meet the interface.

The marked pairs form a tree on the $24$ token names. The sum of
all original columns at any one token is zero since a triple
containing it uses two incident slots. By leaf removal on the tree
every discarded column belongs to the span of those retained.
Thus $d=0$.

The two triangles of each grid square now force all nonwrapping
horizontal edges to zero by induction up the rows. In fact if the
bottom horizontal and both vertical edges are zero, first the
diagonal and then the top horizontal are zero. Along each row the
triangles $C^L_jxy$ propagate the zero spoke through all four
positions and then kill the wrapping horizontal as well.

The only possible colour remaining on the left grid is a single
colour $h$ besides zero. In a square crossing the vertical seam
the two zero horizontal edges identify the diagonal with both
vertical edges. This propagates around the seam. Whenever two
entries of any triangle belong to $\{0,h\}$ the third must
also belong to that set after the colour rules. Using the
triangles with $C^L_j$ first reaches its spokes to the next row
and then the pairs $C^L_j C^L_{j+1}$.

Run the insertions **forwards** from the left cap. The five
input pairs of each packet determine membership in $\{0,h\}$
for the sixth pair $AD$ using $ABD$. Across the final interface
run backwards on the right, using $ABC$ to reach $BC$.
The marked right spokes and the same triangle rule now reach
every right cap label. Thus $k=0$. In fact $h$ cannot persist
as a nonzero colour. The initial table has $48$ grid circuits
and $36$ private ones on each side, counting each grid circuit
only once overall. Each insertion splits one circuit and adds
one. Hence there are $N+24$ columns before the $23$ deletions.
Those remaining are independent by $d=0$. A nonempty set of
them with final colour $h$ would sum to zero since each triple
contains an even number of those slots.

[Checks of the colour moves and the strip comparison](verify_full_packet_colour_mergers.py)
