# An exponential count for both terminal cuts in rooted dipole growth

Start at the one-edge genus-zero dipole. Introduce handles in increasing
order of their indices. Put the new highest pair in the prescribed
first gap of the original E return u, immediately after the root 0,
and choose any original packet gap in the E return v. Lift the entire
previous successful schedule. At its endpoint let x,y be the new
letters in u order (they occur as y,x in v). Choose any old edge d
incident to both the u and v vertices of the pair. Make a final
triangular cut with common start x or common start y and endpoint d.
Choose either convention anew at every step. This is the
[one-cut lift](paired-block-dipoles-with-one-explicit-handlebody-bank.md).
One interval contains both fresh letters, and the other contains one;
all old words are trivial. In both conventions this kills the new generator.

Even counting the choice of pivot and fresh letter, there are at most
C^g histories from genus zero to genus g for an absolute C.

**Transport of original gaps.** Name each gap by its preceding letter.
For a cut U'=(a z)U(d z), a consecutive prospective block after an old
r stays after r if r differs from d. If r=d it moves to the gap after
z. To check, insert the prospective block first, then apply the two
transpositions. Its own letters are neither endpoints nor starts of
the old cut. Thus the map on old gaps is the injection r -> r for
r!=d, d -> z. It holds for both returns. Composing along the previous
schedule still gives an injection. An endpoint gap has at most one
original source gap above it.

**Counting the first return's pivot sequence.** Write D for the
degree of the current u vertex at the transported root gap before
inserting x,y. Let k in {1,...,D} count the old edges encountered
after this gap up to and including d. The root gap and k specify d.
After either terminal cut the root gap for the next maximum lies on
the complementary daughter (the one with the auxiliary z). Its degree is

    D' = D-k+1   for common start x,
    D' = D-k+2   for common start y.

The inclusive first daughter in u contains x,y and k old edges, or y
and k old edges, respectively. The daughters together have D+3 edges.
The gap before x moves to the complementary daughter by gap transport,
also when d preceded x. Starting at D=1 and ending with positive degree
gives sum(k-1)<=g. The sequence of nonnegative distances k-1 has at
most binomial(2g,g) possibilities. The common-start choices add 2^g.

**Counting all split positions in the other return.** One v-cycle
is split per step. Make its ordered binary genealogy, distinguishing
the inclusive daughter ending at d from the daughter containing z.
Initially there is one cycle of degree one. The tree has g internal
nodes, and its g+1 leaf degrees are positive and sum to 1+3g. Store
the tree and the leaf degree list in tree order. Every internal degree
is recovered by subtracting three from the sum of its child degrees.

During forward decoding the u data specify d, hence its current v
vertex and the corresponding unexpanded genealogy node. Write M for
the degree of that vertex. Let l in {1,...,M} count the old letters
starting just after the candidate v gap and ending at d. In the v
order y,x the inclusive daughter degree is 1+l for start x and 2+l
for start y. The recorded degree of the first daughter therefore
determines l. The actual cycle and d now specify the unique old gap.
The gap injection recovers its original source position. Replay the
step, assigning the two child nodes to the two resulting actual
cycles. This induction requires no chronological labels on the tree.
Descriptions addressing unavailable original gaps can be discarded.

There are at most Catalan(g) genealogies and binomial(3g,g) positive
leaf degree lists. Including the two u-side factors gives

    2^g binomial(2g,g) Catalan(g) binomial(3g,g) <= 256^g.

The ability to revisit different large v daughters after changing
conventions is included in this bound. The hypotheses are a fixed
birth order in the first return and one terminal fresh-letter cut
after the whole preceding schedule. General second-bank moves,
including unequal starts and rescheduling, remain outside this bound.

## Interchanging the old pivot and the fresh common start

The same argument allows two more operations at each step. Use an old
edge h incident at both new-pair vertices as the common start a=b, and
take x or y as the endpoint. Exactly one of the two intervals contains
a single fresh letter, so the free generator is killed in either case.
The first two tests follow from incidence, and the common start gives
the face test. These moves can be interleaved arbitrarily with the two
above.

Measure k forward in the old u cycle from the root gap to h, inclusively
as before. The first daughter now contains h through the predecessor
of x, a total of D-k+1 old letters, and then x or x,y. The root gap
stays in that daughter, between the predecessor and x, since its
predecessor is an old letter whereas the cut ends at a fresh letter.
The new root degree is D-k+2 for endpoint x and D-k+3 for endpoint y.
Thus over all four choices sum(k-1)<=2g.

The v-cycle split still increases total degree by three. Its inclusive
daughter now contains the interval from h through the predecessor of
the newly inserted pair, followed by y for endpoint y, or by y,x for
endpoint x. Its recorded size tells exactly how many old letters lie
from h to that gap. This recovers the unique gap by walking forward
from h. The same genealogy code applies without any chronological
marks. The resulting upper bound for all four rules is

    4^g binomial(3g,g) Catalan(g) binomial(3g,g) <= 1024^g.

In particular simply reversing the two roles at a step does not
restore an unbounded number of independent choices per handle.

## Independent words audit

The complete replay code passes. In particular, old source gaps cannot
collide: naming a gap by its preceding physical letter makes transport
exactly r->r except d->z. When the cut start immediately follows d,
the transported gap is the singleton-z gap; this is still one image
of one old gap. The two new packet gaps remain distinct, and the same
injection composes through all lifted cuts. Thus recovering an endpoint
v gap introduces no unrecorded original-gap choice.

The logical u root lands in the z daughter in both conventions, even
when the old root predecessor belongs to the other daughter. Its
degrees are D-k+1 and D-k+2 as stated. The old pivot d selects the
actual v cycle during replay, so the genealogy needs no chronological
labelling. Each node's degree is recovered as its descendant leaf-degree
sum minus three times its descendant split count. The first daughter
then determines l uniquely in either convention. This verifies the
claimed exponential count for the full rooted one-cut construction;
it does not restrict arbitrary common-start or unequal-start schedules.

## Fresh corners can use a face instead of a common old edge

Allow four additional terminal triangles whose three corners use only
x and y. Orient the new free generator so that the two fresh words are
opposite. For either endpoint d in {x,y}, both interval products agree
if the two starts a,b agree. If a!=b one interval has an extra single
fresh letter relative to the other and their quotient is a generator
or its inverse. For example, with d=x the u products for starts x,y
are w_x,1, respectively, as are the v products for starts x,y. The
same calculation with d=y exchanges the roles. Thus exactly the
unequal-start choices can succeed, subject to the face test.

Write Q=V U^{-1} before the new pair is added. Put p for the transported
root gap in U, r for the chosen V gap (each named by its predecessor),
q=U(p), and t=U(r). Inserting the pair places x after q and y after t
in Q. If q=t the chain is q,x,y. In particular the unequal-start test
requires q and t on the same old Q-cycle. Its degree is M. Let j in
{0,...,M-1} be the forward distance from q to t. The pair (q,j)
determines the V gap exactly, since r=U^{-1}(t).

The face update cuts out the inclusive interval [b,a] as one daughter
and puts z in the complementary daughter. The next Q-root is U'(p'),
where p' is the transported root gap after this terminal cut. For
every terminal cut the gap rule gives U'(p')=(a z)x. If a=x,b=y the
next Q-root is z in the complementary daughter, of size j+1. If
a=y,b=x it is x in the inclusive daughter, of size j+2. This also
holds at j=0, where the respective degrees are one and two. Thus
with face deficit M-1-j the next root face degree is at most
M+1 minus that deficit. The pure fresh-corner sector has at most
4^g binomial(2g,g) histories.

**All eight rules can be mixed.** Keep the sum of the root U and root
Q degrees. At an old-pivot step the U calculation charges k-1 with
increase at most two before that charge. The Q update with common
start is conjugation by (a z), with an additional singleton. The next
Q-root (a z)x stays on the old q face augmented by at most two fresh
letters. At a fresh-corner step Q pays its face deficit, and the U
root remains on a daughter of the old root vertex with degree at most
D+2. Thus the total charged deficits over the whole history are at
most 4g, since both initial degrees are one and both final degrees
are positive.

The same ordered V genealogy and leaf degrees decode the mixture:
at an old-pivot step consult the appropriate child degree as above;
at a fresh-corner step the charged face deficit already specifies r
and hence the V vertex and the two child nodes can be registered
directly. Every rule splits the same V vertex to which it had just
added the two fresh letters, increasing the sum of its two daughter
degrees by three relative to its old degree. Therefore the number of
histories in this enlarged sector is at most

    8^g binomial(5g,g) Catalan(g) binomial(3g,g) <= 8192^g.

This includes unequal-start moves whose three corners are fresh.
Unequal starts using independently selected old edges, and schedules
that alter previous cuts when introducing a new handle, remain
outside the theorem.
