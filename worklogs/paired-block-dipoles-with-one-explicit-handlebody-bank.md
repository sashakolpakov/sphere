# Factorially many dipoles with one explicit handlebody bank

Fix g>=1, put n=2g+1, and use symbols 0,a_1,b_1,...,a_g,b_g.
For any permutation sigma of {1,...,g}, set

    u=(0,a_1,b_1,...,a_g,b_g),
    v=(0,b_sigma(1),a_sigma(1),...,b_sigma(g),a_sigma(g)).

Then delta=v u^-1 is exactly

    (0,a_g,a_(g-1),...,a_1,b_sigma(1),...,b_sigma(g)).       (1)

Numbering this cycle as R gives pi=u with c(pi)=c(R pi)=1.
This is a genus-g [three-involution source](triple-involution-surface-source-and-compression-threshold.md).
With 0 distinguished, the u order names a_i,b_i and the v order
recovers sigma. Thus there are g! rooted sources and at least g!/n
unrooted colour-preserving cyclic-source types. The other finite
colour/shore conventions only change a constant factor.

## Exactly g legal first-bank insertions

For every i perform the O-shore insertion

    (a,b,d)=(a_i,a_i,b_i).

This is legal in any processing order. Unprocessed a_i,b_i stay adjacent
in the one unsplit u cycle, while v(b_i)=a_i in the original long v
cycle. The anchor condition is automatic since a=b. The u interval is
a_i b_i; the v interval from a_i to b_i is a full v cycle. The exact
added relation is y_ai y_bi=1, and the new auxiliary z_i is trivial.

The old v cycle is unchanged and z_i becomes a v singleton. The u
cycle splits off (a_i,b_i), with z_i substituted in the remaining
cycle. In delta, conjugation by (a_i z_i) replaces a_i by z_i in the
old long cycle and makes a_i singleton. Hence the induction is literal.

After all g cuts the two old vertex relations both reduce to y_0=1.
The entire group is therefore

    F_g=<t_1,...,t_g>, y_ai=t_i, y_bi=t_i^-1, y_0=1.      (2)

All new O letters equal 1. First-homology rank drops from 2g to g, once
per cut. A separating boundary curve has zero class in boundary
homology and cannot cause such a drop. All g cuts are nonseparating:
the O link becomes spherical and the E link stays unchanged. Capping
the spherical end gives an actual genus-g handlebody. The cost is
exactly 2g added tetrahedra.

This is a factorial family with one fully paid handlebody bank, not
yet a factorial family of spheres.

## The exact second-bank recurrence

Transport original E names through the ORIGINAL D matching, calling
E_(u(i)) simply i. The remaining return permutations and edge words are

    u_E=u^-1, v_E=v^-1, delta_E=v^-1 u,
    w_0=1, w_ai=t_i^-1, w_bi=t_i.                        (3)

For an E insertion (a,b,d), require a,d in one u_E cycle, b,d in one
v_E cycle, and a,b in one delta_E cycle. Let U,V be the products of
the current edge words in the respective inclusive intervals [a,d]
and [b,d]. Add U V^-1 and update the actual generator words by

    w_z=U,  w_d=(old w_d) U^-1;                         (4)

all other words stay unchanged. Update the permutations by

    u_E'=(a z)u_E(d z), v_E'=(b z)v_E(d z).

The recurrence includes all auxiliary occurrences. Separate first
returns recover the original source without an insertion history.

Initially each cyclic word consists of adjacent inverse pairs plus
the zero letter. An interval product has at most two letters. At the
common endpoint d, one of the two block prefixes is complete and the
other contains at most the one letter for d's handle. Thus U V^-1 has
at most THREE letters, for example t_j^-1 t_i t_k^-1. The internal
pair orders on the two cyclic lists are opposite, so the two endpoint
contributions must not be assumed equal. Extending this short-word
form to later stages requires a further invariant; it is not automatic.

More precisely, initially define X(0)=1 and X(a_i)=X(b_i)=t_i. Put
P(a_i)=t_i and P(b_i)=P(0)=1; put Q(b_i)=t_i^-1 and
Q(a_i)=Q(0)=1. Direct cancellation of complete inverse pairs gives

    U V^-1 = P(a)^-1 X(d) Q(b).                         (4a)

For example a=a_i, b=b_j, d in {a_k,b_k} imposes
t_k=t_i t_j. Every such initial triple is cofacial, since all three
return permutations have one cycle. This provides arbitrary initial
multiplication relations, although subsequent usable corners split.

If g legal second-bank steps drop rank by one each and make the group
trivial, they are all nonseparating by the same homology argument.
Both fourth links become spheres and the three other links remain
spheres. The closed simply connected manifold is S^3. Its size is

    4n+4g=12g+4 tetrahedra.                             (5)

The old-slot marking decodes sigma at exponential cost. Such schedules
on a factorial subfamily would settle the superexponential lower goal.

## A certificate finder, not an asymptotic claim

[The recurrence probe](probe_paired_block_dipole_compressions.py) checks
the exact permutation conditions and free-word substitutions. It only
searches moves whose current relation kills one free generator or
identifies two distinct free generators up to sign. This restriction
makes it a certificate finder, not a completeness theorem.

For sigma=2413, identify 0,a_1,b_1,...,a_4,b_4 with 0,...,8. The E
schedule

    (0,0,1), (0,0,5), (1,2,3), (1,8,3)

adds t_1,t_3,t_2,t_4^-1 in that order. It uses original E corner names
only; the new letters still occur in the intervening cycles. The
restricted search with a=b throughout finds no schedule on this
input. Thus choosing different a and b is substantive. These finite
checks supply no uniform schedule or factorial successful count.

The precise remaining task is to maintain cofaciality and the actual
word labels in (4) through g rank-drop-one cuts for a factorially
large set of sigma.

## A simultaneous certificate in the three original cyclic orders

There is a history-free sufficient certificate for second-bank cuts
which never reuse an original physical edge of the same matching colour.
For each proposed triangle (a,b,d), join its two selected edge germs
inside each of the original u_E, v_E, delta_E vertex disks. The full
germ orders, including the two alternating edge colours, are determined
by the three permutations: for example the u_E circuit reads
D_i,A_(u_E(i)),D_(u_E(i)), and so on.

Require that these chords are pairwise noncrossing inside each of the
three disks. Together with the distinct-edge requirement, the three
local systems assemble into disjoint embedded triangle curves on the
original E surface. If their g relations, evaluated by (4a), normally
generate F_g, they can all be compressed in any order. Earlier cuts do
not destroy the actual corners of the remaining disjoint triangles.
Trivial abelianization forces each of the g cuts to be nonseparating,
and the final group is trivial. This is a sphere certificate at (5).

This criterion uses the actual three registered cyclic orders, not
three independent abstract partitions. When edges are reused, one
must additionally give their consistent parallel-bank orders; the
simple distinct-edge statement supplies no such extra information.

## An exact reverse-extension rule

There is a useful sufficient rule for recursively extending a successful
second-bank schedule. This concerns the return pair and its free words;
it does not assert that adding a paired source block preserves separate
first returns of the source's three fixed-point-free involutions.

In any return pair u,v, insert two new edge letters a,b at old gaps by

    u: p->q becomes p->a->b->q,
    v: r->s becomes r->b->a->s.

Give them opposite free words t,t^-1. The product delta=v u^-1 only
inserts a after q and b after the old u(r). If p=r, these two changes
are the one chain q->a->b->s. Thus all three return permutations keep
their separate first returns on the old letters.

Every triangle cut with old corners consequently lifts: old corners
still satisfy exactly the same three cycle-membership tests. The new
pair stays adjacent in each return list, so every interval with old
endpoints contains both its letters or neither. Its word contributions
cancel. All old auxiliary words and relations therefore remain the
same. Iterating this observation lifts a whole old successful schedule,
leaving precisely the new free generator t.

At that stage suppose the new pair's u and v vertices are joined by an
old edge d. Its word is now 1 because the old schedule was successful.
Use the triangle (a,b,d)=(a_new,a_new,d). It is cofacial: the first two
tests say exactly that d has those two endpoints, and the third is
automatic. In the u interval from a_new to d both new letters occur,
while the v interval contains a_new alone. All other letters are 1.
Thus the relation kills t; the new auxiliary is trivial. This final
cut is nonseparating and produces a sphere endpoint.

This is an actual one-cut extension whenever the old zero-word edge
exists. In particular it yields a recursive family with a directly
checkable endpoint-edge certificate. No bound on the number of choices
that remain available in successive extensions is proved. A cut can
split the high-degree vertex that supplied earlier connections, so its
large current degree cannot be reused indefinitely without an argument.

For an independent native check of the 2413 certificate above, the
actual four-colour face table has 52 tetrahedra, is valid and orientable,
has five vertices and trivial first homology. Regina simplifies it to
one tetrahedron and recognizes S^3. This check verifies conventions;
the asymptotic question is still the recursive choice count.
