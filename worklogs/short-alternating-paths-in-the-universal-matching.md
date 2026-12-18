# Uniformly short alternating paths in the matching problem

Use the [matching reduction](an-involution-and-short-cycles-in-the-universal-twisted-square.md)
in the flag mother. Take the maximum $h_n$ over transitive pairs
of prefixes $Y,Z$ on $n$ names, $Y$ an involution and $Z$ a
product of 2- and 3-cycles. For each pair count partial matchings
$B$ with $BYB=ZBZ^{-1}$ and trivial signed pair group, under
the additional conditions

* every component of $B,Y$ is an alternating **path on at most
  155 names**, allowing isolated names and counting a common
  pair as a two-edge cycle,
* all cycles of $BZ$ have length at most 32.

Then $h_n\le48n S_{6n}$ for $n\ge3$ and for an absolute $K$,
$$
                  S_N\le K^N\max_{n\le13536N} h_n .
$$

Thus any unbounded rate can already be achieved with a fixed
finite set of path lengths. The two ends of any path can belong
to different types of fixed point. We make no assumption that
the induced graph on paths is a tree.

## An extra choice of insertion for every CD label

Apply the matching reduction to an input with a consistent
four-colouring of its vertices. This costs a bounded factor
in general. First pass to the rank flags of the input, with
vertices coloured by rank, at $24N$ tetrahedra. The original
table is recovered by the [flag inverse](pure-triple-origamis-encode-sphere-triangulations.md).
Take flags again in the construction, with $m=12\cdot24N$
black chambers. Retain the changes of rank $(3,0,2,1)$ in
the order $a,b,c,d$.

Lengthen each $b$ path from three steps to nine before doing
the insertions. Continue numbering its steps locally from one,
with forward and reverse darts at each step. The following
checks justify using the old two trees.

* The table of incoming $u$ and outgoing $g$ labels at nodes
  continues with period three along a $b$ path. For $u$, the
  cycles of $Z=BCB$ give the nodes, and $Y=CBC^{-1}$ across
  an internal step from node $j$ to node $j+1$ identifies
  nodes $j-1$ and $j+2$. For $g$ the cycles of $C$ give the
  nodes and $W=Y^{-1}Z$ advances three steps in the interior.
  With the unchanged end rotations this simply repeats the
  old identifications. The extra six nodes each add one cycle
  to $Z$ and one to $Y$ per added step. The $W$ walks still
  follow the same turns at the original nodes since they read
  a periodic sequence of three turns. Every old traversal of
  the path adds six steps and no walk can remain in its
  interior. Thus the old cycle equality still holds.
* Equivalently the signed pair equations have unchanged
  group. Write $p_j$ on the forward dart of step $j$, with
  inverse on the reverse dart. On each interior step the
  equation is $p_j=p_{j+1}^{-1}p_{j-1}^{-1}$. Solving gives
  $p_{j+1}=p_{j-1}^{-1}p_j^{-1}$ and $p_{j+2}=p_{j-1}$.
  Thus adding six steps leaves the same two end conditions
  by free elimination. The groupoid argument for killing a
  letter tree applies unchanged since the $B,C,W$ return
  words contract to the same old colour walks.

In the insertion table keep 23, 5 and 26. Use the forward
dart of step eight of the longer $b$ path for 8, and use the
reverse dart of **either step three or step six** for 11.
These give the same endpoints as before in both trees.
The three possible positions now enlarge distinct degree-two
nodes, so there is no need for disjoint path choices. The old
four $D=BZ$ circuits now have respectively $9,12,15,6$ roles,
with return lengths $2,2,2,3$. At most $1,2,1,1$ names are
inserted per traversal, giving the asserted bound of 32.

## Reading the alternating circuits

Before insertion put $V=ZBZ^{-1}=BYB$. The components of $B,V$
are also those of $B,Y$, with the two graphs identified by $B$.
At this stage $B,V$ are perfect matchings. Going two edges at a
time reads
$$
                BV=YB=CBC^{-1}B .
$$
Thus the walk on the old darts crosses a step, turns by $C^{-1}$,
crosses a step and turns by $C$. On the original thirty roles
the four cycles of this permutation are

| First orientation | Other orientation |
|---|---|
| 0 4 9 24 20 17 13 | 1 12 16 21 25 8 5 |
| 2 26 23 19 14 29 11 7 | 3 6 10 28 15 18 22 27 |

The two rows are the two alternating circuits on the base.
Read in the first orientation, a traversal crosses the four
old colour paths in order $a,b,d,c$ or $a,d,c,b$, up to
cyclic origin. The six additional steps on $b$ leave the turns
unchanged and increase each length in the table by three.
A traversal therefore uses 20 or 22 names of the alternating
circuit, counting both orientations.

On the properly coloured input every lifted circuit makes a
multiple of four traversals. Indeed crossing the rank-three
matching preserves the list of four vertex colours in flag
order. Each of the other three changes acts by its adjacent
swap on the list. A product of the three distinct adjacent swaps
in any order is a four-cycle, independently of where the rank-three
move occurs. The same argument works across a cyclic origin inside
a colour path, by starting at the preceding chamber.

## Cutting a bounded distance apart

For an insertion I at $i$, $B$ fixes the fresh name $j$, and
$Z$ inserts $j$ just after $i$. In $V$ this replaces the old
endpoint $Zi$ by $j$, leaving $Zi$ fixed. In particular it
cuts that alternating circuit at the indicated incidence.
Simultaneously one simply replaces every selected endpoint
this way, even for both ends of one edge.

There is one candidate cut per traversal on each circuit, using
the two possible versions of 11. In fact for a reverse dart $i$
of step three or six, $Zi$ is the forward dart of step two or
five respectively. The forward darts of the $b$ path alternate
between the two circuit types, as one reads from the table
on the original three steps and continues through the added
degree-two nodes. Thus the choices hit opposite types, one at
a fixed phase of each traversal. Each CD label occurs on two
$b$ paths, giving four candidate incidences per label.

Group consecutive traversals of each lifted circuit into fours.
The bipartite multigraph of these groups and the CD labels, with
one edge per candidate incidence, is four-regular. A perfect
matching by Hall chooses one incidence for every group and
every CD label. Use the corresponding versions of 11.
The gap between successive chosen incidences is now at most
seven traversals, hence at most $7\cdot22=154$ edges. The resulting
paths have at most 155 names, allowing for the new endpoint.
All further cuts only subdivide these paths.

The new size is $42m+o-1<47m=13536N$. The common prefixes
and the group conclusion follow from the same two-tree argument.
A constant number of marks per name recovers both rounds of
flags, and counting the two prefixes costs at most $\mathrm{Cat}_n^2$
as before. This gives both inventory inequalities.

[Check on the four-coloured two-chamber sphere, including the
windows, both trees and the free group calculation](verify_short_alternating_paths.py)
