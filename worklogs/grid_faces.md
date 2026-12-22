# Arbitrary four-valent transitions in a fixed number of grid layers

Use [the commuting grid](commuting_grid.md), acting rightmost first.
This is a reduction of the quotient after setting all D letters to one.
In the balanced case it gives the full integral abelianization test for
triviality for arbitrary b slopes. The full nonabelian group may still
be larger than the quotient.

## Graph data

Take a connected four-regular multigraph G on m vertices, with an oriented
Euler circuit. Loops and parallel edges are allowed. Let σ be the full
cycle on its 2m visits, J the exchange of the two visits at each vertex.
Edge u goes from visit u to visit σu. The outgoing dart at u is α_u,
the incoming dart β_u. Reversal I takes α_u to β_{σu}.

Choose k systems of transitions, each an arbitrary permutation of the
four darts at each vertex. In a system with local permutations combining
to R choose any subset of the circuits of RI. Together the walks use each
directed edge at most once in that system. Prescribed circuits on
disjoint directed edges can always be completed by arbitrary transitions.
No cyclic order restriction is required on R.

Use oriented edge letters modulo vertex gauges, equivalently pin a
spanning tree. Impose the Euler word and the chosen walks with signs.
For fixed k the following construction has cost O_k(m) and recovers
the whole input in O_k(m) bits. Its group after setting D to one is
exactly this word group.

## Stations

Choose distinct odd primes p_l≥5 for 1≤l≤k. Let p be their product,
M=8^{k+1}+1, h=pM, d=2h. Take n=2mh names (u,a) with a modulo h
and u a visit. Let H advance a by one, extend J preserving a, and
set P=J H^{(h+1)/2}. Then P²=H, P^h=J and P consists of m cycles
of length d.

On each H-cycle choose distinct sites α_u,β_u as contacts. Let U
advance α by σ and β by σ⁻¹, fixing noncontacts. Put V=H U.
The successive permutations B_t of the layered grid are
\[
 B_0=B_1=1,\quad B_2=H,\quad B_3=\cdots=B_{d-1}=V.
\]
Their ratios are transitive. We have cH=2m, |U|=4m−2 and cV=2m.
Indeed in V the first return to contacts pairs α_u with β_{σu}, since
the other contact on any station is next in H order. Thus
\(|H|+|U|+|V|=2n-2\) as required. The grid has r=dn sites with
\(A_t=P^{-t} B_t\). In particular A_0 and A_2 are identity.

## Programming the contacts

Let L swap α and β within each visit. On contacts U=LI.
In layer l choose j_l modulo h satisfying
\[
                 2\cdot 8^l j_l=p_l\pmod h.
\]
Choose the unique odd t_l modulo 2h with \(2-t_l=2j_l\bmod h\).
The gcd of j_l with h is p_l, so layers are distinct and none
has t_l=1. We have
\[
            A_{t_l}=Q_l U,\qquad Q_l=H^{j_l}J.
\]
It suffices that first return of Q_l on contacts be R_l L, because
then first return of A_{t_l} is R_l I. Each chosen walk designates
one K-cycle here.

Call one station of each vertex positive and the other negative.
At a vertex Q_l cycles are exactly residue classes of a modulo p_l.
Assign contacts residues using distinct residues for distinct cycles
of R_l L and the same residue inside each cycle. The Chinese remainder
theorem specifies c of each contact modulo p. Write a=c+pz with 0≤c<p
and 0≤z<M.

For contacts in one residue class, their forward cyclic positions in
Q_l are compared by
\[
             \big\{8^l a/h + \epsilon/2\big\},                 \tag{1}
\]
where ε=0 at the positive station and 1 at the negative station.
Indeed applying Q_l increases this coordinate by \(p_l/(2h)\)
modulo one. The congruence gives the increase up to a multiple of
one half, and this multiple is even after including the half-step
because p_l and h are odd. The cycle length is \(2h/p_l\).

For each layer prescribe the four positions of (1) in four distinct
eighths in desired order within each cycle. Subtract ε/2, also an
integral number of eighths. The prescription fixes the (l+1)-st
octal digit of a/h. Together they give an interval of length
\(8^{-(k+1)}\) after choosing the first digit. For fixed c the allowed
points are spaced by 1/M, so every prescription is met. Distinct
contacts on one station automatically differ.

## Slopes and identification of the quotient

Call a K-cycle active if it is one of the following.

* At layer 0 take all singleton cycles.
* At layer 2 take all singleton cycles except one per station.
* At layers t_l take exactly the designated cycles.

Use slopes (1,b) on active cycles with any b of bounded absolute value,
including b=1 throughout. Use (0,1) on every other cycle. The total
slope cost is O_k(m). With D=1, only active product equations survive.
Write \(E_{i,t}\) for E at name i and layer t. The flat equations
say \(E_{P i,t-1}=T_i E_{i,t}\) with T_i independent of t.
Iteration around P gives reverse product one on each P-cycle, so
\(T_i=y_{P i} y_i^{-1}\). Then \(E_{i,t}=y_i z_{P^t i}\).
Layer zero gives \(z_i=y_i^{-1}\), and layer two makes y constant
on each station since one omission leaves a path. Write g_u for this
constant. A common right multiplier of the two g's at each vertex
is the only ambiguity, since t=1 reads their quotient.

For any active layer t_l we have
\(E_{i,t_l}=g_i g_{Q_l i}^{-1}\) with station indices implicit.
Invert the K-cycle equation to read the inverses of E in forward
A_{t_l} order. Across the turn from i to A_{t_l}i the adjacent factors are
\[
             g_i^{-1}g_{Q_l A_{t_l}i}=g_i^{-1}g_{Ui},
\]
since Q_l² preserves every station. Noncontacts give identity.
Writing \(z'_u=g_u^{-1}g_{\sigma u}\), the α contact gives z'_u
and the β contact gives \((z'_{\sigma^{-1}u})^{-1}\).
The product is the chosen walk. The Euler word on z' is identity
and conversely this one word allows integration to g. Common right
multiplication at each vertex is exactly the vertex gauge on z'.
For a based group normalize one initial g to one and pin a spanning
tree. The inverse formulas recover every original E independently
of the gauge, proving the asserted isomorphism.

Reading layer zero by a subset of the r names recovers P and every A_t
by the layered comparison. Mark contacts and their two roles, read σ
from U, and read vertex pairs from P. The layer numbers and first
returns of Q_l recover all transitions. Activity can be recorded
with one bit per cycle. All costs are O_k(m).

## Exact homology in the balanced case

Suppose m walks in all were chosen besides the Euler circuit.
Let Δ be the additive map from E to D in the first equation of the
grid. Its right kernel consists of the sums \(y_i+z_{P^t i}\), and
its left kernel is identical. Indeed Δ is a product of two commuting
permutation differences for S and W. On each P block the sites in
coordinates (i,P^t i) form the full d by d rectangle with S advancing
one coordinate, W the other. Thus the kernel assertion holds over
every field and over the integers, with kernel dimension \(2n-m\).
There are \(n+(n-2m)+m=2n-m\) active cycles. Let C have their indicator
columns.

In additive notation the full presentation reduces to
\[
         \Delta x=Cz,\qquad C^{\mathsf T}x+\operatorname{diag}(b)z=0.
\]
Let L be columns of a basis of the common kernel of Δ and its transpose
over the field in question. A nonzero solution with z=0 exists precisely
when \(C^{\mathsf T}L\) is singular. If this square matrix is invertible,
left multiplication by \(L^{\mathsf T}\) forces z=0. Thus the full
abelianization is trivial iff the chosen walks and the Euler circuit
give a basis of the integral cycle lattice of G. Indeed after pinning
a tree that lattice has dimension m+1 with coordinates the nontree
edges. The quotient calculation applies over every field, and the test
over the rationals and all prime fields detects triviality of an integral
abelianization. These statements hold for every b. They do not settle
triviality over arbitrary groups.

[Checks of the simultaneous congruences and the words](verify_grid_faces.py).
