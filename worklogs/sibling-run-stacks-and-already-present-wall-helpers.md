# Sibling-run stacks and an already present wall helper

Use the sparse-run permutation family and the preconverted rooted
pooling schedule. This note isolates an actual zero-helper exchange
and the interface condition needed to apply it. It does not yet
supply the global once-per-partition-point estimate.

## Interior sibling adjacencies really match as two-sector banks

Let three successive parent-word bins a,b,c lie in one child run.
The two full visits bracketing a,b delete the trivial wall row and
identify the parent and child copies of the physical edge ab.
Its two fine-bank maps pair the parent and child faces on ab,
with the inherited endpoint germs. The next trivial deletion does
the same for bc. Hence a complete two-sector turn (ab,bc) continues
through this parent-child interface on its actual two faces. It
is not just a coincidence of edge names.

This continues down the ancestor chain for as long as the three
bins remain consecutive and belong to the same child. Internal
adjacencies of the sibling run therefore support genuine shared
path-stack rectangles.

For a given bin b, follow its containing ancestor words downward.
Its predecessor can only move upward in numerical rank and its
successor can only move downward (reverse both conventions for
the decreasing word). A turn type changes only when one incident
cohort edge changes. Thus the number of distinct initial ordered
physical turns is O(number of physical cohort edges), with bounded
end types included. This counts initial types, not their lifetimes
or the fresh shortcut types created by later reconstruction.

## Where an inherited parent gap stops the continuation

Suppose f=ab was born as the return edge of an earlier parent gap.
Its earlier completed wall has cyclic word I_old union f, where
I_old passes through the bins omitted from that child. If a later
child run uses f followed by bc, this old wall contains f but in
general does NOT contain bc. Its mate to the f bank and the mate
to the bc bank therefore lie in different row intervals. The
turn (f,bc) genuinely stops at this interface.

Merely propagating f down further full runs does not create a new
physical f or a new adjacency birth. That propagation is counted
once by the existing edge-lifetime theorem. But it does not erase
the old wall's incompatible neighbouring edge. Repeated shortening
near this endpoint can still create new turns and new helpers.
An initial O(g) adjacency count alone does not bound that total.

## A completed wall can supply the whole shortcut helper

Let I be a blue interval of length L, with endpoint chord f, and
let E be the red axis of its completed wall E*(I union f). Assume
the other I occurrences form ONE actual path stack P*I, where P
has s red edges and its two parameter endpoints are the two ends
of E. Assume the indicated cells have disjoint interiors and all
their specified bank maps are the join maps. Include the ENTIRE
completed wall, including its E*f sector.

Then

    Omega = (P*I) union E*(I union f)

is a parameter three-ball with exactly the marked boundary of P*f.
There is consequently a relative replacement

    Omega  ->  P*f

using s cells instead of sL+L+1. It creates no helper tetrahedra.
The already present completed wall is precisely the helper that
the usual forward complementary-join move would otherwise add.

Proof: C=P union E is a red circle, so C*I is a ball. Attach the
tetrahedron E*f along its two faces E*(the endpoints of I), which
form a boundary disk. The resulting boundary is

    P*(the endpoints of I) union (the endpoints of P)*f,

the boundary of P*f. This is the inverse complementary-join move.
Every physical exterior face map, including the existing chord f,
is retained. Parameter boundary identifications are restored only
after the ball replacement, as in the ordinary stack theorem.

For disjoint regions of this form, leaving Q_out ordinary cells
outside them and h fixed cells, the exact resulting size is

    h + Q_out + sum_regions s.

There is no sum of their blue run lengths and no logarithm per
completed wall in this conditional estimate.

## Protected bins and the remaining junction obligation

The condition above is strong. Every internal station of I lies
in the INTERIOR of Omega and has its whole incident link there.
It cannot simultaneously have a source flag or a reference-block
incidence outside Omega. In the native inverse, these bins are
protected elsewhere. One therefore cannot apply the displayed
exchange to an entire sibling run solely because its cohort edges
are shared. The actual stack must stop at those source interfaces
or include a separately accounted retained-port chart.

Without the already present wall closing BOTH ends of the stack,
a plain whole-interval replacement of P*I costs s+L+1: the two
long end banks require the usual E*I and E*f helper stock. Their
L dependence is real boundary data. A longer run is not a free
shortcut merely because one of its end banks touches a wall.

The useful next target is thus a relative union of these inverse
join charts with the protected source/earlier-gap ports retained.
At a partition, common red subpaths would have to cancel as actual
paired faces, so only their changed ends are charged. Separately
cutting every row at an inherited gap charges its stack height;
separately capping every run charges its length. Neither operation
proves that each physical partition point is paid only once.

The positive result here is the zero-helper relative identity when
the wall and both stack ends really match. Establishing a global
port-compatible union with h+Q_out+sum s=o(m log log g) remains open.
