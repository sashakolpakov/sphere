# The shifted cyclic weld as a recursive cap target

The [single-collar weld](single-collar-cyclic-weld.md) already has an
all-depth topological completion in
[the terminal construction](terminal-slit-monodromy.md#embedding-in-the-sphere).
Its repeatedly visited hub is a handlebody, not a vertex that must be
restored after every visit. The fresh link intervals can be pushed into
its boundary collar. Joining two depth-(s-1) hub regions along 2^(s-1)
disk spots gives

    g_s = 2 g_(s-1) + 2^(s-1) - 1,
    g_s = 1 - 2^s + s 2^(s-1).

This settles ball topology and preservation of the station-pair register
for every allowed history. It does not price the fillings in their
terminal boundary charts. In particular, an abstract spine with the
cycle rank of a cube is not a material cube with a prescribed register:
later boundary intervals can run across sectors inherited from several
earlier seed balls.

## What the shifted decomposition would buy

Use the final shifted construction in
[the block-surface note](terminal-block-surface-groups.md#synchronization-with-an-angular-shift-at-the-exceptional-block).
Its regular page has a forced first-station cyclic branch disk. The
exceptional page has separate disks there. Above that station their
actual face tables agree after shifting the upper angular coordinate by
one, while retaining the lower seed coordinate. The common high part
has components of degrees

    2^(J-1), 2^(J-2), ..., 2, 1, 1.

The low discrepancy has O(2^J) cells. Thus there is a potentially useful
recurrence, provided it is a recurrence of relative three-dimensional
charts and not just of abstract surface types.

Specifically suppose a degree-2^i component comes with a sphere filling
and an actual boundary attachment chart carrying its inherited upper
angular ports, lower seed ports, and their marked rim maps. Suppose the
parent low piece can join these charts at O(2^J) additional cost, with
the prescribed positive-boundary sphere identification, while retaining
all the high component meshes. If C_i is this strengthened cost, then

    C_J <= C_0 + sum_(i=0)^(J-1) C_i + O(2^J).

With C_0=O(k), induction or summing the recurrence gives
C_J=O(2^J(k+J)). This would have the required scale for the existing
exp(Omega(2^J J log k)) registers at J proportional to k. The statement
is conditional on the actual relative cap and attachment charts.
Neither an unmarked homeomorphism of a hub pair nor an abstract
compression-body decomposition supplies those charts. If the entire
O(2^J k) bank is rebuilt at each recursive stage, the same calculation
instead gives O(2^J k J), which does not give the desired growth.

The recently proved relative-genus host is useful as a general fallback,
but it does not give this strengthened interface at the desired cost.
For a regular degree-d=2^i page its genus is
1+d(i-3)/4 (with the small disk cases interpreted separately).
Summing the genus-log-genus costs over the displayed large components
still has order 2^J J^2. The small low piece alone therefore does not
bound the marked attachment cost.

## Why one sparse sentinel family is not hereditary

There is an exact indexing check on a tempting recursive shortcut.
After the first shift, the exceptional component

    t = 2^r - 1 modulo 2^(r+1)

corresponds on the regular high page to t+1. Its regular angular slots
are therefore

    u = 2^r modulo 2^(r+1).

In particular the largest component uses the odd slots, but the next
ones use 2 modulo 4, 4 modulo 8, and so on. Its inherited first slot is
2^r, rather than 2^r-1. Restricting to the largest component changes a
slot v to 2v+1, so that component's own next first slot is 3. The other
components require 2, 4, 5, 6, and the remaining slots as recursion
continues.

More generally the components produced by successive such restrictions
have incoming slot sets

    a + 2^ell {0,...,m/2^ell-1},

where the fixed low binary digits of a specify the component. Its first
slot is a. Starting with the initial pivot 0, the descendant pivots
enumerate every binary address 0<=u<m exactly once: for u>0 first take
the component determined by its least nonzero binary digit, subtract
that digit, divide by the next power of two, and repeat. Consequently
requiring a prescribed fixed low-station pivot in every recursively
created component fixes all m incoming choices at that original node.
It is not only O(log m) forced choices.

This rules out that particular sparse-sentinel implementation of the
recurrence. It does not exclude variable pivot values, a shared material
cut tree, or another relative cap that accepts the components without
the same sentinel rule. Those are genuine additional geometric targets.

## The local quantitative issue

In a retained hub filling, the route needed by a new two-edge boundary
passage runs through the disk link of its upper hub direction. Planarity
provides a route and permits the corresponding boundary-parallel
curtain. It gives no degree-independent bound on that route in the
retained triangulation. A fan can be triangulated with long internal
routes; replacing its mesh must also transport the actual opposite-face
attachments. The earlier protected-fan example in
[the slit-link note](slit-vertex-link-fillings.md#A-protected-pair-of-fans-can-force-a-long-filling-meridian)
already shows why a short abstract seam is insufficient when all future
fan sectors are reserved.

The positive remaining target is therefore precise: construct the
relative cap bank in the recurrence, or a repeatable link repair whose
total cost is O(2^J(k+J)) and whose station-pair witnesses survive. The
known ball topology, the fixed low-piece size, and the entropy count
are compatible with that target, but do not yet prove it.
