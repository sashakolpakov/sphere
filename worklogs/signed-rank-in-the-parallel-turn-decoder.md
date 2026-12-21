# Signed rank in the parallel turn decoder

The [fixed graph proof](parallel-turns-and-one-cycle-in-the-twisted-square.md#the-fixed-graph-theorem)
also works with **rational rank**, including with the
[seed forest](the-seed-forest-on-disconnected-return-graphs.md).
Orient every registration from one of its sites to the other,
and orient every alternating circuit. Each registration step in
a circuit contributes its orientation sign in the pair-by-circuit
matrix. For a planar subcubic fixed graph requiring at most $r$
link deletions to exclude $K_4$ minors, put
$$
         d=\dim Z_1(Q;\mathbb Q)-\operatorname{rank}_{\mathbb Q} M ,
$$
where the vertices of $Q$ are the fixed components and its edges
are the registrations. For $n$ sites the count up to simultaneous
renaming is at most $\exp(O(n))(d+r)!$. For prescribed sites and
links one can instead use the number of rows minus the rational
rank in place of $d$. A lower bound for signed rank over any
field suffices, since a nonzero minor lifts to characteristic zero.

For instance take a pair of bivalent sites, with both links
between the sites, and register their ports so the two links
belong to one alternating circuit. The sole row reads $\pm2$.
Copies of this example can give a linear improvement in the
rank parameter. The
[flow obstruction](a-flow-obstruction-to-splitting-the-fixed-graph.md)
to replacing arbitrary links by helper paths still applies.

## Keep the orientations through mergers

Use the moves, histories and anonymous copies of the fixed graph
proof. Regard each surviving column as a group of oriented
circuits. Reversing a column reverses *all* its circuits,
including the orientations retained on its original history.
Degree one and the loop deletion use a single signed pivot,
since a loop forces opposite signs on its two consecutive steps.
For a known pair at a parallel step, orient the paths through
the bypass as before removal and restrict the other rows.

For a splice at $p,q$, orient the two registrations out of
$p,q$ respectively. Their row sum cancels at both interior
links. It is supported on just the two third ports $p_0,q_0$.
At a bivalent removal the two ports on one site play the same
role. For either move there are three cases.

1. For distinct columns choose their orientations so the two
   occurrences have opposite signs, and add the columns. Both
   local bypasses then preserve the direction of traversal.
2. For opposite signs in the same column, bypass and retain all
   pieces with their existing orientations in the same column.
   The removed row after row addition, if needed, was zero.
   Use a seed as before.
3. For equal signs in the same column, use the entry $\pm2$ as
   pivot and **discard that entire column**. Remove its ports
   at every site. In a splice still compress any surviving
   interior segments. The retained
   registration can now have smaller degree, even zero.

For the splice orient the new registration from the former mate
of $p$ to the former mate of $q$. On each compressed interior
segment its sign equals that of the old $q$ occurrence. Where the
third ports survive, their new crossing has this same convention,
since the two removed signs there are opposite. Thus the retained
row is the old $q$ row after column operations. These rules give
ordinary rank elimination. Degree zero still costs one seed.
The total number of seeds is bounded by the initial row defect
plus $r$, with the initial discard as in the fixed graph proof.

## Query on a double pivot

For case 3 keep the usual anonymous splice, or terminal for the
bivalent move. The links and wires still include the entire
discarded history. Block both distinguished ports on both sides
of this unknown. Choose either physical one as source and mark
**both** anonymous ones as destinations, with the same colour,
scale and block. Use the mass of the discarded history for
the scale. Whichever port is reached, the same bounded local
bijection decodes the entire installation.

Here is the orientation detail needed for the progress proof.
Give each link and each copy wire the direction it has in the
original circuits of the witness, with all the column reversals
made up to that step. A true installation respects these
directions. Every local bypass of an earlier missing unknown
in the witness also respects them. This holds at a splice's
interior ports because of the two consecutive crossings along
the interior link. At the third ports or a bivalent pair it
holds by the opposite signs used for a surviving bypass. At
a loop it holds by the same consecutive-crossing rule. No
earlier discarded port belongs to the witness. Later reversals
on the way to this witness always reverse both ends of such a
bypass together.

Take the last unknown still missing in elimination order. The
old proof applies for an ordinary pivot. At a double pivot,
restriction to its witness and cutting the distinguished ports
gives four loose ends. The two physical ends have the same
direction, and the two anonymous ends have the opposite one.
Indeed these are exactly the two equal signs in the pivot row,
using the physical ends at $p,q$ in the splice case. The path
from the source must reach one of the two marked anonymous ends,
within the witness mass. Thus the query succeeds after any
subset of correct installations.

The scale estimates are unchanged since a double pivot retires
its witness. Two destinations per block cost a constant factor
in the conflict bound. Use conflicts between distinct blocks,
so reaching either correct port decodes the same block. The two
physical ends are in one fixed component and the two anonymous
ends on one path. This preserves the ownership proof and hence
the forest saving of the seed addresses.

[Checks of signed elimination, rank and query directions](verify_signed_parallel_turns.py)
